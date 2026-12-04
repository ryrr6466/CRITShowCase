"""日本語。"""

MESSAGES = {
    # ---- 共用 ----
    "version.missing": "（未インストール）",
    "tool.incompleteMac": "CRITShowCase.app のファイルが不足しています（{name} が見つかりません）。ダウンロードして解凍し直し、アプリの中のファイルは変更しないでください。",
    "tool.incomplete": "critshowcase のファイルが不足しています（{name} が見つかりません）。ダウンロードした zip を解凍し直し、フォルダーごと使ってください（critshowcase.exe だけをコピーしないでください）。",
    "tool.ffmpegHint": "ffmpeg が見つかりません。ffmpeg（https://ffmpeg.org/download.html）をインストールし、コマンドラインで ffmpeg を実行できることを確認してください。",
    "tool.ytDlpHint": "yt-dlp が見つかりません。pip install -U \"yt-dlp[default]\" を実行してから、もう一度お試しください。",
    "tool.ffmpegFailed": "ffmpeg でエラーが発生しました：{detail}",
    # ---- 影片專案 ----
    "project.notProject": "CRITLOG の動画プロジェクトではありません。",
    "project.noJson": "{name} に project.json がありません。CRITShowCase で書き出した zip を使ってください。",
    "project.newerSchema": "この動画プロジェクトのバージョン（schema {schema}）には対応していません。critshowcase を更新してください。",
    "project.frameMissing": "画面の画像が見つかりません：{name}",
    # ---- 出片進度與結果 ----
    "job.sourceMissing": "ファイルが見つかりません：{path}",
    "job.updateHint": "すべてのクリップのダウンロードに失敗しました。YouTube の仕様が変わった可能性があります。{url} から最新版の critshowcase をダウンロードして、もう一度お試しください。",
    "progress.download": "クリップをダウンロード中 {current} / {total}：{id}",
    "progress.compose": "シーンを合成中 {current} / {total}",
    "progress.join": "mp4 を書き出し中",
    "progress.done": "完了：{path}",
    "failure.unreadable": "クリップのファイルを読み込めません（--refresh を付けると再ダウンロードできます）",
    "failure.fileMissing": "ダウンロードは完了しましたが、ファイルが見つかりません",
    "failure.private": "非公開の動画です",
    "failure.removed": "動画が削除されたか、視聴できません",
    "failure.region": "お住まいの地域では視聴できない動画です",
    "failure.age": "年齢制限のある動画です",
    "failure.network": "ネットワークエラー",
    "failure.line": "シーン {position}  {id}  {reason}",
    "failure.heading": "{count} 個のクリップをダウンロードできなかったため、次のシーンは静止画になりました：",
    # ---- 下載被擋、cookies ----
    "blocked.cookieFileMissing": "Cookie ファイルが見つかりません：{path}",
    "blocked.cookieFileUnreadable": "Cookie ファイル {path} を読み込めません：{detail}。Netscape 形式の cookies.txt か確認してください。",
    "blocked.browserLocked": (
        "{browser} の Cookie を読み込めません。Windows の Edge／Chrome は、起動中は Cookie のデータベースをロックします。"
        "{browser} を（バックグラウンドのプロセスも含めて）完全に終了してから、もう一度お試しください。それでも読み込めない場合は、--cookies-from-browser firefox を使うか、"
        "ブラウザの拡張機能で cookies.txt を書き出して --cookies cookies.txt を使ってください。"
    ),
    "blocked.browserUnreadable": "{browser} の Cookie を読み込めません：{detail}",
    "blocked.botCheckWithCookies": "Cookie を使っても YouTube にログインを求められました。そのブラウザで YouTube にログインしているか確認するか、Cookie を書き出し直してください。",
    "blocked.botCheck": "YouTube にログインを求められたため、このパソコンでは今ダウンロードできません。--cookies-from-browser firefox（YouTube にログインしているブラウザ名に置き換え）を付けて、もう一度お試しください。",
    "cookies.missing": "Cookie ファイルが見つかりません：{path}",
    "cookies.notNetscape": "{name} は Netscape 形式の cookies.txt ではありません（JSON 形式は使えません）。ブラウザの拡張機能で書き出し直してください。",
    "cookies.unreadable": "{name} を読み込めません：{detail}",
    "cookies.empty": "{name} に Cookie が入っていません。ブラウザの拡張機能で書き出した Netscape 形式の cookies.txt か確認してください。",
    "cookies.noYouTube": (
        "{name} に youtube.com の Cookie がありません。"
        "YouTube のページ（youtube.com/robots.txt など）を開いた状態で、そのサイトの Cookie を書き出してください。"
    ),
    # ---- 命令列 ----
    "cli.dragAndDrop": (
        "critshowcase：CRITShowCase のページで書き出した動画プロジェクトの zip を critshowcase.exe にドラッグすると、動画の作成が始まります。\n"
        "動画は zip と同じ場所に保存されます。その他のオプションは、コマンドラインで critshowcase.exe --help を実行してください。"
    ),
    "cli.error": "critshowcase：{error}",
    "cli.replaceClips": "これらのクリップを差し替える場合は、CRITShowCase のページで変更し、書き出し直してからもう一度実行してください。",
    "cli.pressEnter": "Enter キーを押すとウィンドウを閉じます…",
    "cli.description": "CRITShowCase（B50 動画）で書き出した動画プロジェクトから mp4 を作成します。",
    "cli.version": "critshowcase と yt-dlp のバージョンを表示して終了",
    "cli.input": "サイトで書き出した zip、または解凍した project.json",
    "cli.output": "出力する mp4 のパス（省略すると入力ファイルと同じ場所）",
    "cli.cookiesFromBrowser": "YouTube にログインを求められたとき、このブラウザの Cookie を使う（例：firefox、chrome）",
    "cli.cookies": "YouTube にログインを求められたとき、書き出した cookies.txt を使う",
    "cli.verbose": "yt-dlp の詳細なメッセージを表示（ダウンロード失敗時のデバッグ用）",
    "cli.refresh": "キャッシュを使わず、すべてのクリップを再ダウンロード（キャッシュは {path} にあり、削除しても問題ありません）",
    # ---- GUI：開不了視窗 ----
    "gui.noTkinter": (
        "critshowcase-gui：この Python には tkinter がないため、ウィンドウを開けません。\n"
        "Linux では python3-tk をインストールしてください（例：sudo apt install python3-tk）。macOS では python.org のインストーラーで Python をインストールしてください。\n"
        "コマンドラインでも使えます：critshowcase <動画プロジェクトの zip>"
    ),
    "gui.noWindow": "critshowcase-gui：ウィンドウを開けません：{error}",
    # ---- GUI：主視窗 ----
    "app.title": "CRITShowCase 動画作成ツール",
    "app.headerTitle": "ShowCase 動画作成ツール",
    "app.headerSubtitle": "B50 の動画プロジェクトから mp4 を作成",
    "app.ready": "動画プロジェクトを選んで「動画を作成」を押してください。",
    "app.files": "ファイル",
    "app.project": "プロジェクト",
    "app.choose": "選択…",
    "app.projectHint": "サイトで書き出した zip か project.json。アプリのアイコンにドラッグしても開けます。",
    "app.output": "出力する mp4",
    "app.saveAs": "保存先…",
    "app.importCookies": "cookies.txt を読み込む…",
    "app.clearCookies": "削除",
    "app.howToExport": "Cookie の書き出し方",
    "app.refresh": "キャッシュを使わず、すべてのクリップを再ダウンロード",
    "app.start": "動画を作成",
    "app.copyLog": "ログをコピー",
    "app.openFolder": "フォルダーを開く",
    "app.cookiesImported": "読み込み済み（{time}）。動画の作成時に使います。",
    "app.cookiesMissing": "未設定。YouTube にブロックされないよう、先に読み込んでください。",
    # ---- GUI：選檔 ----
    "dialog.chooseProject": "動画プロジェクトを選択",
    "dialog.projectFiles": "動画プロジェクト",
    "dialog.allFiles": "すべてのファイル",
    "dialog.mp4Files": "mp4 動画",
    "dialog.chooseCookies": "書き出した cookies.txt を選択",
    "dialog.busyProject": "動画の作成中はプロジェクトを変更できません。終わるまでお待ちください。",
    # ---- GUI：cookies ----
    "cookies.busy": "動画の作成中は Cookie を読み込めません。終わるまでお待ちください。",
    "cookies.notImported": "読み込めませんでした：{error}",
    "cookies.importedLog": "Cookie を読み込みました。",
    "cookies.imported": (
        "Cookie を読み込みました。今後の動画作成で使います。\n\n"
        "元の {name} は削除してかまいません。この Cookie があれば他の人でもあなたの YouTube アカウントを使えてしまうため、ダウンロードフォルダーに残したり、人に渡したりしないでください。"
    ),
    "cookies.confirmClear": "読み込んだ Cookie を削除しますか？",
    "cookies.clearedLog": "Cookie を削除しました。",
    "cookies.blockedWithCookies": (
        "読み込んだ Cookie を使っても YouTube にログインを求められたか、Cookie を読み込めませんでした。Cookie の期限が切れている可能性があります。\n"
        "cookies.txt を書き出し直して読み込み、もう一度動画を作成してください。\n\n"
        "詳細：{error}"
    ),
    "cookies.blocked": (
        "YouTube にログインを求められました。Cookie がないとダウンロードできません。\n"
        "ブラウザの拡張機能で YouTube の cookies.txt を書き出し、「cookies.txt を読み込む…」で読み込んでから、もう一度動画を作成してください。"
    ),
    "cookies.openTutorial": "Cookie の書き出し方の説明を開きますか？",
    # ---- GUI：出片 ----
    "run.started": "動画の作成を開始：{path}",
    "run.preparing": "準備中…",
    "run.unexpected": "予期しないエラーが発生しました：{error}",
    "run.noOutput": "動画は作成されませんでした",
    "run.noOutputLog": "動画は作成されませんでした：{message}",
    "run.finished": "完了しました！\n{path}",
    "run.partial": "動画は作成できましたが、{count} 個のクリップをダウンロードできなかったため、次のシーンは静止画になりました：",
    "run.replaceClips": "これらのクリップを差し替える場合は、CRITShowCase のページで変更し、書き出し直してからもう一度作成してください。",
    "run.openReleases": "ダウンロードページを開きますか？",
    "run.error": "エラーが発生しました：{error}",
    "run.confirmClose": "動画の作成がまだ終わっていません。閉じますか？\nダウンロード済みのクリップはキャッシュに残るので、次回は再ダウンロードしません。",
    # ---- GUI：匯出 cookies 的教學 ----
    "tutorial.title": "YouTube の Cookie の書き出し方",
    "tutorial.heading": "動画を作成する前に、ブラウザの拡張機能で YouTube の cookies.txt を書き出し、CRITShowCase に読み込んでください。",
    "tutorial.why": (
        "なぜシークレット ウィンドウを使うの？ YouTube は通常のウィンドウのログイン Cookie を頻繁に更新するため、通常のウィンドウから書き出した Cookie はすぐに使えなくなります。"
        "シークレット ウィンドウでログインし、書き出してすぐに閉じれば、その Cookie は更新されず、長く使えます。"
    ),
    "tutorial.account": "サブアカウントの利用をおすすめします。動画のダウンロードに使ったアカウントは、YouTube に一時的または永久に停止されることがあります。",
    "tutorial.secret": "cookies.txt を手に入れた人は、あなたの YouTube アカウントを使えます。人に渡さず、読み込んだら元のファイルは削除してください。",
    "tutorial.expired": "後でまた YouTube にログインを求められたら、Cookie の期限切れです。同じ手順で書き出し、読み込み直してください。",
    "tutorial.more": "詳しい説明（英語）：",
    "tutorial.openStore": "拡張機能のページを開く",
    "tutorial.stepInstall": "拡張機能「{extension}」をインストールします：{link}",
    "tutorial.stepAllow": "{window}で実行できるようにします。\n{how}",
    "tutorial.stepLogin": "開いている{window}をすべて閉じてから、新しく開き直し（{shortcut}）、YouTube にログインします。",
    "tutorial.stepRobots": "同じタブで {link} を開き、そのままにします。{window}のタブはこの 1 つだけにしてください。",
    "tutorial.stepExport": "ブラウザ右上の拡張機能「{extension}」をクリックし、現在のサイト（youtube.com）の Cookie を cookies.txt として書き出します。",
    "tutorial.stepClose": "すぐに{window}を閉じます。このログインセッションは二度と開かないでください。",
    "tutorial.stepImport": "ここに戻って cookies.txt を読み込みます：",
    "tutorial.chromium.tab": "Chrome／Edge",
    "tutorial.chromium.window": "シークレット ウィンドウ（Edge は InPrivate ウィンドウ）",
    "tutorial.chromium.allow": (
        "Chrome：アドレスバーに chrome://extensions と入力し、Get cookies.txt LOCALLY の「詳細」を押して「シークレット モードでの実行を許可する」をオンにします。\n"
        "Edge：アドレスバーに edge://extensions と入力し、Get cookies.txt LOCALLY の「詳細」を押して「InPrivate で許可する」にチェックを入れます。"
    ),
    "tutorial.chromium.warning": (
        "名前の最後に LOCALLY が付いていることを確認してください。名前がよく似た「Get cookies.txt」はマルウェアと報告され、ストアから削除されました。"
        "以前インストールした場合は、すぐに削除してください。Edge でも Chrome ウェブストアから直接インストールできます（初回は、他のストアの拡張機能を許可するか確認されます）。"
    ),
    "tutorial.firefox.tab": "Firefox",
    "tutorial.firefox.window": "プライベートウィンドウ",
    "tutorial.firefox.allow": "「アドオンとテーマ」（Ctrl+Shift+A）を開いて cookies.txt をクリックし、「プライベートウィンドウでの実行」を「許可する」にします。",
}
