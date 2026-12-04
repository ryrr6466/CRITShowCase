"""命令列介面：critshowcase <zip 或 project.json>。"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from critshowcase import l10n, package_version, tools
from critshowcase.cache import default_cache_dir
from critshowcase.download import Downloader
from critshowcase.job import EXIT_ERROR, run_job
from critshowcase.l10n import tr
from critshowcase.render import Progress


def main(argv: list[str] | None = None, downloader: Downloader | None = None) -> int:
    """downloader 給測試注入；沒給時影片專案有片段才建立 yt-dlp 下載器。"""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    l10n.setup()
    # 拖放或雙擊啟動時，console 是為這次執行開的，結束就會關掉：先停住讓人看結果
    pause = _owns_console()
    try:
        if pause and not (sys.argv[1:] if argv is None else argv):
            print(tr("cli.dragAndDrop"), file=sys.stderr)
            return EXIT_ERROR
        return _run(argv, downloader)
    finally:
        if pause:
            _wait_for_enter()


def _run(argv: list[str] | None, downloader: Downloader | None) -> int:
    args = _parser().parse_args(argv)
    result = run_job(
        Path(args.input),
        Path(args.output) if args.output else None,
        cookies_from_browser=args.cookies_from_browser,
        cookies=Path(args.cookies) if args.cookies else None,
        refresh=args.refresh,
        verbose=args.verbose,
        downloader=downloader,
        progress=_print_progress,
    )
    if result.error is not None:
        print(tr("cli.error", error=result.error), file=sys.stderr)
        return result.exit_code
    print(tr("progress.done", path=result.output))
    if result.failures:
        print("\n" + tr("failure.heading", count=len(result.failures)), file=sys.stderr)
        for failure in result.failures:
            print("  " + tr("failure.line", position=failure.position, id=failure.youtube_id, reason=failure.reason), file=sys.stderr)
        print(tr("cli.replaceClips"), file=sys.stderr)
        if result.update_hint:
            print(result.update_hint, file=sys.stderr)
    return result.exit_code


def _print_progress(event: Progress) -> None:
    # 完成的訊息等結果出來再印
    if event.stage != "done":
        print(event.message, flush=True)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="critshowcase",
        description=tr("cli.description"),
    )
    parser.add_argument("--version", action=_VersionAction, nargs=0, help=tr("cli.version"))
    parser.add_argument("input", help=tr("cli.input"))
    parser.add_argument("-o", "--output", help=tr("cli.output"))
    parser.add_argument("--cookies-from-browser", metavar="BROWSER", help=tr("cli.cookiesFromBrowser"))
    parser.add_argument("--cookies", metavar="FILE", help=tr("cli.cookies"))
    parser.add_argument("--verbose", action="store_true", help=tr("cli.verbose"))
    parser.add_argument(
        "--refresh",
        action="store_true",
        help=tr("cli.refresh", path=default_cache_dir()),
    )
    return parser


def _owns_console() -> bool:
    """打包版從檔案總管啟動（拖放、雙擊）：console 只有自己在用。從 cmd／PowerShell 執行時不算。"""
    if not tools.is_frozen() or sys.platform != "win32" or sys.stdin is None or not sys.stdin.isatty():
        return False
    import ctypes

    processes = (ctypes.c_uint32 * 2)()
    return bool(ctypes.windll.kernel32.GetConsoleProcessList(processes, 2) == 1)


def _wait_for_enter() -> None:
    try:
        input("\n" + tr("cli.pressEnter"))
    except (EOFError, KeyboardInterrupt):
        pass


class _VersionAction(argparse.Action):
    """回報問題時要附的版本，一行一個。內建的 action="version" 會把換行排版成一行。"""

    def __call__(self, parser: argparse.ArgumentParser, namespace: argparse.Namespace, values: Any, option_string: str | None = None) -> None:
        print(f"critshowcase {package_version('critshowcase')}")
        print(f"yt-dlp {package_version('yt-dlp')}")
        parser.exit()
