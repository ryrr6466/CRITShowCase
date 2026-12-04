"""English."""

MESSAGES = {
    # ---- 共用 ----
    "version.missing": "(not installed)",
    "tool.incompleteMac": "CRITShowCase.app is incomplete: {name} is missing. Download and unzip it again, and don't change any files inside the app.",
    "tool.incomplete": "critshowcase is incomplete: {name} is missing. Unzip the download again and keep the whole folder together (don't copy only critshowcase.exe).",
    "tool.ffmpegHint": "ffmpeg not found. Install ffmpeg (https://ffmpeg.org/download.html) and make sure you can run it from the command line.",
    "tool.ytDlpHint": "yt-dlp not found. Run pip install -U \"yt-dlp[default]\" and try again.",
    "tool.ffmpegFailed": "ffmpeg failed: {detail}",
    # ---- 影片專案 ----
    "project.notProject": "This isn't a CRITLOG video project.",
    "project.noJson": "{name} has no project.json. Use a zip exported from CRITShowCase.",
    "project.newerSchema": "Unknown video project version (schema {schema}). Please update critshowcase.",
    "project.frameMissing": "Frame image not found: {name}",
    # ---- 出片進度與結果 ----
    "job.sourceMissing": "File not found: {path}",
    "job.updateHint": "Every clip failed to download. YouTube may have changed something. Download the latest critshowcase from {url} and try again.",
    "progress.download": "Downloading clip {current} / {total}: {id}",
    "progress.compose": "Building segment {current} / {total}",
    "progress.join": "Writing mp4",
    "progress.done": "Done: {path}",
    "failure.unreadable": "Clip file can't be read (add --refresh to download it again)",
    "failure.fileMissing": "Download finished, but the file is missing",
    "failure.private": "Video is private",
    "failure.removed": "Video was removed or is unavailable",
    "failure.region": "Video isn't available in your region",
    "failure.age": "Video is age-restricted",
    "failure.network": "Network error",
    "failure.line": "Segment {position}  {id}  {reason}",
    "failure.heading": "Clips that failed to download: {count}. These segments show a still image instead:",
    # ---- 下載被擋、cookies ----
    "blocked.cookieFileMissing": "Cookies file not found: {path}",
    "blocked.cookieFileUnreadable": "Can't read the cookies file {path}: {detail}. Make sure it's a cookies.txt in Netscape format.",
    "blocked.browserLocked": (
        "Can't read cookies from {browser}: on Windows, Edge and Chrome lock their cookie database while they're open. "
        "Quit {browser} completely (including background processes) and try again. If that doesn't help, use --cookies-from-browser firefox, "
        "or export a cookies.txt with a browser extension and use --cookies cookies.txt."
    ),
    "blocked.browserUnreadable": "Can't read cookies from {browser}: {detail}",
    "blocked.botCheckWithCookies": "YouTube is asking you to sign in, even with cookies. Make sure that browser is signed in to YouTube, or export the cookies again.",
    "blocked.botCheck": "YouTube is asking you to sign in, so this computer can't download right now. Try again with --cookies-from-browser firefox (use the browser you're signed in to YouTube with).",
    "cookies.missing": "Cookies file not found: {path}",
    "cookies.notNetscape": "{name} isn't a cookies.txt in Netscape format (JSON doesn't work). Export it again with the browser extension.",
    "cookies.unreadable": "Can't read {name}: {detail}",
    "cookies.empty": "{name} has no cookies in it. Make sure it's a Netscape-format cookies.txt exported with the browser extension.",
    "cookies.noYouTube": (
        "{name} has no youtube.com cookies. "
        "Stay on a YouTube page (such as youtube.com/robots.txt) when you export, and export the cookies for that site."
    ),
    # ---- 命令列 ----
    "cli.dragAndDrop": (
        "critshowcase: drag a video project zip exported from the CRITShowCase page onto critshowcase.exe to create the video.\n"
        "The video is saved next to the zip. For more options, run critshowcase.exe --help from the command line."
    ),
    "cli.error": "critshowcase: {error}",
    "cli.replaceClips": "You can replace these clips on the CRITShowCase page, export again, and run this again.",
    "cli.pressEnter": "Press Enter to close this window…",
    "cli.description": "Turn a video project exported from CRITShowCase (B50 video) into an mp4.",
    "cli.version": "print the critshowcase and yt-dlp versions and exit",
    "cli.input": "the zip exported from the website, or its unzipped project.json",
    "cli.output": "path of the output mp4 (default: next to the input file)",
    "cli.cookiesFromBrowser": "if YouTube asks you to sign in, use the cookies from this browser (for example firefox or chrome)",
    "cli.cookies": "if YouTube asks you to sign in, use this exported cookies.txt",
    "cli.verbose": "print detailed yt-dlp messages (for debugging failed downloads)",
    "cli.refresh": "ignore the cache and download every clip again (the cache is in {path} and is safe to delete)",
    # ---- GUI：開不了視窗 ----
    "gui.noTkinter": (
        "critshowcase-gui: this Python doesn't include tkinter, so the window can't open.\n"
        "On Linux, install python3-tk (for example: sudo apt install python3-tk). On macOS, install Python from python.org.\n"
        "You can also use the command line: critshowcase <video project zip>"
    ),
    "gui.noWindow": "critshowcase-gui: can't open the window: {error}",
    # ---- GUI：主視窗 ----
    "app.title": "CRITShowCase Video Maker",
    "app.headerTitle": "ShowCase Video Maker",
    "app.headerSubtitle": "Turn your B50 video project into an mp4",
    "app.ready": "Choose a video project, then click “Create video”.",
    "app.files": "Files",
    "app.project": "Video project",
    "app.choose": "Choose…",
    "app.projectHint": "The zip or project.json from the website. You can also drop the zip on the app icon.",
    "app.output": "Output mp4",
    "app.saveAs": "Save as…",
    "app.importCookies": "Import cookies.txt…",
    "app.clearCookies": "Remove",
    "app.howToExport": "How do I export cookies?",
    "app.refresh": "Ignore the cache and download every clip again",
    "app.start": "Create video",
    "app.copyLog": "Copy log",
    "app.openFolder": "Open folder",
    "app.cookiesImported": "Imported ({time}). They'll be used to download clips.",
    "app.cookiesMissing": "Not imported. Import them first, or YouTube may block downloads.",
    # ---- GUI：選檔 ----
    "dialog.chooseProject": "Choose a video project",
    "dialog.projectFiles": "Video project",
    "dialog.allFiles": "All files",
    "dialog.mp4Files": "mp4 video",
    "dialog.chooseCookies": "Choose the exported cookies.txt",
    "dialog.busyProject": "You can't change the video project while a video is being created. Please wait until it's finished.",
    # ---- GUI：cookies ----
    "cookies.busy": "You can't import cookies while a video is being created. Please wait until it's finished.",
    "cookies.notImported": "Not imported: {error}",
    "cookies.importedLog": "Cookies imported.",
    "cookies.imported": (
        "Cookies imported. They'll be used for every video from now on.\n\n"
        "You can delete the original {name} now. Anyone who has it can use your YouTube account, so don't leave it in your downloads folder or share it."
    ),
    "cookies.confirmClear": "Remove the imported cookies?",
    "cookies.clearedLog": "Cookies removed.",
    "cookies.blockedWithCookies": (
        "YouTube is still asking you to sign in even with the imported cookies, or the cookies can't be read. They have probably expired.\n"
        "Export cookies.txt again, import it, and create the video again.\n\n"
        "Details: {error}"
    ),
    "cookies.blocked": (
        "YouTube is asking you to sign in, and clips can't be downloaded without cookies.\n"
        "Export your YouTube cookies.txt with a browser extension, import it with “Import cookies.txt…”, and create the video again."
    ),
    "cookies.openTutorial": "Open the guide to exporting cookies?",
    # ---- GUI：出片 ----
    "run.started": "Creating video: {path}",
    "run.preparing": "Preparing…",
    "run.unexpected": "Unexpected error: {error}",
    "run.noOutput": "No video created",
    "run.noOutputLog": "No video created: {message}",
    "run.finished": "Done!\n{path}",
    "run.partial": "The video was created, but some clips failed to download ({count}). These segments show a still image instead:",
    "run.replaceClips": "You can replace these clips on the CRITShowCase page, export again, and create the video again.",
    "run.openReleases": "Open the download page?",
    "run.error": "Something went wrong: {error}",
    "run.confirmClose": "The video isn't finished yet. Close anyway?\nClips that are already downloaded stay in the cache, so they won't be downloaded again next time.",
    # ---- GUI：匯出 cookies 的教學 ----
    "tutorial.title": "How to export YouTube cookies",
    "tutorial.heading": "Before creating a video, export your YouTube cookies.txt with a browser extension and import it into CRITShowCase.",
    "tutorial.why": (
        "Why a private window? YouTube keeps replacing the login cookies in normal windows, so cookies exported from a normal window soon stop working. "
        "If you sign in using a private window, export, and close it right away, the browser can't replace those cookies and they last longer."
    ),
    "tutorial.account": "Use a secondary account: YouTube may temporarily or permanently disable accounts used to download videos.",
    "tutorial.secret": "cookies.txt is as good as your YouTube login: anyone who has it can use your account. Don't share it, and delete the original file after importing.",
    "tutorial.expired": "If YouTube asks you to sign in again later, the cookies have expired. Export and import them again with the same steps.",
    "tutorial.more": "More details: ",
    "tutorial.openStore": "open the extension page",
    "tutorial.stepInstall": "Install the “{extension}” extension: {link}",
    "tutorial.stepAllow": "Allow it to run in {window}s.\n{how}",
    "tutorial.stepLogin": "Close every {window} you have open, then open a new one ({shortcut}) and sign in to YouTube.",
    "tutorial.stepRobots": "In the same tab, open {link} and stay on that page. Keep it as the only tab in the {window}.",
    "tutorial.stepExport": "Click the “{extension}” extension at the top right of the browser, export the cookies for the current site (youtube.com), and save them as cookies.txt.",
    "tutorial.stepClose": "Close the {window} right away, and don't open this login session again.",
    "tutorial.stepImport": "Come back here and import cookies.txt:",
    "tutorial.chromium.tab": "Chrome / Edge",
    "tutorial.chromium.window": "Incognito (Edge: InPrivate) window",
    "tutorial.chromium.allow": (
        "Chrome: enter chrome://extensions in the address bar, click “Details” on Get cookies.txt LOCALLY, and turn on “Allow in Incognito”.\n"
        "Edge: enter edge://extensions in the address bar, click “Details” on Get cookies.txt LOCALLY, and check “Allow in InPrivate”."
    ),
    "tutorial.chromium.warning": (
        "Make sure the name ends with LOCALLY. A nearly identical extension called “Get cookies.txt” was reported as malware and removed from the store; "
        "if you ever installed it, remove it now. Edge can install straight from the Chrome Web Store (it asks once whether to allow extensions from other stores)."
    ),
    "tutorial.firefox.tab": "Firefox",
    "tutorial.firefox.window": "private window",
    "tutorial.firefox.allow": "Open “Add-ons and themes” (Ctrl+Shift+A), click cookies.txt, and set “Run in Private Windows” to “Allow”.",
}
