"""seam：render(project, output, downloader=…) 從頭到尾的合成，用 ffprobe 與抽樣像素檢查成品（spec §8.3）。"""
import subprocess
from pathlib import Path

import pytest

from conftest import BOX, CLIP, COLORS, H, W, FakeDownloader, close, duration, intro, mean_volume, outro, pixel, probe, song
from critshowcase.download import ClipFile
from critshowcase.project import load_project
from critshowcase import render as render_module
from critshowcase.render import JOIN_BATCH, render


def streams(path, kind):
    return [s for s in probe(path)["streams"] if s["codec_type"] == kind]


def test_static_project_becomes_mp4_of_frames_in_order(make_project, tmp_path):
    project = load_project(make_project([intro(seconds=2), song(1, seconds=3), song(2, seconds=3), outro(seconds=2)]))
    out = tmp_path / "out.mp4"

    render(project, out)

    video = streams(out, "video")[0]
    assert (video["width"], video["height"]) == (W, H)
    assert duration(out) == pytest.approx(10, abs=0.15)
    # 每段的畫面照順序出現（取每段中間的一格，畫面上影片框以外的地方）
    for t, color in [(1, COLORS[0]), (3.5, COLORS[1]), (6.5, COLORS[2]), (9, COLORS[3])]:
        assert close(pixel(out, t, W - 10, H - 10), color), t
    # 沒有片段的影片框露出黑底
    assert close(pixel(out, 3.5, BOX["x"] + BOX["w"] // 2, BOX["y"] + BOX["h"] // 2), (0, 0, 0))
    # 有音軌，而且是靜音
    assert streams(out, "audio")
    assert mean_volume(out, 0, 10) < -80


BOX_CENTER = (BOX["x"] + BOX["w"] // 2, BOX["y"] + BOX["h"] // 2)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def test_clip_plays_inside_video_box_under_frame(make_project, tmp_path):
    project = load_project(make_project([intro(seconds=2), song(1, seconds=3, clip=CLIP), outro(seconds=2)]))
    downloader = FakeDownloader(size=(160, 90))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=downloader)

    # 只要求需要的那一段
    assert downloader.calls == [("dQw4w9WgXcQ", 12.0, 3)]
    assert duration(out) == pytest.approx(7, abs=0.15)
    # 16:9 片段剛好填滿影片框；框外仍是畫面
    assert close(pixel(out, 3.5, *BOX_CENTER), WHITE)
    assert close(pixel(out, 3.5, BOX["x"] + 2, BOX["y"] + 2), WHITE)
    assert close(pixel(out, 3.5, BOX["x"] - 3, BOX_CENTER[1]), COLORS[1])
    assert close(pixel(out, 3.5, W - 10, H - 10), COLORS[1])
    # 歌曲段落有片段的聲音，開頭與結尾靜音
    assert mean_volume(out, 2.3, 2.4) > -40
    assert mean_volume(out, 0, 1.8) < -80
    assert mean_volume(out, 5.2, 1.6) < -80


@pytest.mark.parametrize(
    "size, bar_point",
    [
        ((160, 120), (BOX["x"] + 5, BOX_CENTER[1])),  # 4:3 → 左右補黑邊
        ((90, 160), (BOX["x"] + 40, BOX_CENTER[1])),  # 直式（Shorts）→ 左右補更寬的黑邊
        ((240, 60), (BOX_CENTER[0], BOX["y"] + 5)),  # 4:1 → 上下補黑邊
    ],
)
def test_clip_keeps_aspect_ratio_with_black_bars(make_project, tmp_path, size, bar_point):
    project = load_project(make_project([song(1, seconds=3, clip=CLIP)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader(size=size))

    assert close(pixel(out, 1.5, *BOX_CENTER), WHITE)
    assert close(pixel(out, 1.5, *bar_point), BLACK)


def test_short_clip_still_fills_segment_seconds(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=4, clip=CLIP), song(2, seconds=3)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader(length=1.5))

    assert duration(out) == pytest.approx(7, abs=0.15)
    # 片段放完後停在最後一格，下一段照時間開始
    assert close(pixel(out, 3, *BOX_CENTER), WHITE)
    assert close(pixel(out, 5.5, W - 10, H - 10), COLORS[1])


def test_long_clip_is_cut_to_segment_seconds(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=CLIP), song(2, seconds=3)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader(length=8))

    assert duration(out) == pytest.approx(6, abs=0.15)
    assert mean_volume(out, 3.3, 2.4) < -80


def test_clip_cut_from_a_longer_file_starts_at_its_offset(make_project, tmp_path):
    """快取給的是較長的舊片段時，從 offset 開始放；前 2 秒是黑底、靜音，之後才是這一段要的白底、有聲音。"""
    longer = tmp_path / "longer.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "lavfi", "-i", "color=black:s=160x90:r=30:d=2", "-f", "lavfi", "-i", "color=white:s=160x90:r=30:d=4",
         "-f", "lavfi", "-i", "sine=frequency=440:d=6",
         "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0[v];[2:a]volume=0:enable='lt(t,2)'[a]",
         "-map", "[v]", "-map", "[a]", "-pix_fmt", "yuv420p", str(longer)],
        check=True, capture_output=True,
    )

    class Longer:
        def fetch(self, clip, seconds, dest):
            return ClipFile(longer, 2.0)

    project = load_project(make_project([song(1, seconds=4, clip=CLIP)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=Longer())

    assert duration(out) == pytest.approx(4, abs=0.15)
    assert close(pixel(out, 0.04, *BOX_CENTER), WHITE)
    assert close(pixel(out, 3.9, *BOX_CENTER), WHITE)
    assert mean_volume(out, 0.6, 1) > -40
    # 淡出照切下來的長度算：結尾比中間小聲
    assert mean_volume(out, 3.8, 0.2) < mean_volume(out, 2, 1) - 3


def test_clip_without_audio_is_silent(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=CLIP)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader(audio=False))

    assert duration(out) == pytest.approx(3, abs=0.15)
    assert mean_volume(out, 0, 3) < -80


def test_missing_yt_dlp_is_reported(make_project, tmp_path, monkeypatch):
    import sys

    from critshowcase.ffmpeg import ToolMissing

    monkeypatch.setitem(sys.modules, "yt_dlp", None)
    project = load_project(make_project([song(1, seconds=3, clip=CLIP)]))

    with pytest.raises(ToolMissing, match="yt-dlp"):
        render(project, tmp_path / "out.mp4")


GOOD = {"youtubeId": "aaaaaaaaaaa", "start": 0}
GONE = {"youtubeId": "bbbbbbbbbbb", "start": 0}
BROKEN = {"youtubeId": "ccccccccccc", "start": 0}


def test_failed_download_becomes_static_segment_and_is_reported(make_project, tmp_path):
    project = load_project(make_project([intro(seconds=2), song(1, seconds=3, clip=GOOD), song(2, seconds=3, clip=GONE), outro(seconds=2)]))
    out = tmp_path / "out.mp4"

    report = render(project, out, downloader=FakeDownloader(fail={GONE["youtubeId"]}))

    assert duration(out) == pytest.approx(10, abs=0.15)
    # 下載成功的照常播放，失敗的那段是靜態畫面＋靜音
    assert close(pixel(out, 3.5, *BOX_CENTER), WHITE)
    assert close(pixel(out, 6.5, *BOX_CENTER), BLACK)
    assert close(pixel(out, 6.5, W - 10, H - 10), COLORS[2])
    assert mean_volume(out, 5.3, 2.4) < -80
    assert [(f.position, f.youtube_id, f.reason) for f in report.failures] == [(3, "bbbbbbbbbbb", "影片設成私人")]


def test_every_download_failing_still_outputs_whole_video(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=GONE), song(2, seconds=3, clip=GONE)]))
    out = tmp_path / "out.mp4"

    report = render(project, out, downloader=FakeDownloader(fail={GONE["youtubeId"]}))

    assert duration(out) == pytest.approx(6, abs=0.15)
    assert [f.position for f in report.failures] == [1, 2]


