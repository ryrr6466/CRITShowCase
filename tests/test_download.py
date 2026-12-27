"""seam：YtDlpDownloader 用真的 yt-dlp 切片段；影片來自本機的 HTTP 伺服器，不連 YouTube。"""
import http.server
import subprocess
import threading
from contextlib import contextmanager
from functools import partial

import pytest

from conftest import duration
from critshowcase.download import YtDlpDownloader
from critshowcase.ffmpeg import ToolMissing
from critshowcase.project import Clip
from test_cli import FFMPEG, frozen_app


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.fixture
def local_video(monkeypatch, tmp_path):
    """yt-dlp 不管要哪支影片，都改抓本機伺服器上 10 秒的影片。"""
    from yt_dlp import YoutubeDL

    folder = tmp_path / "server"
    folder.mkdir()
    subprocess.run(
        [FFMPEG, "-v", "error", "-f", "lavfi", "-i", "testsrc=s=160x90:r=30:d=10", "-f", "lavfi", "-i", "sine=d=10",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(folder / "video.mp4")],
        check=True, capture_output=True,
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(folder)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    info = {
        "id": "aaaaaaaaaaa", "title": "video", "extractor": "test", "extractor_key": "Test", "duration": 10,
        "formats": [{
            "format_id": "1", "url": f"http://127.0.0.1:{server.server_port}/video.mp4", "ext": "mp4", "protocol": "http",
            "vcodec": "h264", "acodec": "aac", "width": 160, "height": 90,
        }],
    }
    monkeypatch.setattr(YoutubeDL, "extract_info", lambda self, url, download=True: self.process_ie_result(info, download=download))
    yield
    server.shutdown()
    server.server_close()


@contextmanager
def no_ffmpeg_on_path(monkeypatch):
    from yt_dlp.postprocessor.ffmpeg import FFmpegPostProcessor

    with monkeypatch.context() as m:
        m.setenv("PATH", "")
        # yt-dlp 會記得「PATH 上有 ffmpeg」；別的測試查過的話要忘掉
        m.setattr(FFmpegPostProcessor, "_version_cache", {None: None})
        yield


def test_packaged_app_cuts_clips_with_its_own_ffmpeg(local_video, monkeypatch, tmp_path):
    """玩家的電腦沒裝 ffmpeg 時，yt-dlp 也要用 exe 旁邊那份來切片段。"""
    frozen_app(monkeypatch, tmp_path / "app")
    with no_ffmpeg_on_path(monkeypatch):
        clip = YtDlpDownloader().fetch(Clip("aaaaaaaaaaa", 3.0), 2.0, tmp_path)

    assert duration(clip.path) == pytest.approx(2, abs=0.15)


def test_unusable_ffmpeg_stops_before_the_first_clip(monkeypatch, tmp_path):
    """yt-dlp 用不到 ffmpeg 的話每個片段都會失敗，一開始就要說，不要做出全是靜態畫面的影片。"""
    frozen_app(monkeypatch, tmp_path / "app", tools=False)

    with no_ffmpeg_on_path(monkeypatch), pytest.raises(ToolMissing, match="ffmpeg"):
        YtDlpDownloader()
