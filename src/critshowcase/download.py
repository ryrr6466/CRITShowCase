"""下載片段：只抓 [start, start + seconds] 這一段（spec §8.3）。"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from critshowcase import tools
from critshowcase.ffmpeg import ToolMissing
from critshowcase.l10n import tr
from critshowcase.project import Clip

RELEASES = "https://github.com/ryrr6466/CRITShowCase/releases"
# pip 版讓 yt-dlp 自己從 PATH 找 JS 執行環境（解 YouTube 驗證題用）；Deno 或 Node 有一個就好
JS_RUNTIMES_ON_PATH: dict[str, dict[str, str]] = {"deno": {}, "node": {}}
ANSI = re.compile(r"\x1b\[[0-9;]*m")
SITE_PREFIX = re.compile(r"^\[[\w:]+\] [\w-]+: ")


class DownloadError(Exception):
    """這個片段下載不到（影片本身的問題）；該段改成靜態畫面。訊息直接顯示給使用者。"""


class DownloadBlocked(Exception):
    """整台電腦都下載不了（讀不到 cookies、YouTube 要求登入驗證），中斷整支影片。訊息直接顯示給使用者。"""


@dataclass(frozen=True)
class ClipFile:
    """下載好的片段檔；檔案的 offset 秒是 clip.start 的畫面（從較長的舊片段切出來時大於 0）。"""

    path: Path
    offset: float = 0.0


class Downloader(Protocol):
    def fetch(self, clip: Clip, seconds: float, dest: Path) -> ClipFile:
        """把片段的那一段存進 dest 資料夾。"""
        ...


class _YtDlpLogger:
    """錯誤一律透過例外回報；yt-dlp 自己的訊息只在 --verbose 時印出來（除錯用）。"""

    def __init__(self, verbose: bool = False) -> None:
        self.verbose = verbose

    def _print(self, message: str) -> None:
        if self.verbose:
            print(f"[yt-dlp] {_clean(message)}", file=sys.stderr, flush=True)

    def debug(self, message: str) -> None:
        self._print(message)

    def info(self, message: str) -> None:
        self._print(message)

    def warning(self, message: str) -> None:
        self._print(message)

    def error(self, message: str) -> None:
        self._print(message)


class YtDlpDownloader:
    def __init__(
        self,
        cookies_from_browser: str | None = None,
        cookies: Path | None = None,
        workdir: Path | None = None,
        verbose: bool = False,
    ) -> None:
        """YouTube 要求登入驗證時，用瀏覽器的 cookies（例如 "firefox"）或匯出的 cookies.txt。

        瀏覽器的 cookies 在這裡先讀一次、存成 workdir 裡的 cookies.txt（workdir 由呼叫端負責刪除），
        讀不到就立刻丟 DownloadBlocked，不必等到下載第一個片段，也不必每個片段都再讀一次瀏覽器。
        """
        try:
            import yt_dlp  # noqa: F401
        except ImportError as error:
            raise ToolMissing(tools.missing_hint("yt-dlp", tr("tool.ytDlpHint"))) from error
        _check_ffmpeg()
        self.verbose = verbose
        self.uses_cookies = bool(cookies_from_browser or cookies)
        self.cookie_file = cookies
        if cookies_from_browser:
            if workdir is None:
                raise ValueError("使用瀏覽器的 cookies 時要給 workdir")
            self.cookie_file = _export_browser_cookies(cookies_from_browser, Path(workdir) / "cookies.txt", verbose)
        elif cookies:
            _check_cookie_file(cookies, verbose)

    def fetch(self, clip: Clip, seconds: float, dest: Path) -> ClipFile:
        from yt_dlp import YoutubeDL
        from yt_dlp.utils import YoutubeDLError, download_range_func

        _use_bundled_ffmpeg()
        options = {
            # 1080p 以內畫質最好的影像＋聲音
            "format": "bv*[height<=1080]+ba/b[height<=1080]/bv*+ba/b",
            # 同一支影片可能在不同段落用不同範圍，檔名要帶上範圍
            "outtmpl": str(Path(dest) / f"{clip.youtube_id}_{float(clip.start)!r}_{float(seconds)!r}.%(ext)s"),
            "download_ranges": download_range_func(None, [(clip.start, clip.start + seconds)]),
            # 在切點補關鍵格，片段才會剛好從 start 開始
            "force_keyframes_at_cuts": True,
            "merge_output_format": "mkv",
            **_tool_options(),
            "logger": _YtDlpLogger(self.verbose),
            "verbose": self.verbose,
            "noprogress": True,
        }
        if self.cookie_file:
            options["cookiefile"] = str(self.cookie_file)
        try:
            with YoutubeDL(options) as ydl:
                info = ydl.extract_info(f"https://www.youtube.com/watch?v={clip.youtube_id}", download=True)
        except YoutubeDLError as error:
            message = _clean(str(error))
            if "not a bot" in message.lower():
                raise DownloadBlocked(_bot_check_hint(self.uses_cookies)) from error
            raise DownloadError(_reason(message)) from error
        downloads = (info or {}).get("requested_downloads") or []
        path = Path(downloads[0]["filepath"]) if downloads else None
        if path is None or not path.is_file():
            raise DownloadError(tr("failure.fileMissing"))
        return ClipFile(path)


def _bundled_ffmpeg_dir() -> str | None:
    """打包版附的 ffmpeg 所在的資料夾；給資料夾，yt-dlp 才會在同一處找 ffprobe。"""
    ffmpeg = tools.find("ffmpeg") if tools.is_frozen() else None
    return str(Path(ffmpeg).parent) if ffmpeg else None


def _use_bundled_ffmpeg() -> None:
    """yt-dlp 判斷「能不能只下載一段」時不看 ffmpeg_location 選項，只看這個變數（yt-dlp 的命令列也是自己設它）；
    沒設的話，電腦上沒另外裝 ffmpeg 就每個片段都失敗。ContextVar 每個執行緒各一份，要在下載的執行緒裡設。
    """
    from yt_dlp.postprocessor.ffmpeg import FFmpegPostProcessor

    FFmpegPostProcessor._ffmpeg_location.set(_bundled_ffmpeg_dir())


def _check_ffmpeg() -> None:
    """yt-dlp 用不到 ffmpeg 的話每個片段都會失敗，在下載第一個之前就說。"""
    from yt_dlp.downloader.external import FFmpegFD

    _use_bundled_ffmpeg()
    if not FFmpegFD.available():
        raise ToolMissing(tools.missing_hint("ffmpeg", tr("tool.ffmpegHint")))


def _tool_options() -> dict[str, object]:
    """打包版的 ffmpeg、Deno 在 exe 旁邊，yt-dlp 自己找不到，要明確告訴它；pip 版交給 yt-dlp 從 PATH 找。"""
    options: dict[str, object] = {"js_runtimes": JS_RUNTIMES_ON_PATH}
    if not tools.is_frozen():
        return options
    ffmpeg_dir = _bundled_ffmpeg_dir()
    if ffmpeg_dir:
        options["ffmpeg_location"] = ffmpeg_dir
    deno = tools.find("deno")
    if deno:
        options["js_runtimes"] = {"deno": {"path": deno}}
    return options


def _export_browser_cookies(browser: str, target: Path, verbose: bool) -> Path:
    from yt_dlp import YoutubeDL
    from yt_dlp.utils import YoutubeDLError

    try:
        with YoutubeDL({"cookiesfrombrowser": (browser,), "logger": _YtDlpLogger(verbose), **_tool_options()}) as ydl:
            target.parent.mkdir(parents=True, exist_ok=True)
            ydl.cookiejar.save(str(target))
    except (YoutubeDLError, OSError, ValueError) as error:
        raise DownloadBlocked(_cookie_hint(browser, _clean(str(error)))) from error
    return target


def _check_cookie_file(path: Path, verbose: bool) -> None:
    from yt_dlp import YoutubeDL
    from yt_dlp.utils import YoutubeDLError

    if not Path(path).is_file():
        raise DownloadBlocked(tr("blocked.cookieFileMissing", path=path))
    try:
        with YoutubeDL({"cookiefile": str(path), "logger": _YtDlpLogger(verbose), **_tool_options()}) as ydl:
            ydl.cookiejar
    except (YoutubeDLError, OSError) as error:
        raise DownloadBlocked(tr("blocked.cookieFileUnreadable", path=path, detail=_clean(str(error)))) from error


def _cookie_hint(browser: str, message: str) -> str:
    if "could not copy chrome cookie database" in message.lower():
        return tr("blocked.browserLocked", browser=browser)
    return tr("blocked.browserUnreadable", browser=browser, detail=message)


def _bot_check_hint(uses_cookies: bool) -> str:
    if uses_cookies:
        return tr("blocked.botCheckWithCookies")
    return tr("blocked.botCheck")


def _clean(message: str) -> str:
    """拿掉 yt-dlp 訊息裡的顏色碼、重複的 ERROR: 前綴與 [youtube] <id>: 前綴。"""
    message = ANSI.sub("", message).strip()
    while message.startswith("ERROR:"):
        message = message.removeprefix("ERROR:").strip()
    return SITE_PREFIX.sub("", message)


def _reason(message: str) -> str:
    """把 yt-dlp 的錯誤換成使用者看得懂的說法。"""
    lowered = message.lower()
    if "private video" in lowered:
        return tr("failure.private")
    if "video unavailable" in lowered or "has been removed" in lowered:
        return tr("failure.removed")
    if "not available in your country" in lowered or "geo restrict" in lowered:
        return tr("failure.region")
    if "sign in to confirm your age" in lowered:
        return tr("failure.age")
    if "unable to download" in lowered or "timed out" in lowered or "connection" in lowered:
        return tr("failure.network")
    return message