def test_unreadable_clip_is_treated_as_failed_download(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=BROKEN)]))
    out = tmp_path / "out.mp4"

    report = render(project, out, downloader=FakeDownloader(corrupt={BROKEN["youtubeId"]}))

    assert duration(out) == pytest.approx(3, abs=0.15)
    assert [f.youtube_id for f in report.failures] == ["ccccccccccc"]


def test_successful_render_reports_no_failures(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=GOOD)]))

    report = render(project, tmp_path / "out.mp4", downloader=FakeDownloader())

    assert report.failures == []


def test_crossfade_overlaps_neighbouring_segments(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3), song(2, seconds=3), song(3, seconds=3)], transition="crossfade"))
    out = tmp_path / "out.mp4"

    render(project, out)

    # 交疊 0.5 秒 × 2 處
    assert duration(out) == pytest.approx(8, abs=0.15)
    # 第一個交疊在 2.5～3.0 秒：中間那格是兩段畫面的混合
    mixed = pixel(out, 2.75, W - 10, H - 10)
    assert not close(mixed, COLORS[0], 30) and not close(mixed, COLORS[1], 30)
    assert close(mixed, tuple((a + b) // 2 for a, b in zip(COLORS[0], COLORS[1])), 50)
    # 交疊結束後是第二段，第二個交疊（5.0～5.5）之後是第三段
    assert close(pixel(out, 4, W - 10, H - 10), COLORS[1])
    assert close(pixel(out, 7, W - 10, H - 10), COLORS[2])


def test_cut_switches_without_mixing(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3), song(2, seconds=3)], transition="cut"))
    out = tmp_path / "out.mp4"

    render(project, out)

    assert duration(out) == pytest.approx(6, abs=0.15)
    assert close(pixel(out, 2.9, W - 10, H - 10), COLORS[0])
    assert close(pixel(out, 3.05, W - 10, H - 10), COLORS[1])


