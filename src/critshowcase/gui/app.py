"""主視窗：選影片專案 → 出片 → 進度條 → 結果。

出片工作在背景執行緒跑；tkinter 不是 thread-safe，背景執行緒只把進度事件與結果丟進 queue，
由主執行緒定時取出來更新畫面。
"""
from __future__ import annotations

import queue
import subprocess
import sys
import threading
import tkinter as tk
import webbrowser
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from types import TracebackType

from critshowcase import l10n, package_version
from critshowcase.cookies import CookieError, CookieStore
from critshowcase.download import RELEASES
from critshowcase.gui import theme
from critshowcase.gui.theme import px
from critshowcase.gui.tutorial import TutorialWindow
from critshowcase.job import JobResult, default_output, run_job
from critshowcase.l10n import tr
from critshowcase.render import Progress

POLL_MS = 100
DOTS_MS = 500


class App:
    def __init__(self, root: tk.Tk, source: Path | None = None, cookie_store: CookieStore | None = None) -> None:
        self.root = root
        self.cookie_store = cookie_store or CookieStore()
        self.events: queue.Queue[Progress | JobResult] = queue.Queue()
        self.worker: threading.Thread | None = None
        self.last_output: Path | None = None
        # 輸出 mp4 時讓狀態文字動著的 after() 排程
        self.dots_job: str | None = None
        self.used_cookies = False
        self.tutorial: TutorialWindow | None = None
        self.source = tk.StringVar()
        self.output = tk.StringVar()
        self.refresh = tk.BooleanVar()
        self.status = tk.StringVar()
        self.language = tk.StringVar(value=l10n.current())
        # 紀錄的每一行（時間、內容、顏色）；切換語言重建畫面時要放回去
        self.log_lines: list[tuple[str, str, str | None]] = []
        self.percent = tk.StringVar()
        self.cookie_status = tk.StringVar()
        theme.apply(root)
        theme.set_icon(root)
        root.geometry(f"{px(720)}x{px(700)}")
        root.minsize(px(680), px(640))
        root.protocol("WM_DELETE_WINDOW", self._close)
        root.report_callback_exception = self._report_error  # type: ignore[method-assign]
        self._build()
        self._set_status("app.ready")
        if source:
            self._set_source(Path(source))
        self._update_controls()
        if sys.platform == "darwin":
            # 把檔案拖到 Dock 或 Finder 裡的 app 圖示上時，macOS 送的是 Apple Event，不是命令列參數
            root.createcommand("::tk::mac::OpenDocument", self._open_documents)
            # Cmd+Q 也要經過「還沒輸出完成」的確認
            root.createcommand("::tk::mac::Quit", self._close)

    # ---- 版面 ----

    def _build(self) -> None:
        self.root.title(tr("app.title"))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        self._build_header()
        frame = ttk.Frame(self.root, padding=(px(20), px(16), px(20), px(14)))
        frame.grid(row=1, column=0, sticky="nsew")
        frame.columnconfigure(0, weight=1)

        files = self._card(frame, 0, tr("app.files"))
        files.columnconfigure(1, weight=1)
        ttk.Label(files, text=tr("app.project"), style="Card.TLabel").grid(row=0, column=0, sticky="w", padx=(0, px(12)))
        ttk.Entry(files, textvariable=self.source, state="readonly").grid(row=0, column=1, sticky="ew")
        self.choose_source = ttk.Button(files, text=tr("app.choose"), command=self._choose_source)
        self.choose_source.grid(row=0, column=2, padx=(px(8), 0))
        ttk.Label(files, text=tr("app.projectHint"), style="CardMuted.TLabel").grid(
            row=1, column=1, columnspan=2, sticky="w", pady=(px(4), px(10))
        )
        ttk.Label(files, text=tr("app.output"), style="Card.TLabel").grid(row=2, column=0, sticky="w", padx=(0, px(12)))
        ttk.Entry(files, textvariable=self.output, state="readonly").grid(row=2, column=1, sticky="ew")
        self.choose_output = ttk.Button(files, text=tr("app.saveAs"), command=self._choose_output)
        self.choose_output.grid(row=2, column=2, padx=(px(8), 0))

        cookies = self._card(frame, 1, "YouTube cookies")
        cookies.columnconfigure(3, weight=1)
        status = ttk.Frame(cookies, style="Card.TFrame", borderwidth=0)
        status.grid(row=0, column=0, columnspan=4, sticky="w")
        self.cookie_dot = ttk.Label(status, text="●", style="Off.TLabel")
        self.cookie_dot.grid(row=0, column=0, padx=(0, px(6)))
        ttk.Label(status, textvariable=self.cookie_status, style="Card.TLabel").grid(row=0, column=1, sticky="w")
        self.import_cookies = ttk.Button(cookies, text=tr("app.importCookies"), command=self._import_cookies)
        self.import_cookies.grid(row=1, column=0, sticky="w", pady=(px(10), 0))
        self.clear_cookies = ttk.Button(cookies, text=tr("app.clearCookies"), command=self._clear_cookies)
        self.clear_cookies.grid(row=1, column=1, padx=(px(8), 0), pady=(px(10), 0))
        ttk.Button(cookies, text=tr("app.howToExport"), style="Link.TButton", command=self._show_tutorial).grid(
            row=1, column=3, sticky="e", pady=(px(10), 0)
        )

        actions = ttk.Frame(frame)
        actions.grid(row=2, column=0, sticky="ew", pady=(px(14), 0))
        actions.columnconfigure(0, weight=1)
        self.refresh_box = ttk.Checkbutton(actions, text=tr("app.refresh"), variable=self.refresh)
        self.refresh_box.grid(row=0, column=0, sticky="w")
        self.start = ttk.Button(actions, text=tr("app.start"), style="Accent.TButton", command=self._start)
        self.start.grid(row=0, column=1, sticky="e")

        progress = ttk.Frame(frame)
        progress.grid(row=3, column=0, sticky="ew", pady=(px(16), 0))
        progress.columnconfigure(0, weight=1)
        ttk.Label(progress, textvariable=self.status, style="Status.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(progress, textvariable=self.percent, style="Percent.TLabel").grid(row=0, column=1, sticky="e")
        self.progress = ttk.Progressbar(progress, mode="determinate", maximum=1, style="Accent.Horizontal.TProgressbar")
        self.progress.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(px(6), 0))

        log = ttk.Frame(frame, style="Card.TFrame", padding=1)
        log.grid(row=4, column=0, sticky="nsew", pady=(px(12), 0))
        frame.rowconfigure(4, weight=1)
        log.columnconfigure(0, weight=1)
        log.rowconfigure(0, weight=1)
        self.log = tk.Text(
            log,
            height=8,
            wrap="word",
            state="disabled",
            font="CritSmall",
            background=theme.CARD,
            foreground=theme.TEXT,
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            padx=px(10),
            pady=px(8),
            spacing3=px(2),
        )
        self.log.grid(row=0, column=0, sticky="nsew")
        self.log.tag_configure("time", foreground=theme.MUTED)
        self.log.tag_configure("error", foreground=theme.DANGER)
        self.log.tag_configure("success", foreground=theme.SUCCESS)
        scrollbar = ttk.Scrollbar(log, orient="vertical", command=self.log.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.log.configure(yscrollcommand=scrollbar.set)

        bottom = ttk.Frame(frame)
        bottom.grid(row=5, column=0, sticky="ew", pady=(px(10), 0))
        bottom.columnconfigure(0, weight=1)
        versions = f"critshowcase {package_version('critshowcase')}　·　yt-dlp {package_version('yt-dlp')}"
        ttk.Label(bottom, text=versions, style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Button(bottom, text=tr("app.copyLog"), command=self._copy_log).grid(row=0, column=1, padx=(px(8), 0))
        self.open_folder = ttk.Button(bottom, text=tr("app.openFolder"), command=self._open_folder)
        self.open_folder.grid(row=0, column=2, padx=(px(8), 0))

    def _build_header(self) -> None:
        header = ttk.Frame(self.root, style="Header.TFrame", padding=(px(20), px(16), px(20), px(16)))
        header.grid(row=0, column=0, sticky="ew")
        ttk.Label(header, image=theme.wordmark(self.root), style="Title.TLabel").grid(row=0, column=0, rowspan=2, sticky="w")
        ttk.Frame(header, style="Divider.TFrame", width=1).grid(row=0, column=1, rowspan=2, sticky="ns", padx=px(16))
        ttk.Label(header, text=tr("app.headerTitle"), style="Title.TLabel").grid(row=0, column=2, sticky="sw")
        ttk.Label(header, text=tr("app.headerSubtitle"), style="Subtitle.TLabel").grid(row=1, column=2, sticky="nw")
        header.columnconfigure(3, weight=1)
        self.language_button = ttk.Menubutton(header, text=l10n.LANGUAGES[l10n.current()], style="Header.TMenubutton")
        self.language_button.grid(row=0, column=3, rowspan=2, sticky="e", padx=(px(12), 0))
        menu = tk.Menu(self.language_button, tearoff=False)
        for code, name in l10n.LANGUAGES.items():
            menu.add_radiobutton(label=name, value=code, variable=self.language, command=self._choose_language)
        self.language_button.configure(menu=menu)
        theme.trail(self.root, px(3)).grid(row=0, column=0, sticky="sew")

    def _choose_language(self) -> None:
        # 換語言會把整個畫面（包含這個選單）重建，等選單收起來再做
        self.root.after_idle(self._change_language, self.language.get())

    def _change_language(self, language: str) -> None:
        if self.worker is not None or language == l10n.current():
            return
        l10n.use(language)
        # 和匯入的 cookies 放在同一個使用者資料夾
        l10n.save(language, self.cookie_store.folder)
        tutorial_open = self.tutorial is not None and self.tutorial.exists()
        done, steps = self.progress.cget("value"), self.progress.cget("maximum")
        for child in self.root.winfo_children():
            child.destroy()
        theme.apply(self.root)
        self._build()
        self.progress.configure(value=done, maximum=steps)
        for line in self.log_lines:
            self._insert_log(*line)
        self._set_status(*self.status_message)
        self._update_controls()
        self.language_button.focus_set()
        if tutorial_open:
            self._show_tutorial()

    def _card(self, parent: ttk.Frame, row: int, title: str) -> ttk.Frame:
        """白底卡片：標題在上，回傳放內容的 frame。"""
        card = ttk.Frame(parent, style="Card.TFrame", padding=(px(16), px(12), px(16), px(14)))
        card.grid(row=row, column=0, sticky="ew", pady=(0 if row == 0 else px(12), 0))
        card.columnconfigure(0, weight=1)
        ttk.Label(card, text=title, style="CardHeading.TLabel").grid(row=0, column=0, sticky="w", pady=(0, px(10)))
        body = ttk.Frame(card, style="Card.TFrame", borderwidth=0)
        body.grid(row=1, column=0, sticky="ew")
        return body

    def _set_status(self, key: str, values: dict[str, object] | None = None) -> None:
        """沒有在出片時的狀態文字；記住 key，切換語言時才換得了。"""
        self.status_message: tuple[str, dict[str, object] | None] = (key, values)
        self.status.set(tr(key, **(values or {})))

    def _update_controls(self) -> None:
        busy = self.worker is not None
        state = "disabled" if busy else "normal"
        for widget in (self.choose_source, self.choose_output, self.refresh_box, self.import_cookies, self.language_button):
            widget.configure(state=state)
        imported = self.cookie_store.current()
        self.clear_cookies.configure(state="normal" if not busy and imported else "disabled")
        if imported:
            self.cookie_status.set(tr("app.cookiesImported", time=f"{imported.imported_at:%Y-%m-%d %H:%M}"))
        else:
            self.cookie_status.set(tr("app.cookiesMissing"))
        self.cookie_dot.configure(style="Ok.TLabel" if imported else "Off.TLabel")
        self.start.configure(state="normal" if not busy and self.source.get() else "disabled")
        self.open_folder.configure(state="normal" if not busy and self.last_output else "disabled")

    # ---- 選檔 ----

    def _choose_source(self) -> None:
        path = filedialog.askopenfilename(
            parent=self.root,
            title=tr("dialog.chooseProject"),
            filetypes=[(tr("dialog.projectFiles"), "*.zip *.json"), (tr("dialog.allFiles"), "*.*")],
        )
        if path:
            self._set_source(Path(path))
            self._update_controls()

    def _set_source(self, source: Path) -> None:
        self.source.set(str(source))
        self.output.set(str(default_output(source)))

    def _open_documents(self, *paths: str) -> None:
        """拖了好幾個檔案時只取第一個；出片中不換影片專案。"""
        if self.worker is not None:
            messagebox.showinfo(tr("app.title"), tr("dialog.busyProject"), parent=self.root)
            return
        if paths:
            self._set_source(Path(paths[0]))
            self._update_controls()
            self.root.lift()

    def _choose_output(self) -> None:
        current = Path(self.output.get()) if self.output.get() else None
        path = filedialog.asksaveasfilename(
            parent=self.root,
            title=tr("app.output"),
            defaultextension=".mp4",
            filetypes=[(tr("dialog.mp4Files"), "*.mp4")],
            initialdir=str(current.parent) if current else None,
            initialfile=current.name if current else None,
        )
        if path:
            self.output.set(path)

    # ---- cookies ----

    def _import_cookies(self, parent: tk.Misc | None = None) -> None:
        """parent：從教學視窗按匯入時，對話框跳在教學視窗上面。"""
        parent = parent or self.root
        # 教學視窗裡也有匯入按鈕；出片中不換 cookies
        if self.worker is not None:
            messagebox.showinfo(tr("app.title"), tr("cookies.busy"), parent=parent)
            return
        path = filedialog.askopenfilename(
            parent=parent,
            title=tr("dialog.chooseCookies"),
            filetypes=[("cookies.txt", "*.txt"), (tr("dialog.allFiles"), "*.*")],
        )
        if not path:
            return
        try:
            self.cookie_store.import_file(Path(path))
        except CookieError as error:
            messagebox.showerror(tr("app.title"), tr("cookies.notImported", error=error), parent=parent)
            return
        self._update_controls()
        self._log(tr("cookies.importedLog"))
        messagebox.showinfo(tr("app.title"), tr("cookies.imported", name=Path(path).name), parent=parent)

    def _clear_cookies(self) -> None:
        if messagebox.askyesno(tr("app.title"), tr("cookies.confirmClear"), parent=self.root):
            self.cookie_store.clear()
            self._update_controls()
            self._log(tr("cookies.clearedLog"))

    def _show_tutorial(self) -> None:
        if self.tutorial is None or not self.tutorial.exists():
            self.tutorial = TutorialWindow(self.root, on_import=self._import_cookies)
        self.tutorial.lift()

    def _blocked_message(self, error: str, used_cookies: bool) -> str:
        if used_cookies:
            return tr("cookies.blockedWithCookies", error=error)
        return tr("cookies.blocked")

    # ---- 出片 ----

    def _start(self) -> None:
        source, output = Path(self.source.get()), Path(self.output.get())
        self.last_output = None
        self.progress.configure(value=0, maximum=1)
        self.percent.set("0%")
        self._log(tr("run.started", path=source))
        self._set_status("run.preparing")
        imported = self.cookie_store.current()
        self.used_cookies = imported is not None
        args = (source, output, imported.path if imported else None, self.refresh.get())
        self.worker = threading.Thread(target=self._work, args=args, daemon=True)
        self.worker.start()
        self._update_controls()
        self.root.after(POLL_MS, self._poll)

    def _work(self, source: Path, output: Path, cookies: Path | None, refresh: bool) -> None:
        """背景執行緒：不碰任何 widget。"""
        try:
            result = run_job(source, output, cookies=cookies, refresh=refresh, progress=self.events.put)
        except Exception as error:  # 沒預料到的錯誤也要回報，不然視窗會一直停在出片中
            result = JobResult(error=tr("run.unexpected", error=repr(error)))
        self.events.put(result)

    def _poll(self) -> None:
        while True:
            try:
                event = self.events.get_nowait()
            except queue.Empty:
                break
            if isinstance(event, JobResult):
                self._finish(event)
                return
            self._show_progress(event)
        self.root.after(POLL_MS, self._poll)

    def _show_progress(self, event: Progress) -> None:
        self.progress.configure(maximum=event.steps, value=event.done)
        self.percent.set(f"{event.done * 100 // event.steps}%")
        if event.stage == "done":
            return
        self.status.set(event.message)
        self._log(event.message)
        # 輸出 mp4 只有一步但可能很久：不假裝知道百分比，讓狀態文字動著，看得出還在跑
        if event.stage == "join" and self.dots_job is None:
            self._animate_dots(0)

    def _animate_dots(self, count: int) -> None:
        self.status.set(tr("progress.join") + "." * (count % 4))
        self.dots_job = self.root.after(DOTS_MS, self._animate_dots, count + 1)

    def _finish(self, result: JobResult) -> None:
        self.worker = None
        if self.dots_job is not None:
            self.root.after_cancel(self.dots_job)
            self.dots_job = None
        if result.error is not None:
            # 被要求登入驗證時，原本的訊息教的是命令列選項；GUI 改說匯入 cookies
            message = self._blocked_message(result.error, self.used_cookies) if result.blocked else result.error
            self._set_status("run.noOutput")
            self.percent.set("")
            self._log(tr("run.noOutputLog", message=message), "error")
            self._update_controls()
            if not result.blocked:
                messagebox.showerror(tr("app.title"), message, parent=self.root)
            elif messagebox.askyesno(
                tr("app.title"),
                message + "\n\n" + tr("cookies.openTutorial"),
                icon="error",
                parent=self.root,
            ):
                self._show_tutorial()
            return
        assert result.output is not None
        self.last_output = result.output
        self.progress.configure(value=self.progress.cget("maximum"))
        self.percent.set("100%")
        self._set_status("progress.done", {"path": result.output.name})
        self._log(tr("progress.done", path=result.output), "success")
        self._update_controls()
        if not result.failures:
            messagebox.showinfo(tr("app.title"), tr("run.finished", path=result.output), parent=self.root)
            return
        lines = [tr("failure.line", position=f.position, id=f.youtube_id, reason=f.reason) for f in result.failures]
        self._log(tr("failure.heading", count=len(result.failures)), "error")
        for line in lines:
            self._log(f"  {line}", "error")
        summary = "\n\n".join([tr("run.partial", count=len(result.failures)), "\n".join(lines), tr("run.replaceClips")])
        if result.update_hint:
            self._log(result.update_hint)
            if messagebox.askyesno(tr("app.title"), "\n\n".join([summary, result.update_hint, tr("run.openReleases")]), icon="warning", parent=self.root):
                webbrowser.open(RELEASES)
            return
        messagebox.showwarning(tr("app.title"), summary, parent=self.root)

    # ---- 其他 ----

    def _log(self, line: str, tag: str | None = None) -> None:
        """tag："error" 或 "success"，換顏色。"""
        entry = (f"{datetime.now():%H:%M:%S}", line, tag)
        self.log_lines.append(entry)
        self._insert_log(*entry)

    def _insert_log(self, time: str, line: str, tag: str | None) -> None:
        self.log.configure(state="normal")
        self.log.insert("end", f"{time}  ", "time")
        self.log.insert("end", line + "\n", tag or ())
        self.log.see("end")
        self.log.configure(state="disabled")

    def _copy_log(self) -> None:
        self.root.clipboard_clear()
        self.root.clipboard_append(self.log.get("1.0", "end-1c"))

    def _open_folder(self) -> None:
        if self.last_output is None:
            return
        if sys.platform == "win32":
            subprocess.Popen(["explorer", "/select,", str(self.last_output)])
        elif sys.platform == "darwin":
            subprocess.Popen(["open", "-R", str(self.last_output)])
        else:
            subprocess.Popen(["xdg-open", str(self.last_output.parent)])

    def _report_error(self, kind: type[BaseException], error: BaseException, traceback: TracebackType | None) -> None:
        """按鈕的處理出錯時（例如匯入 cookies 時資料夾沒有寫入權限）：Tk 預設印到 stderr，打包版的 GUI 看不到。"""
        self._log(tr("run.error", error=repr(error)), "error")
        messagebox.showerror(tr("app.title"), tr("run.error", error=error), parent=self.root)

    def _close(self) -> None:
        if self.worker is not None and not messagebox.askyesno(
            tr("app.title"),
            tr("run.confirmClose"),
            icon="warning",
            parent=self.root,
        ):
            return
        self.root.destroy()
