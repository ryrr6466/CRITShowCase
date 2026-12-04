"""教學視窗：安裝擴充功能，在無痕視窗登入 YouTube 後匯出 cookies.txt。

步驟依 yt-dlp wiki 的 FAQ（How do I pass cookies to yt-dlp）與 Extractors（Exporting YouTube cookies）。
瀏覽器或 YouTube 改版時，要改這個檔案的 BROWSERS 與各語言字串表的 tutorial.*。
"""
from __future__ import annotations

import sys
import tkinter as tk
import webbrowser
from collections.abc import Callable
from dataclasses import dataclass
from tkinter import font, ttk

from critshowcase.gui import theme
from critshowcase.gui.theme import px
from critshowcase.l10n import tr

ROBOTS = "https://www.youtube.com/robots.txt"
WIKI = "https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies"


@dataclass(frozen=True)
class Browser:
    # 字串表裡這個瀏覽器的說明：tutorial.<key>.tab、window（怎麼稱呼無痕視窗）、allow（怎麼讓擴充功能在無痕視窗執行）、warning
    key: str
    extension: str
    store_url: str
    # 打開無痕視窗的快捷鍵
    shortcut: str
    has_warning: bool = False


BROWSERS = [
    Browser(
        key="chromium",
        extension="Get cookies.txt LOCALLY",
        store_url="https://chrome.google.com/webstore/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc",
        shortcut="Ctrl+Shift+N",
        has_warning=True,
    ),
    Browser(
        key="firefox",
        extension="cookies.txt",
        store_url="https://addons.mozilla.org/firefox/addon/cookies-txt/",
        shortcut="Ctrl+Shift+P",
    ),
]


def steps(browser: Browser, platform: str = sys.platform) -> list[str]:
    """編號步驟；網址以 {link:文字|網址} 標出。快捷鍵照 Windows 寫，macOS 換成 Cmd。"""
    window = tr(f"tutorial.{browser.key}.window")
    lines = [
        tr("tutorial.stepInstall", extension=browser.extension, link=_link(tr("tutorial.openStore"), browser.store_url)),
        tr("tutorial.stepAllow", window=window, how=tr(f"tutorial.{browser.key}.allow")),
        tr("tutorial.stepLogin", window=window, shortcut=browser.shortcut),
        tr("tutorial.stepRobots", window=window, link=_link(ROBOTS, ROBOTS)),
        tr("tutorial.stepExport", extension=browser.extension),
        tr("tutorial.stepClose", window=window),
        tr("tutorial.stepImport"),
    ]
    if platform == "darwin":
        return [line.replace("Ctrl+", "Cmd+") for line in lines]
    return lines


def _link(label: str, url: str) -> str:
    return f"{{link:{label}|{url}}}"


class TutorialWindow:
    def __init__(self, parent: tk.Misc, on_import: Callable[[tk.Misc], None]) -> None:
        self.window = tk.Toplevel(parent)
        self.window.title(tr("tutorial.title"))
        self.window.geometry(f"{px(660)}x{px(640)}")
        self.window.minsize(px(480), px(400))
        self.window.configure(background=theme.BG)
        self.on_import = on_import
        notebook = ttk.Notebook(self.window, padding=px(12))
        notebook.pack(fill="both", expand=True)
        for browser in BROWSERS:
            notebook.add(self._page(notebook, browser), text=tr(f"tutorial.{browser.key}.tab"))

    def lift(self) -> None:
        self.window.deiconify()
        self.window.lift()
        self.window.focus_set()

    def exists(self) -> bool:
        return bool(self.window.winfo_exists())

    def _page(self, parent: ttk.Notebook, browser: Browser) -> ttk.Frame:
        page = ttk.Frame(parent, style="Card.TFrame", padding=1)
        page.columnconfigure(0, weight=1)
        page.rowconfigure(0, weight=1)
        base = font.nametofont("TkDefaultFont")
        text = tk.Text(
            page,
            wrap="word",
            padx=px(20),
            pady=px(16),
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            background=theme.CARD,
            foreground=theme.TEXT,
            font=base,
            cursor="arrow",
            spacing1=px(2),
            spacing3=px(6),
        )
        text.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(page, orient="vertical", command=text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        text.configure(yscrollcommand=scrollbar.set)
        bold = base.copy()
        bold.configure(weight="bold")
        heading = base.copy()
        heading.configure(weight="bold", size=base.actual("size") + 2)
        text.tag_configure("heading", font=heading, spacing3=px(10))
        text.tag_configure("number", font=bold, foreground=theme.ACCENT)
        # 步驟換行時對齊編號後面的文字
        text.tag_configure("step", lmargin2=px(22))
        text.tag_configure("substep", lmargin1=px(22), lmargin2=px(22))
        text.tag_configure("warning", foreground=theme.DANGER)
        text.tag_configure("note", foreground=theme.MUTED)
        text.tag_configure("link", foreground=theme.LINK, underline=True)
        text.tag_bind("link", "<Enter>", lambda event: text.configure(cursor="hand2"))
        text.tag_bind("link", "<Leave>", lambda event: text.configure(cursor="arrow"))

        text.insert("end", tr("tutorial.heading") + "\n", "heading")
        text.insert("end", tr("tutorial.why") + "\n\n", "note")
        if browser.has_warning:
            text.insert("end", "⚠ " + tr(f"tutorial.{browser.key}.warning") + "\n\n", "warning")
        for number, step in enumerate(steps(browser), start=1):
            start = text.index("end-1c")
            text.insert("end", f"{number}. ", "number")
            self._insert_with_links(text, step)
            text.insert("end", "\n")
            text.tag_add("step", start, "end-1c")
            # 步驟裡換行的段落（例如 Chrome、Edge 各一行）整段縮排
            first, last = int(start.split(".")[0]), int(text.index("end-1c").split(".")[0]) - 1
            for line in range(first + 1, last + 1):
                text.tag_add("substep", f"{line}.0", f"{line}.end")
        button = ttk.Button(text, text=tr("app.importCookies"), command=lambda: self.on_import(self.window))
        text.window_create("end", window=button, padx=px(22))
        text.insert("end", "\n\n")
        for note in (tr("tutorial.account"), tr("tutorial.secret"), tr("tutorial.expired")):
            text.insert("end", "• " + note + "\n", "note")
        text.insert("end", "\n" + tr("tutorial.more"), "note")
        self._insert_with_links(text, _link("yt-dlp wiki", WIKI))
        text.configure(state="disabled")
        return page

    def _insert_with_links(self, text: tk.Text, line: str) -> None:
        rest = line
        while "{link:" in rest:
            before, _, after = rest.partition("{link:")
            label_url, _, rest = after.partition("}")
            label, _, url = label_url.partition("|")
            text.insert("end", before)
            tag = f"url-{text.index('end')}"
            text.insert("end", label, ("link", tag))
            text.tag_bind(tag, "<Button-1>", _opener(url))
        text.insert("end", rest)


def _opener(url: str) -> Callable[[tk.Event[tk.Misc]], None]:
    def open_url(event: tk.Event[tk.Misc]) -> None:
        webbrowser.open(url)

    return open_url
