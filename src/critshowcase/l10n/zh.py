"""繁體中文（原文；其他語言照這份翻）。"""

MESSAGES = {
    # ---- 共用 ----
    "version.missing": "（未安裝）",
    "tool.incompleteMac": "CRITShowCase.app 不完整，找不到 {name}。請重新下載、解壓，不要更動 app 裡面的檔案。",
    "tool.incomplete": "critshowcase 安裝不完整，找不到 {name}。請重新解壓下載的 zip，整個資料夾一起使用（不要只複製 critshowcase.exe）。",
    "tool.ffmpegHint": "找不到 ffmpeg。請先安裝 ffmpeg（https://ffmpeg.org/download.html），並確認在命令列輸入 ffmpeg 可以執行。",
    "tool.ytDlpHint": "找不到 yt-dlp。請執行 pip install -U \"yt-dlp[default]\" 後再試。",
    "tool.ffmpegFailed": "ffmpeg 失敗：{detail}",
    # ---- 影片專案 ----
    "project.notProject": "這不是 CRITLOG 的影片專案。",
    "project.noJson": "{name} 裡沒有 project.json，請用 CRITShowCase 匯出的 zip。",
    "project.newerSchema": "看不懂這個影片專案的版本（schema {schema}），請更新 critshowcase。",
    "project.frameMissing": "找不到畫面檔：{name}",
    # ---- 出片進度與結果 ----
    "job.sourceMissing": "找不到檔案 {path}",
    "job.updateHint": "所有片段都下載失敗，可能是 YouTube 改版了。請到 {url} 下載最新版 critshowcase 後再試。",
    "progress.download": "下載片段 {current} / {total}：{id}",
    "progress.compose": "合成段落 {current} / {total}",
    "progress.join": "輸出 mp4",
    "progress.done": "完成：{path}",
    "failure.unreadable": "片段檔案無法讀取（可以加上 --refresh 重新下載）",
    "failure.fileMissing": "下載完成但找不到檔案",
    "failure.private": "影片設成私人",
    "failure.removed": "影片已刪除或無法觀看",
    "failure.region": "影片在你的地區無法觀看",
    "failure.age": "影片有年齡限制",
    "failure.network": "網路錯誤",
    "failure.line": "第 {position} 段  {id}  {reason}",
    "failure.heading": "有 {count} 個片段下載失敗，這些段落改成靜態畫面：",
    # ---- 下載被擋、cookies ----
    "blocked.cookieFileMissing": "找不到 cookies 檔：{path}",
    "blocked.cookieFileUnreadable": "讀不了 cookies 檔 {path}：{detail}。請確認是 Netscape 格式的 cookies.txt。",
    "blocked.browserLocked": (
        "讀不到 {browser} 的 cookies：Windows 上的 Edge／Chrome 開著時會鎖住 cookie 資料庫。"
        "請完全關閉 {browser}（包含背景執行的程序）後再試；還是不行的話，改用 --cookies-from-browser firefox，"
        "或用瀏覽器擴充功能匯出 cookies.txt 後改用 --cookies cookies.txt。"
    ),
    "blocked.browserUnreadable": "讀不到 {browser} 的 cookies：{detail}",
    "blocked.botCheckWithCookies": "YouTube 要求登入驗證，用了 cookies 仍然被擋。請確認那個瀏覽器已經登入 YouTube，或重新匯出 cookies 後再試。",
    "blocked.botCheck": "YouTube 要求登入驗證，這台電腦目前無法下載。請加上 --cookies-from-browser firefox（換成你登入 YouTube 的瀏覽器）再試。",
    "cookies.missing": "找不到 cookies 檔：{path}",
    "cookies.notNetscape": "{name} 不是 Netscape 格式的 cookies.txt（JSON 格式不行），請用瀏覽器擴充功能重新匯出。",
    "cookies.unreadable": "讀不了 {name}：{detail}",
    "cookies.empty": "{name} 裡沒有任何 cookie。請確認是瀏覽器擴充功能匯出的 Netscape 格式 cookies.txt。",
    "cookies.noYouTube": (
        "{name} 裡沒有 youtube.com 的 cookies。"
        "匯出時要停在 YouTube 的網頁上（例如 youtube.com/robots.txt），匯出這個網站的 cookies。"
    ),
    # ---- 命令列 ----
    "cli.dragAndDrop": (
        "critshowcase：把 CRITShowCase 頁面匯出的影片專案 zip 拖到 critshowcase.exe 上，就會開始出片。\n"
        "成品會放在 zip 旁邊。進階選項請在命令列執行 critshowcase.exe --help。"
    ),
    "cli.error": "critshowcase：{error}",
    "cli.replaceClips": "可以回 CRITShowCase 頁面換掉這些片段，重新匯出後再執行一次。",
    "cli.pressEnter": "按 Enter 關閉視窗…",
    "cli.description": "把 CRITShowCase（B50 影片）匯出的影片專案合成 mp4。",
    "cli.version": "印出 critshowcase 與 yt-dlp 的版本後結束",
    "cli.input": "網頁匯出的 zip，或解開後的 project.json",
    "cli.output": "輸出的 mp4 路徑（預設放在輸入檔旁邊）",
    "cli.cookiesFromBrowser": "YouTube 要求登入驗證時，使用這個瀏覽器的 cookies（例如 firefox、chrome）",
    "cli.cookies": "YouTube 要求登入驗證時，使用匯出的 cookies.txt",
    "cli.verbose": "印出 yt-dlp 的詳細訊息（下載失敗時除錯用）",
    "cli.refresh": "不用快取，所有片段重新下載（快取在 {path}，可以直接刪除）",
    # ---- GUI：開不了視窗 ----
    "gui.noTkinter": (
        "critshowcase-gui：這個 Python 沒有 tkinter，打不開視窗。\n"
        "Linux 請安裝 python3-tk（例如 sudo apt install python3-tk）；macOS 請改用 python.org 的安裝程式裝 Python。\n"
        "也可以改用命令列：critshowcase <影片專案 zip>"
    ),
    "gui.noWindow": "critshowcase-gui：打不開視窗：{error}",
    # ---- GUI：主視窗 ----
    "app.title": "CRITShowCase 出片工具",
    "app.headerTitle": "ShowCase 出片工具",
    "app.headerSubtitle": "把網頁匯出的 B50 影片專案合成 mp4",
    "app.ready": "選擇影片專案後，按「開始出片」。",
    "app.files": "檔案",
    "app.project": "影片專案",
    "app.choose": "選擇…",
    "app.projectHint": "網頁匯出的 zip 或 project.json；也可以把 zip 拖到程式圖示上打開。",
    "app.output": "輸出 mp4",
    "app.saveAs": "另存為…",
    "app.importCookies": "匯入 cookies.txt…",
    "app.clearCookies": "清除",
    "app.howToExport": "怎麼匯出 cookies？",
    "app.refresh": "不用快取，所有片段重新下載",
    "app.start": "開始出片",
    "app.copyLog": "複製紀錄",
    "app.openFolder": "開啟資料夾",
    "app.cookiesImported": "已匯入（{time}），出片時會使用。",
    "app.cookiesMissing": "未匯入。出片前請先匯入，YouTube 才不會擋下載。",
    # ---- GUI：選檔 ----
    "dialog.chooseProject": "選擇影片專案",
    "dialog.projectFiles": "影片專案",
    "dialog.allFiles": "所有檔案",
    "dialog.mp4Files": "mp4 影片",
    "dialog.chooseCookies": "選擇匯出的 cookies.txt",
    "dialog.busyProject": "出片中不能換影片專案，請等這次出片結束。",
    # ---- GUI：cookies ----
    "cookies.busy": "出片中不能匯入 cookies，請等這次出片結束。",
    "cookies.notImported": "沒有匯入：{error}",
    "cookies.importedLog": "已匯入 cookies。",
    "cookies.imported": (
        "已匯入 cookies，之後出片都會使用。\n\n"
        "原本的 {name} 可以刪掉了：cookies 等於你的 YouTube 登入狀態，不要留在下載資料夾或傳給別人。"
    ),
    "cookies.confirmClear": "要刪除匯入的 cookies 嗎？",
    "cookies.clearedLog": "已清除 cookies。",
    "cookies.blockedWithCookies": (
        "用了匯入的 cookies，YouTube 仍然要求登入驗證，或 cookies 讀不了：cookies 可能已經失效。\n"
        "請重新匯出 cookies.txt、匯入後再出片一次。\n\n"
        "詳細原因：{error}"
    ),
    "cookies.blocked": (
        "YouTube 要求登入驗證，沒有匯入 cookies 無法下載。\n"
        "請先用瀏覽器擴充功能匯出 YouTube 的 cookies.txt，按「匯入 cookies.txt…」匯入後再出片一次。"
    ),
    "cookies.openTutorial": "要打開匯出 cookies 的教學嗎？",
    # ---- GUI：出片 ----
    "run.started": "開始出片：{path}",
    "run.preparing": "準備中…",
    "run.unexpected": "發生沒有預料到的錯誤：{error}",
    "run.noOutput": "沒有輸出",
    "run.noOutputLog": "沒有輸出：{message}",
    "run.finished": "完成！\n{path}",
    "run.partial": "影片輸出了，但有 {count} 個片段下載失敗，這些段落改成靜態畫面：",
    "run.replaceClips": "可以回 CRITShowCase 頁面換掉這些片段，重新匯出後再出一次。",
    "run.openReleases": "要打開下載頁面嗎？",
    "run.error": "發生錯誤：{error}",
    "run.confirmClose": "影片還沒輸出完成，確定要關閉嗎？\n已經下載好的片段會留在快取，下次不必重新下載。",
    # ---- GUI：匯出 cookies 的教學 ----
    "tutorial.title": "怎麼匯出 YouTube cookies",
    "tutorial.heading": "出片前請先用瀏覽器擴充功能匯出 YouTube 的 cookies.txt，再匯入 CRITShowCase。",
    "tutorial.why": (
        "為什麼要用無痕視窗？YouTube 會一直更換一般視窗裡的登入 cookies，從一般視窗匯出的 cookies 很快就會失效。"
        "在無痕視窗登入、匯出後立刻關掉，那組 cookies 就不會再被瀏覽器換掉，可以用比較久。"
    ),
    "tutorial.account": "建議用分身帳號登入：YouTube 可能會暫時或永久停用被拿來下載影片的帳號。",
    "tutorial.secret": "cookies.txt 等於你的 YouTube 登入狀態，拿到它的人就能用你的帳號。不要傳給別人，匯入後可以把原始檔刪掉。",
    "tutorial.expired": "之後又出現「YouTube 要求登入驗證」，就是 cookies 失效了，照同樣的步驟重新匯出、匯入一次即可。",
    "tutorial.more": "詳細說明（英文）：",
    "tutorial.openStore": "打開擴充功能頁面",
    "tutorial.stepInstall": "安裝擴充功能「{extension}」：{link}",
    "tutorial.stepAllow": "讓它可以在{window}執行。\n{how}",
    "tutorial.stepLogin": "開一個新的{window}（{shortcut}），登入 YouTube。先把其他{window}都關掉。",
    "tutorial.stepRobots": "在同一個分頁打開 {link}，停在這一頁；{window}裡只留這一個分頁。",
    "tutorial.stepExport": "點瀏覽器右上角的「{extension}」擴充功能，匯出目前網站（youtube.com）的 cookies，存成 cookies.txt。",
    "tutorial.stepClose": "立刻關掉整個{window}，之後不要再打開這個登入工作階段。",
    "tutorial.stepImport": "回到這裡匯入 cookies.txt：",
    "tutorial.chromium.tab": "Chrome／Edge",
    "tutorial.chromium.window": "無痕視窗（Edge 叫 InPrivate 視窗）",
    "tutorial.chromium.allow": (
        "Chrome：在網址列輸入 chrome://extensions，找到 Get cookies.txt LOCALLY 按「詳細資料」，開啟「在無痕模式中允許」。\n"
        "Edge：在網址列輸入 edge://extensions，找到 Get cookies.txt LOCALLY 按「詳細資料」，勾選「在 InPrivate 中允許」。"
    ),
    "tutorial.chromium.warning": (
        "請認明名稱最後有 LOCALLY。另一個名字只差一個字的「Get cookies.txt」被回報是惡意程式、已經從商店下架；"
        "以前裝過的話請立刻移除。Edge 也可以直接從 Chrome 線上應用程式商店安裝（第一次會問要不要允許其他商店的擴充功能）。"
    ),
    "tutorial.firefox.tab": "Firefox",
    "tutorial.firefox.window": "隱私視窗",
    "tutorial.firefox.allow": "打開「附加元件與佈景主題」（Ctrl+Shift+A），點 cookies.txt，在「在隱私視窗中執行」選「允許」。",
}
