"""seam：字串表（四種語言要一致）與啟動時的語言選擇。"""
import ast
import re
import string
from pathlib import Path

import pytest

from critshowcase import l10n

SRC = Path(l10n.__file__).parents[1]
SOURCES = [path for path in SRC.rglob("*.py") if path.parent.name != "l10n"]
CJK = re.compile(r"[぀-ヿ一-鿿가-힯]")


def placeholders(text):
    return {field for _, field, _, _ in string.Formatter().parse(text) if field is not None}


@pytest.mark.parametrize("language", [code for code in l10n.LANGUAGES if code != "zh"])
def test_translation_has_the_same_keys_and_placeholders_as_chinese(language):
    chinese, translated = l10n.CATALOGS["zh"], l10n.CATALOGS[language]

    assert translated.keys() == chinese.keys()
    assert {key: placeholders(text) for key, text in translated.items()} == {key: placeholders(text) for key, text in chinese.items()}


def test_every_key_used_in_the_code_exists_and_every_key_is_used():
    code = "\n".join(path.read_text(encoding="utf-8") for path in SOURCES)
    used = set(re.findall(r'(?:\btr|_set_status)\(\s*"([^"]+)"', code))
    # 教學裡各瀏覽器的說明用 tutorial.<瀏覽器>.<項目> 組出 key
    keys = {key for key in l10n.CATALOGS["zh"] if not re.match(r"tutorial\.(chromium|firefox)\.", key)}

    assert used == keys


def test_no_hardcoded_text_outside_the_catalogs():
    """說明（docstring）與註解可以寫中文；其他字串要放字串表。"""
    found = []
    for path in SOURCES:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        # docstring、給開發者看的 ValueError 不算
        ignored = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Expr)}
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "ValueError":
                ignored.update(id(arg) for arg in node.args)
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in ignored and CJK.search(node.value):
                found.append(f"{path.name}:{node.lineno} {node.value}")

    assert found == []


@pytest.fixture
def no_preference(monkeypatch):
    """沒有設環境變數（測試共用的 fixture 會設成 zh）。"""
    monkeypatch.delenv(l10n.ENV)


@pytest.mark.parametrize(
    ("system", "expected"),
    [("zh_TW", "zh"), ("zh-Hant-TW", "zh"), ("ja_JP", "ja"), ("ko-KR", "ko"), ("en_US.UTF-8", "en"), ("fr_FR", "en"), ("C.UTF-8", "en"), (None, "en")],
)
def test_first_start_follows_the_system_language(no_preference, monkeypatch, tmp_path, system, expected):
    monkeypatch.setattr(l10n, "_system_language", lambda: system)

    l10n.setup(tmp_path)

    assert l10n.current() == expected


def test_saved_language_wins_over_the_system_language(no_preference, monkeypatch, tmp_path):
    monkeypatch.setattr(l10n, "_system_language", lambda: "ja_JP")
    l10n.save("ko", tmp_path / "userdata")

    l10n.setup(tmp_path / "userdata")

    assert l10n.current() == "ko"


def test_environment_variable_wins_over_the_saved_language(monkeypatch, tmp_path):
    monkeypatch.setenv(l10n.ENV, "en")
    l10n.save("ko", tmp_path)

    l10n.setup(tmp_path)

    assert l10n.current() == "en"


def test_broken_saved_language_is_ignored(no_preference, monkeypatch, tmp_path):
    monkeypatch.setattr(l10n, "_system_language", lambda: "ja_JP")
    (tmp_path / l10n.FILENAME).write_bytes(b"\xff\xfe??")

    l10n.setup(tmp_path)

    assert l10n.current() == "ja"


def test_system_language_is_readable_on_this_machine():
    assert l10n._system_language() is None or isinstance(l10n._system_language(), str)


def test_cli_messages_follow_the_language(monkeypatch, capsys, tmp_path):
    from critshowcase.cli import main

    monkeypatch.setenv(l10n.ENV, "en")

    assert main([str(tmp_path / "nope.zip")]) == 1
    assert "critshowcase: File not found" in capsys.readouterr().err
