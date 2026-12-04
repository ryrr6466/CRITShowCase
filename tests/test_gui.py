"""seam：GUI 進入點，以及視窗建得起來（smoke test，不驅動按鈕）。"""
import sys

import pytest

from critshowcase import gui, l10n


def new_tk():
    tkinter = pytest.importorskip("tkinter")
    try:
        return tkinter.Tk()
    except tkinter.TclError as error:  # 沒有顯示器的環境
        pytest.skip(f"Tk 不能用：{error}")


@pytest.fixture
def root():
    window = new_tk()
    window.withdraw()
    yield window
    window.destroy()


@pytest.fixture
def tk_available():
    """main() 自己建主視窗；mainloop 要等所有主視窗都關掉，這裡探完就關。"""
    new_tk().destroy()


def test_main_window_builds(root, make_project, tmp_path):
    from critshowcase.cookies import CookieStore
    from critshowcase.gui.app import App

    App(root, source=make_project([]), cookie_store=CookieStore(tmp_path / "userdata"))
    root.update_idletasks()


def test_document_opened_from_finder_becomes_the_project(root, make_project, tmp_path):
    """macOS 把檔案拖到 app 圖示上時走 Apple Event，由 _open_documents 接手。"""
    from critshowcase.cookies import CookieStore
    from critshowcase.gui.app import App

    app = App(root, cookie_store=CookieStore(tmp_path / "userdata"))
    project = make_project([])

    app._open_documents(str(project))

    assert app.source.get() == str(project)
    assert str(app.start.cget("state")) == "normal"


@pytest.mark.parametrize("language", l10n.LANGUAGES)
def test_cookie_tutorial_uses_command_key_on_macos(language):
    from critshowcase.gui.tutorial import BROWSERS, steps

    l10n.use(language)
    for browser in BROWSERS:
        text = "".join(steps(browser, platform="darwin"))
        assert "Ctrl+" not in text
        assert "Cmd+Shift+" in text


def test_switching_language_rebuilds_the_window_and_keeps_its_state(root, make_project, tmp_path):
    from critshowcase.cookies import CookieStore
    from critshowcase.gui.app import App

    project = make_project([])
    app = App(root, source=project, cookie_store=CookieStore(tmp_path / "userdata"))
    app._log("critlog-log-line", "error")
    app._show_tutorial()

    app._change_language("ja")
    root.update_idletasks()

    assert str(app.start.cget("text")) == "動画を作成"
    assert root.title() == "CRITShowCase 動画作成ツール"
    assert "動画を作成" in app.status.get()
    assert app.source.get() == str(project) and str(app.start.cget("state")) == "normal"
    assert "critlog-log-line" in app.log.get("1.0", "end")
    assert app.tutorial.exists()
    assert (tmp_path / "userdata" / l10n.FILENAME).read_text(encoding="utf-8") == "ja"


def test_language_is_locked_while_rendering(root, make_project, tmp_path):
    import threading

    from critshowcase.cookies import CookieStore
    from critshowcase.gui.app import App

    app = App(root, cookie_store=CookieStore(tmp_path / "userdata"))
    app.worker = threading.Thread()
    app._update_controls()

    app._change_language("ja")

    assert str(app.language_button.cget("state")) == "disabled"
    assert l10n.current() == "zh"


def test_theme_fonts_outlive_apply(root):
    """樣式用名字指定字型；Font 物件被回收時 Tk 會刪掉字型，畫面就退回預設字型。"""
    import gc
    from tkinter import font

    from critshowcase.gui import theme

    theme.apply(root)
    gc.collect()

    assert "CritTitle" in font.names(root)


def test_without_tkinter_explains_and_exits_with_error(monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "tkinter", None)

    assert gui.main([]) == 1

    assert "tkinter" in capsys.readouterr().err


def test_cookie_tutorial_window_builds(root):
    from critshowcase.gui.tutorial import TutorialWindow

    TutorialWindow(root, on_import=lambda parent: None)
    root.update_idletasks()


def test_smoke_switch_opens_the_window_and_closes_it(tk_available, monkeypatch):
    """免安裝版的煙霧測試用：設了 CRITSHOWCASE_GUI_SMOKE 時視窗開起來後自己關掉，結束碼 0。"""
    monkeypatch.setenv("CRITSHOWCASE_GUI_SMOKE", "1")

    assert gui.main([]) == 0
