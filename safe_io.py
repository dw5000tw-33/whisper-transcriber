"""Fail-closed isolated downloads and atomic create-only transcript writes."""
import os
import stat
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from uuid import uuid4


def is_url(value):
    try:
        parsed = urlsplit(str(value))
        return parsed.scheme.lower() in ("http", "https") and bool(parsed.netloc)
    except ValueError:
        return False


def validate_new_output(output, sources=()):
    target = Path(output).expanduser().absolute()
    for source in sources:
        if not source or is_url(source):
            continue
        source = Path(source).expanduser().absolute()
        # resolve() catches spelling/case/symlink aliases; samefile catches hardlinks.
        if os.path.normcase(str(target.resolve())) == os.path.normcase(str(source.resolve())):
            raise ValueError("輸出不可與來源相同，請另選新檔。 | Output cannot equal the source; choose a new path.")
        try:
            if target.samefile(source):
                raise ValueError("輸出與來源指向同一檔案。 | Output and source refer to the same file.")
        except FileNotFoundError:
            pass
    if os.path.lexists(target):
        raise FileExistsError(f"目標已存在，原檔保留，請另選新檔。 | Target exists; choose a new path: {target}")
    if not target.parent.is_dir():
        raise ValueError("輸出資料夾不存在。 | Output folder does not exist.")
    # Resolve the parent once; no overwrite of a destination is ever permitted.
    return target.parent.resolve(strict=True) / target.name


def atomic_save_text(output, text, sources=()):
    target = validate_new_output(output, sources)
    # A fully flushed same-directory tempfile is published in one create-only
    # operation. link() never replaces an existing destination, including races.
    # Unsupported filesystems fail closed; no fallback to truncate/open-write.
    fd, tmp = tempfile.mkstemp(prefix=".whisper-", suffix=".tmp", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        validate_new_output(target, sources)
        try:
            os.link(tmp, target)
        except FileExistsError as exc:
            raise FileExistsError(f"目標已存在，原檔保留，請另選新檔。 | Target exists; choose a new path: {target}") from exc
    finally:
        # Only the temp asset this function exclusively created is removed.
        os.unlink(tmp)
    return target


def download_audio(url, parent, ffmpeg_path, node_path, downloader_factory=None):
    if not is_url(url):
        raise ValueError("無效網址。 | Invalid URL.")
    parent = Path(parent).expanduser().resolve(strict=True)
    if not parent.is_dir():
        raise ValueError("下載資料夾不存在。 | Download folder does not exist.")
    job = Path(tempfile.mkdtemp(prefix="whisper-download-", dir=parent))
    stem = f"audio-{uuid4().hex}"
    # Escape percent characters in the directory for yt-dlp's template parser.
    template = str(job / stem).replace("%", "%%") + ".%(ext)s"
    expected = job / (stem + ".m4a")
    if downloader_factory is None:
        import yt_dlp
        downloader_factory = yt_dlp.YoutubeDL
    opts = {
        "format": "bestaudio/best",
        "outtmpl": template,
        "noplaylist": True,
        "continuedl": False,
        "overwrites": False,
        "ignoreerrors": False,
        "quiet": False,
        "ffmpeg_location": ffmpeg_path,
        "js_runtimes": {"node": {"path": node_path}},
        "postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": "m4a", "preferredquality": "192"}],
    }
    try:
        with downloader_factory(opts) as downloader:
            retcode = downloader.download([url])
        if type(retcode) is not int or retcode != 0:
            raise RuntimeError(f"下載回傳錯誤。 | Downloader returned failure: {retcode!r}")
        # Check only the assigned fresh job directory; never select a fallback.
        # Any leftover/partial artifacts mean completion cannot be established.
        if set(job.iterdir()) != {expected}:
            raise RuntimeError("下載未產生唯一完整音檔。 | Download lacks a single complete output.")
        info = expected.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size <= 0 or getattr(info, "st_file_attributes", 0) & 0x400:
            raise RuntimeError("下載音檔無效或是連結。 | Invalid or linked download output.")
        # Complete audio decode rejects malformed or truncated final artifacts
        # even if the downloader returned 0. No network protocol input allowed.
        check = subprocess.run(
            [ffmpeg_path, "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file,pipe",
             "-i", str(expected), "-map", "0:a:0", "-f", "null", "-"],
            capture_output=True, text=True, errors="replace", check=False,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        if check.returncode != 0:
            raise RuntimeError("下載音檔無法完整解碼。 | Download failed complete audio decode.")
        return expected
    except Exception as exc:
        # Retain partial job outputs for inspection, but never transcribe them.
        raise RuntimeError(f"下載失敗，停止轉錄。 | Download failed; transcription stopped.\n{exc}") from exc

