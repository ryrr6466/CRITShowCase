"""한국어."""

MESSAGES = {
    # ---- 共用 ----
    "version.missing": "(설치되지 않음)",
    "tool.incompleteMac": "CRITShowCase.app에 필요한 파일이 없습니다({name}). 다시 다운로드해 압축을 풀고, 앱 안의 파일은 변경하지 마세요.",
    "tool.incomplete": "critshowcase에 필요한 파일이 없습니다({name}). 다운로드한 zip의 압축을 다시 풀고 폴더째로 사용하세요(critshowcase.exe만 복사하지 마세요).",
    "tool.ffmpegHint": "ffmpeg를 찾을 수 없습니다. ffmpeg(https://ffmpeg.org/download.html)를 설치하고 명령줄에서 ffmpeg가 실행되는지 확인하세요.",
    "tool.ytDlpHint": "yt-dlp를 찾을 수 없습니다. pip install -U \"yt-dlp[default]\"를 실행한 뒤 다시 시도하세요.",
    "tool.ffmpegFailed": "ffmpeg 오류: {detail}",
    # ---- 影片專案 ----
    "project.notProject": "CRITLOG 영상 프로젝트가 아닙니다.",
    "project.noJson": "{name}에 project.json이 없습니다. CRITShowCase에서 내보낸 zip을 사용하세요.",
    "project.newerSchema": "지원하지 않는 영상 프로젝트 버전입니다(schema {schema}). critshowcase를 업데이트하세요.",
    "project.frameMissing": "화면 이미지를 찾을 수 없습니다: {name}",
    # ---- 出片進度與結果 ----
    "job.sourceMissing": "파일을 찾을 수 없습니다: {path}",
    "job.updateHint": "모든 클립을 다운로드하지 못했습니다. YouTube가 변경되었을 수 있습니다. {url} 에서 최신 버전의 critshowcase를 다운로드한 뒤 다시 시도하세요.",
    "progress.download": "클립 다운로드 중 {current} / {total}: {id}",
    "progress.compose": "장면 합성 중 {current} / {total}",
    "progress.join": "mp4 저장 중",
    "progress.done": "완료: {path}",
    "failure.unreadable": "클립 파일을 읽을 수 없습니다(--refresh를 붙이면 다시 다운로드합니다)",
    "failure.fileMissing": "다운로드는 끝났지만 파일을 찾을 수 없습니다",
    "failure.private": "비공개 영상",
    "failure.removed": "삭제되었거나 볼 수 없는 영상",
    "failure.region": "내 지역에서 볼 수 없는 영상",
    "failure.age": "연령 제한 영상",
    "failure.network": "네트워크 오류",
    "failure.line": "장면 {position}  {id}  {reason}",
    "failure.heading": "클립 {count}개를 다운로드하지 못해 다음 장면은 정지 화면으로 대체했습니다:",
    # ---- 下載被擋、cookies ----
    "blocked.cookieFileMissing": "쿠키 파일을 찾을 수 없습니다: {path}",
    "blocked.cookieFileUnreadable": "쿠키 파일을 읽을 수 없습니다: {path} ({detail}). Netscape 형식의 cookies.txt인지 확인하세요.",
    "blocked.browserLocked": (
        "{browser}의 쿠키를 읽을 수 없습니다. Windows의 Edge/Chrome은 실행 중일 때 쿠키 데이터베이스를 잠급니다. "
        "백그라운드 프로세스까지 포함해 {browser} 브라우저를 완전히 종료한 뒤 다시 시도하세요. 그래도 안 되면 --cookies-from-browser firefox를 사용하거나, "
        "브라우저 확장 프로그램으로 cookies.txt를 내보낸 뒤 --cookies cookies.txt를 사용하세요."
    ),
    "blocked.browserUnreadable": "{browser}의 쿠키를 읽을 수 없습니다: {detail}",
    "blocked.botCheckWithCookies": "쿠키를 사용해도 YouTube가 로그인을 요구합니다. 해당 브라우저에서 YouTube에 로그인되어 있는지 확인하거나 쿠키를 다시 내보내세요.",
    "blocked.botCheck": "YouTube가 로그인을 요구해 지금은 이 컴퓨터에서 다운로드할 수 없습니다. --cookies-from-browser firefox(YouTube에 로그인한 브라우저 이름으로 변경)를 붙여 다시 시도하세요.",
    "cookies.missing": "쿠키 파일을 찾을 수 없습니다: {path}",
    "cookies.notNetscape": "{name} 파일은 Netscape 형식의 cookies.txt가 아닙니다(JSON 형식은 사용할 수 없습니다). 브라우저 확장 프로그램으로 다시 내보내세요.",
    "cookies.unreadable": "{name} 파일을 읽을 수 없습니다: {detail}",
    "cookies.empty": "{name} 파일에 쿠키가 없습니다. 브라우저 확장 프로그램으로 내보낸 Netscape 형식의 cookies.txt인지 확인하세요.",
    "cookies.noYouTube": (
        "{name} 파일에 youtube.com 쿠키가 없습니다. "
        "YouTube 페이지(예: youtube.com/robots.txt)를 연 상태에서 해당 사이트의 쿠키를 내보내세요."
    ),
    # ---- 命令列 ----
    "cli.dragAndDrop": (
        "critshowcase: CRITShowCase 페이지에서 내보낸 영상 프로젝트 zip을 critshowcase.exe 위로 끌어다 놓으면 영상 제작이 시작됩니다.\n"
        "완성된 영상은 zip과 같은 위치에 저장됩니다. 다른 옵션은 명령줄에서 critshowcase.exe --help를 실행해 확인하세요."
    ),
    "cli.error": "critshowcase: {error}",
    "cli.replaceClips": "이 클립들을 바꾸려면 CRITShowCase 페이지에서 교체하고 다시 내보낸 뒤 한 번 더 실행하세요.",
    "cli.pressEnter": "Enter 키를 누르면 창이 닫힙니다…",
    "cli.description": "CRITShowCase(B50 영상)에서 내보낸 영상 프로젝트를 mp4로 만듭니다.",
    "cli.version": "critshowcase와 yt-dlp 버전을 표시하고 종료",
    "cli.input": "웹사이트에서 내보낸 zip 또는 압축을 푼 project.json",
    "cli.output": "저장할 mp4 경로(기본값: 입력 파일과 같은 위치)",
    "cli.cookiesFromBrowser": "YouTube가 로그인을 요구할 때 이 브라우저의 쿠키를 사용(예: firefox, chrome)",
    "cli.cookies": "YouTube가 로그인을 요구할 때 내보낸 cookies.txt를 사용",
    "cli.verbose": "yt-dlp의 자세한 메시지 표시(다운로드 실패 시 디버깅용)",
    "cli.refresh": "캐시를 사용하지 않고 모든 클립을 다시 다운로드(캐시는 {path} 에 있으며 삭제해도 됩니다)",
    # ---- GUI：開不了視窗 ----
    "gui.noTkinter": (
        "critshowcase-gui: 이 Python에는 tkinter가 없어 창을 열 수 없습니다.\n"
        "Linux에서는 python3-tk를 설치하세요(예: sudo apt install python3-tk). macOS에서는 python.org의 설치 프로그램으로 Python을 설치하세요.\n"
        "명령줄로도 사용할 수 있습니다: critshowcase <영상 프로젝트 zip>"
    ),
    "gui.noWindow": "critshowcase-gui: 창을 열 수 없습니다: {error}",
    # ---- GUI：主視窗 ----
    "app.title": "CRITShowCase 영상 제작 도구",
    "app.headerTitle": "ShowCase 영상 제작 도구",
    "app.headerSubtitle": "B50 영상 프로젝트를 mp4로 만들기",
    "app.ready": "영상 프로젝트를 선택한 뒤 ‘영상 만들기’를 누르세요.",
    "app.files": "파일",
    "app.project": "영상 프로젝트",
    "app.choose": "선택…",
    "app.projectHint": "웹사이트에서 내보낸 zip 또는 project.json. 앱 아이콘에 끌어다 놓아도 열립니다.",
    "app.output": "저장할 mp4",
    "app.saveAs": "저장 위치…",
    "app.importCookies": "cookies.txt 가져오기…",
    "app.clearCookies": "삭제",
    "app.howToExport": "쿠키는 어떻게 내보내나요?",
    "app.refresh": "캐시를 사용하지 않고 모든 클립 다시 다운로드",
    "app.start": "영상 만들기",
    "app.copyLog": "로그 복사",
    "app.openFolder": "폴더 열기",
    "app.cookiesImported": "가져옴({time}). 영상을 만들 때 사용합니다.",
    "app.cookiesMissing": "없음. YouTube가 다운로드를 막지 않도록 먼저 가져오세요.",
    # ---- GUI：選檔 ----
    "dialog.chooseProject": "영상 프로젝트 선택",
    "dialog.projectFiles": "영상 프로젝트",
    "dialog.allFiles": "모든 파일",
    "dialog.mp4Files": "mp4 영상",
    "dialog.chooseCookies": "내보낸 cookies.txt 선택",
    "dialog.busyProject": "영상을 만드는 중에는 프로젝트를 바꿀 수 없습니다. 끝날 때까지 기다려 주세요.",
    # ---- GUI：cookies ----
    "cookies.busy": "영상을 만드는 중에는 쿠키를 가져올 수 없습니다. 끝날 때까지 기다려 주세요.",
    "cookies.notImported": "가져오지 못했습니다: {error}",
    "cookies.importedLog": "쿠키를 가져왔습니다.",
    "cookies.imported": (
        "쿠키를 가져왔습니다. 앞으로 영상을 만들 때마다 사용합니다.\n\n"
        "원본 {name} 파일은 삭제해도 됩니다. 쿠키가 있으면 누구나 내 YouTube 계정을 사용할 수 있으니 다운로드 폴더에 남겨 두거나 다른 사람에게 주지 마세요."
    ),
    "cookies.confirmClear": "가져온 쿠키를 삭제할까요?",
    "cookies.clearedLog": "쿠키를 삭제했습니다.",
    "cookies.blockedWithCookies": (
        "가져온 쿠키를 사용했지만 YouTube가 여전히 로그인을 요구했거나, 쿠키를 읽지 못했습니다. 쿠키가 만료되었을 수 있습니다.\n"
        "cookies.txt를 다시 내보내고 가져온 뒤 영상을 다시 만드세요.\n\n"
        "자세한 원인: {error}"
    ),
    "cookies.blocked": (
        "YouTube가 로그인을 요구합니다. 쿠키가 없으면 다운로드할 수 없습니다.\n"
        "브라우저 확장 프로그램으로 YouTube의 cookies.txt를 내보내고 ‘cookies.txt 가져오기…’로 가져온 뒤 영상을 다시 만드세요."
    ),
    "cookies.openTutorial": "쿠키 내보내기 안내를 열까요?",
    # ---- GUI：出片 ----
    "run.started": "영상 만들기 시작: {path}",
    "run.preparing": "준비 중…",
    "run.unexpected": "예기치 않은 오류가 발생했습니다: {error}",
    "run.noOutput": "영상을 만들지 못했습니다",
    "run.noOutputLog": "영상을 만들지 못했습니다: {message}",
    "run.finished": "완료!\n{path}",
    "run.partial": "영상은 만들었지만 클립 {count}개를 다운로드하지 못해 다음 장면은 정지 화면으로 대체했습니다:",
    "run.replaceClips": "이 클립들을 바꾸려면 CRITShowCase 페이지에서 교체하고 다시 내보낸 뒤 영상을 다시 만드세요.",
    "run.openReleases": "다운로드 페이지를 열까요?",
    "run.error": "오류가 발생했습니다: {error}",
    "run.confirmClose": "아직 영상을 만드는 중입니다. 닫을까요?\n이미 다운로드한 클립은 캐시에 남아 다음에 다시 다운로드하지 않습니다.",
    # ---- GUI：匯出 cookies 的教學 ----
    "tutorial.title": "YouTube 쿠키 내보내는 방법",
    "tutorial.heading": "영상을 만들기 전에 브라우저 확장 프로그램으로 YouTube의 cookies.txt를 내보낸 뒤 CRITShowCase로 가져오세요.",
    "tutorial.why": (
        "왜 시크릿 창을 쓰나요? YouTube는 일반 창의 로그인 쿠키를 계속 바꾸기 때문에 일반 창에서 내보낸 쿠키는 금방 만료됩니다. "
        "시크릿 창에서 로그인하고 내보낸 뒤 바로 닫으면 브라우저가 그 쿠키를 바꾸지 않아 더 오래 쓸 수 있습니다."
    ),
    "tutorial.account": "부계정 사용을 권장합니다. 영상 다운로드에 사용한 계정은 YouTube가 일시적으로 또는 영구적으로 정지할 수 있습니다.",
    "tutorial.secret": "cookies.txt를 가진 사람은 내 YouTube 계정을 사용할 수 있습니다. 다른 사람에게 주지 말고, 가져온 뒤에는 원본 파일을 삭제하세요.",
    "tutorial.expired": "나중에 YouTube가 다시 로그인을 요구하면 쿠키가 만료된 것입니다. 같은 방법으로 다시 내보내고 가져오세요.",
    "tutorial.more": "자세한 설명(영어): ",
    "tutorial.openStore": "확장 프로그램 페이지 열기",
    "tutorial.stepInstall": "‘{extension}’ 확장 프로그램을 설치합니다: {link}",
    "tutorial.stepAllow": "{window}에서 실행되도록 허용합니다.\n{how}",
    "tutorial.stepLogin": "열려 있는 {window}을 모두 닫고 새로 연 뒤({shortcut}) YouTube에 로그인합니다.",
    "tutorial.stepRobots": "같은 탭에서 {link} 페이지를 열고 그대로 둡니다. {window}에는 이 탭 하나만 남겨 두세요.",
    "tutorial.stepExport": "브라우저 오른쪽 위의 ‘{extension}’ 확장 프로그램을 눌러 현재 사이트(youtube.com)의 쿠키를 cookies.txt로 저장합니다.",
    "tutorial.stepClose": "바로 {window}을 닫고, 이 로그인 세션을 다시 열지 마세요.",
    "tutorial.stepImport": "여기로 돌아와 cookies.txt를 가져옵니다:",
    "tutorial.chromium.tab": "Chrome/Edge",
    "tutorial.chromium.window": "시크릿(Edge는 InPrivate) 창",
    "tutorial.chromium.allow": (
        "Chrome: 주소창에 chrome://extensions를 입력하고 Get cookies.txt LOCALLY의 ‘세부정보’를 누른 뒤 ‘시크릿 모드에서 허용’을 켭니다.\n"
        "Edge: 주소창에 edge://extensions를 입력하고 Get cookies.txt LOCALLY의 ‘세부 정보’를 누른 뒤 ‘InPrivate에서 허용’을 선택합니다."
    ),
    "tutorial.chromium.warning": (
        "이름 끝에 LOCALLY가 있는지 확인하세요. 이름이 거의 같은 ‘Get cookies.txt’는 악성 코드로 신고되어 스토어에서 삭제되었습니다. "
        "예전에 설치했다면 바로 삭제하세요. Edge에서도 Chrome 웹 스토어에서 바로 설치할 수 있습니다(처음에는 다른 스토어의 확장 프로그램을 허용할지 묻습니다)."
    ),
    "tutorial.firefox.tab": "Firefox",
    "tutorial.firefox.window": "사생활 보호 창",
    "tutorial.firefox.allow": "‘부가 기능 및 테마’(Ctrl+Shift+A)를 열고 cookies.txt를 누른 뒤 ‘사생활 보호 창에서 실행’을 ‘허용’으로 설정합니다.",
}
