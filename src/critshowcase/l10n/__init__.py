"""介面語言：繁中、英文、日文、韓文。CLI 與 GUI 共用。

每個語言一個檔（zh.py、en.py、ja.py、ko.py），裡面是 key → 文字；四份的 key 與 {變數} 必須完全相同（tests/test_l10n.py 會比對）。
使用者看得到的字都經過 tr()，不要寫死在程式裡，也不要在 module 層級呼叫 tr()：那時還沒決定語言。

語言的優先順序：環境變數 CRITSHOWCASE_LANG → 在 GUI 選過的語言 → 系統語言（不是這四種時用英文）。
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from critshowcase.l10n import en, ja, ko, zh

# 語言代碼 → 用自己的語言寫的名稱，切換選單照這個順序
LANGUAGES = {"zh": "繁體中文", "en": "English", "ja": "日本語", "ko": "한국어"}
CATALOGS = {"zh": zh.MESSAGES, "en": en.MESSAGES, "ja": ja.MESSAGES, "ko": ko.MESSAGES}
FALLBACK = "en"
ENV = "CRITSHOWCASE_LANG"
FILENAME = "language.txt"

_current = "zh"


def tr(key: str, **values: object) -> str:
    """目前語言的文字，{變數} 換成 values。"""
    return CATALOGS[_current][key].format(**values)


def current() -> str:
    return _current


def use(language: str) -> None:
    global _current
    if language not in CATALOGS:
        raise ValueError(language)
    _current = language


def setup(folder: Path | None = None) -> None:
    """程式啟動時決定語言。folder 是使用者資料夾，沒給時用預設的。"""
    use(_match(os.environ.get(ENV)) or _saved(folder or _data_dir()) or _match(_system_language()) or FALLBACK)


def save(language: str, folder: Path | None = None) -> None:
    """記住在 GUI 選的語言。存不了（例如沒有寫入權限）就算了，這次照樣切換。"""
    folder = folder or _data_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / FILENAME).write_text(language, encoding="utf-8")
    except OSError:
        pass


def _data_dir() -> Path:
    # 這裡才載入：cookies 那邊的模組也要用 tr()
    from critshowcase.cookies import default_data_dir

    return default_data_dir()


def _saved(folder: Path) -> str | None:
    try:
        return _match((folder / FILENAME).read_text(encoding="utf-8").strip())
    except (OSError, UnicodeDecodeError):
        return None


def _match(name: str | None) -> str | None:
    """ja-JP、ja_JP.UTF-8、ja → "ja"；沒有這個語言時是 None。"""
    code = (name or "").replace("_", "-").split("-")[0].split(".")[0].lower()
    return code if code in CATALOGS else None


def _system_language() -> str | None:
    if sys.platform == "win32":
        import ctypes
        import locale

        return locale.windows_locale.get(ctypes.windll.kernel32.GetUserDefaultUILanguage())
    if sys.platform == "darwin":
        # 從 Finder 打開的 app 沒有 LANG，要問系統偏好設定；輸出像 (\n    "ja-JP",\n    "en-US"\n)
        try:
            result = subprocess.run(["defaults", "read", "-g", "AppleLanguages"], capture_output=True, text=True, timeout=5)
        except (OSError, subprocess.SubprocessError):
            result = None
        if result and '"' in result.stdout:
            return result.stdout.split('"')[1]
    # 和 gettext 一樣的順序
    return next((os.environ[name] for name in ("LC_ALL", "LC_MESSAGES", "LANG") if os.environ.get(name)), None)
