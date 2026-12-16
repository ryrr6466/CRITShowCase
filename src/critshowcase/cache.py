"""片段快取：依（影片 ID、開始秒數、長度）存下載過的片段，重跑時不再下載。

改一段評論就要重新匯出、重新出片（ADR 0001 的後果），沒有快取的話每次都要重抓全部片段。
三者相同才直接用；不同的話，同一支影片有較長的舊片段包含這次要的範圍，就從那個檔案的中間開始用。
"""
from __future__ import annotations

import os
import shutil
import sys
import tempfile
from pathlib import Path

from critshowcase import ffmpeg
from critshowcase.download import ClipFile, Downloader
from critshowcase.project import Clip

# 比較秒數時容許的浮點誤差
EPSILON = 1e-6
# 檔案可以比檔名寫的短多少還算完整（容器記的長度會差幾毫秒）
DURATION_TOLERANCE = 0.05


def default_cache_dir() -> Path:
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Caches"
    else:
        base = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache")
    return base / "critshowcase" / "clips"


class CachedDownloader:
    def __init__(self, inner: Downloader, cache_dir: Path, refresh: bool = False) -> None:
        """refresh=True 時一律重新下載，並換掉快取裡的舊檔。"""
        self.inner = inner
        self.cache_dir = Path(cache_dir)
        self.refresh = refresh

    def fetch(self, clip: Clip, seconds: float, dest: Path) -> ClipFile:
        # 用浮點數的完整表示，差 1 毫秒也是不同的片段
        key = f"{clip.youtube_id}_{float(clip.start)!r}_{float(seconds)!r}"
        if not self.refresh:
            hit = self._find(key)
            if hit:
                return ClipFile(hit)
            containing = self._find_containing(clip, seconds)
            if containing:
                return containing
        try:
            self.cache_dir.mkdir(parents=True, exist_ok=True)
            staging = Path(tempfile.mkdtemp(prefix=".partial-", dir=self.cache_dir))
        except OSError:
            # 快取資料夾不能用（例如是系統管理員身分建立的）：這次不存快取，照樣下載
            return self.inner.fetch(clip, seconds, dest)
        # 先下載到快取裡的暫存資料夾，完整下載完才改名成正式檔名；中斷的下載不會被當成快取
        try:
            downloaded = self.inner.fetch(clip, seconds, staging).path
            try:
                for old in self._matches(key):
                    old.unlink()
                final = self.cache_dir / f"{key}{downloaded.suffix}"
                os.replace(downloaded, final)
                return ClipFile(final)
            except OSError:
                # 舊的快取檔刪不掉或蓋不過：片段改放到這次執行的資料夾
                return ClipFile(Path(shutil.move(downloaded, Path(dest) / downloaded.name)))
        finally:
            shutil.rmtree(staging, ignore_errors=True)

    def _find(self, key: str) -> Path | None:
        """讀得到的快取檔才算命中：別的使用者或系統管理員身分留下的檔案可能讀不了。"""
        for path in self._matches(key):
            try:
                with path.open("rb") as file:
                    file.read(1)
            except OSError:
                continue
            return path
        return None

    def _find_containing(self, clip: Clip, seconds: float) -> ClipFile | None:
        """同一支影片裡，範圍包含 [start, start + seconds] 的舊片段；有好幾個時用最短的。"""
        prefix = f"{clip.youtube_id}_"
        found: list[tuple[float, float, Path]] = []
        if not self.cache_dir.is_dir():
            return None
        for path in self.cache_dir.glob(f"{prefix}*"):
            # Windows 的 glob 不分大小寫，影片 ID 分
            if not path.name.startswith(prefix) or not path.is_file():
                continue
            try:
                start, length = map(float, path.stem[len(prefix):].split("_"))
            except ValueError:
                continue
            if start <= clip.start + EPSILON and clip.start + seconds <= start + length + EPSILON:
                found.append((length, max(0.0, clip.start - start), path))
        for _, offset, path in sorted(found):
            # 檔名是要求的長度；影片提早結束的話檔案比較短，切下去會缺尾。讀不了的檔案也會在這裡跳過
            actual = ffmpeg.duration(path)
            if actual is not None and actual >= offset + seconds - DURATION_TOLERANCE:
                return ClipFile(path, offset)
        return None

    def _matches(self, key: str) -> list[Path]:
        if not self.cache_dir.is_dir():
            return []
        # 比對完整的主檔名：10 秒的 key 不能誤中 10.5 秒的檔案
        return [path for path in self.cache_dir.glob(f"{key}.*") if path.is_file() and path.stem == key]