def test_single_segment_with_crossfade(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=GOOD)], transition="crossfade"))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader())

    assert duration(out) == pytest.approx(3, abs=0.15)


@pytest.mark.parametrize("length", [None, 1.5])
def test_clip_audio_fades_in_and_out(make_project, tmp_path, length):
    project = load_project(make_project([song(1, seconds=3, clip=GOOD)]))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader(length=length))

    middle = mean_volume(out, 0.6, 0.3)
    end = (length or 3)
    assert mean_volume(out, 0, 0.05) < middle - 10
    assert mean_volume(out, end - 0.05, 0.05) < middle - 10


def test_crossfade_blends_clip_audio_into_next_segment(make_project, tmp_path):
    project = load_project(make_project([song(1, seconds=3, clip=GOOD), song(2, seconds=3)], transition="crossfade"))
    out = tmp_path / "out.mp4"

    render(project, out, downloader=FakeDownloader())

    assert duration(out) == pytest.approx(5.5, abs=0.15)
    assert mean_volume(out, 1, 1) > -40
    assert mean_volume(out, 3.2, 2) < -80


def test_zero_second_crossfade_behaves_like_cut(make_project, tmp_path):
    data_segments = [song(1, seconds=3, clip=GOOD), song(2, seconds=3), song(3, seconds=3)]
    path = make_project(data_segments, transition="crossfade")
    import json

    data = json.loads(path.read_text(encoding="utf-8"))
    data["output"]["transitionSeconds"] = 0
    path.write_text(json.dumps(data), encoding="utf-8")
    out = tmp_path / "out.mp4"

    render(load_project(path), out, downloader=FakeDownloader())

    assert duration(out) == pytest.approx(9, abs=0.15)
    assert mean_volume(out, 3.2, 5.6) < -80


@pytest.mark.parametrize("transition", ["cut", "crossfade"])
def test_long_project_stays_under_windows_command_line_limit(make_project, tmp_path, monkeypatch, transition):
    """定數排行一支可以有上百段；Windows 的命令列上限是 32767 字元，超過就是 WinError 206。"""
    import subprocess

    from critshowcase import ffmpeg

    commands = []

    def fake_run(args, cwd=None):
        commands.append(subprocess.list2cmdline(["ffmpeg", "-y", "-v", "error", *args]))
        (Path(cwd or ".") / args[-1]).write_bytes(b"")

    monkeypatch.setattr(ffmpeg, "run", fake_run)
    project = load_project(make_project([song(n, seconds=6) for n in range(1, 301)], transition=transition))
    # 使用者的暫存資料夾路徑可能很長
    workdir = tmp_path / ("long-temp-folder-" * 4)
    workdir.mkdir()

    render(project, tmp_path / "out.mp4", workdir=workdir)

    assert max(len(command) for command in commands) < 8000
    # 串接分批進行，一次讀的檔案不超過 JOIN_BATCH 個（記憶體）
    joins = [command for command in commands if "-/filter_complex" in command]
    assert len(joins) > 1
    assert max(command.split().count("-i") for command in joins) <= JOIN_BATCH


@pytest.mark.parametrize("transition", ["cut", "crossfade"])
def test_batched_join_keeps_the_same_timeline(make_project, tmp_path, monkeypatch, transition):
    # 每批 2 個：5 段 → 3 個中間檔（最後一段單獨一批直接沿用）→ 2 個 → 輸出
    monkeypatch.setattr(render_module, "JOIN_BATCH", 2)
    project = load_project(make_project([song(n, seconds=2) for n in range(1, 6)], transition=transition))
    out = tmp_path / "out.mp4"

    render(project, out)

    step = 1.5 if transition == "crossfade" else 2  # 每段開始的時間間隔（交疊 0.5 秒）
    assert duration(out) == pytest.approx(step * 4 + 2, abs=0.15)
    for i in range(5):
        assert close(pixel(out, step * i + 1, W - 10, H - 10), COLORS[i]), i
    if transition == "crossfade":
        for i in range(1, 5):
            mixed = pixel(out, step * i + 0.25, W - 10, H - 10)
            assert close(mixed, tuple((a + b) // 2 for a, b in zip(COLORS[i - 1], COLORS[i])), 50), i
