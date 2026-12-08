"""One-click launcher for Whisper Transcriber.

Double-click this file after extracting the ZIP. Python is required to run a .py file.
The first launch creates a local virtual environment and installs project packages.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VENV_DIR = BASE_DIR / ".venv"
VENV_PYTHON = VENV_DIR / "Scripts" / "python.exe" if os.name == "nt" else VENV_DIR / "bin" / "python"
REQUIREMENTS = BASE_DIR / "requirements.txt"


def _run(command: list[str]) -> None:
    print("\n> " + subprocess.list2cmdline(command), flush=True)
    result = subprocess.run(command, cwd=BASE_DIR)
    if result.returncode:
        raise RuntimeError(f"Command failed with exit code {result.returncode}: {command[0]}")


def _python_version(executable: str) -> tuple[int, int] | None:
    try:
        result = subprocess.run(
            [executable, "-c", "import sys; print(f'{sys.version_info[0]}.{sys.version_info[1]}')"],
            capture_output=True, text=True, check=True, timeout=10,
        )
        major, minor = result.stdout.strip().split(".")[:2]
        version = (int(major), int(minor))
        return version if version[0] == 3 and 10 <= version[1] <= 14 else None
    except Exception:
        return None


def _find_supported_python() -> str:
    if _python_version(sys.executable):
        return sys.executable

    launcher = shutil.which("py.exe") or shutil.which("py")
    if launcher:
        for version in ("3.11", "3.12", "3.10", "3.13", "3.14"):
            try:
                result = subprocess.run(
                    [launcher, f"-{version}", "-c", "import sys; print(sys.executable)"],
                    capture_output=True, text=True, check=True, timeout=10,
                )
                candidate = result.stdout.strip().splitlines()[-1]
                if _python_version(candidate):
                    return candidate
            except Exception:
                continue

    if os.name == "nt":
        winget = shutil.which("winget.exe") or shutil.which("winget")
        if winget:
            print("Supported Python not found. Installing Python 3.11 with WinGet...", flush=True)
            _run([winget, "install", "--id", "Python.Python.3.11", "--exact", "--source", "winget", "--accept-source-agreements", "--accept-package-agreements"])
            launcher = launcher or shutil.which("py.exe") or shutil.which("py")
            if launcher:
                result = subprocess.run([launcher, "-3.11", "-c", "import sys; print(sys.executable)"], capture_output=True, text=True, check=True, timeout=20)
                candidate = result.stdout.strip().splitlines()[-1]
                if _python_version(candidate):
                    return candidate

    raise RuntimeError(
        "找不到可用的 Python 3.10–3.14。若這台電腦沒有 Python，請先執行 install_windows.cmd；若已安裝，請安裝 Python 3.10–3.14 後重新開啟。\n\n"
        "No supported Python 3.10–3.14 was found. If Python is not installed, run install_windows.cmd first."
    )


def _ensure_ffmpeg() -> None:
    if shutil.which("ffmpeg.exe") or shutil.which("ffmpeg"):
        return
    if os.name != "nt":
        raise RuntimeError("找不到 FFmpeg。請先安裝 FFmpeg。 | FFmpeg was not found. Please install it first.")
    winget = shutil.which("winget.exe") or shutil.which("winget")
    if not winget:
        raise RuntimeError("找不到 FFmpeg 或 WinGet。請先安裝 WinGet，或手動安裝 FFmpeg。\n\nFFmpeg and WinGet were not found. Install WinGet or install FFmpeg manually.")
    print("FFmpeg not found. Installing it with WinGet...", flush=True)
    _run([winget, "install", "--id", "Gyan.FFmpeg.Shared", "--exact", "--source", "winget", "--accept-source-agreements", "--accept-package-agreements"])
    links = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Links"
    if links.exists():
        os.environ["PATH"] = str(links) + os.pathsep + os.environ.get("PATH", "")
    if not (shutil.which("ffmpeg.exe") or shutil.which("ffmpeg")):
        raise RuntimeError("FFmpeg 已安裝，但目前視窗尚未偵測到它。請重新開啟 app.py；若仍失敗，請重新啟動 Windows。\n\nFFmpeg was installed but is not available in this session. Reopen app.py or restart Windows.")


def _dependencies_ready() -> bool:
    if not VENV_PYTHON.exists():
        return False
    result = subprocess.run([str(VENV_PYTHON), "-c", "import customtkinter, whisper, yt_dlp; from PIL import Image"], cwd=BASE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0


def _show_error(message: str) -> None:
    try:
        import tkinter as tk
        from tkinter import messagebox
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Whisper Transcriber | 安裝錯誤", message)
        root.destroy()
    except Exception:
        print(message, file=sys.stderr)


def _launch_gui() -> None:
    gui = BASE_DIR / "whisper_gui.py"
    if not gui.exists():
        raise RuntimeError("找不到 whisper_gui.py。請確認 ZIP 已完整解壓縮。 | whisper_gui.py is missing. Extract the full ZIP.")
    _ensure_ffmpeg()
    if not _dependencies_ready():
        python_exe = _find_supported_python()
        if not VENV_PYTHON.exists():
            print("Creating the local Python environment...", flush=True)
            _run([python_exe, "-m", "venv", str(VENV_DIR)])
        print("Installing required Python packages. This may take several minutes...", flush=True)
        _run([str(VENV_PYTHON), "-m", "pip", "install", "--no-cache-dir", "--upgrade", "pip"])
        _run([str(VENV_PYTHON), "-m", "pip", "install", "--no-cache-dir", "-r", str(REQUIREMENTS)])
        if not _dependencies_ready():
            raise RuntimeError("套件安裝後仍無法載入。請查看上方錯誤訊息。 | Packages could not be loaded after installation. See the error above.")

    startup_log = BASE_DIR / "whisper_gui_startup.log"
    try:
        startup_log.unlink()
    except FileNotFoundError:
        pass

    # Use python.exe without a visible console so early GUI startup errors can be logged.
    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) if os.name == "nt" else 0
    print("Setup complete. Opening the Whisper panel...", flush=True)
    with startup_log.open("w", encoding="utf-8", errors="replace") as log_file:
        process = subprocess.Popen(
            [str(VENV_PYTHON), str(gui)],
            cwd=BASE_DIR,
            stdout=log_file,
            stderr=subprocess.STDOUT,
            creationflags=creationflags,
        )

        deadline = time.monotonic() + 20
        while time.monotonic() < deadline:
            exit_code = process.poll()
            if exit_code is not None:
                log_file.flush()
                details = startup_log.read_text(encoding="utf-8", errors="replace").strip()
                details = details[-5000:] if details else "(The panel closed without writing an error.)"
                raise RuntimeError(
                    f"面板啟動後立即關閉（退出碼 {exit_code}）。啟動記錄：{startup_log}\n\n{details}"
                    f"\n\nThe panel closed during startup. See the startup log: {startup_log}"
                )
            time.sleep(0.25)


if __name__ == "__main__":
    try:
        _launch_gui()
    except Exception as exc:
        _show_error(str(exc))
        raise SystemExit(1)
