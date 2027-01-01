# Whisper Transcriber

**Language / 語言：[繁體中文](README.md) | English**

A Windows desktop tool that transcribes local audio and video files. Transcription runs locally with OpenAI Whisper and exports UTF-8 `.txt` files.

> **Version status:** v1.0.1 is the local audio/video-only release with designated output safety fixes; URL mode is paused. Historical v1.0.0 remains available, and existing MIT rights are unchanged.
> If this tool helps you transcribe locally, please star the repository so others can discover it.

This local-only release removes the URL and download-folder fields; historical screenshots do not represent this release.

## Quick Start for Windows

1. Open the [v1.0.1 Release](https://github.com/dw5000tw-33/whisper-transcriber/releases/tag/v1.0.1) and download [Whisper-Transcriber-v1.0.1-Windows.zip](https://github.com/dw5000tw-33/whisper-transcriber/releases/download/v1.0.1/Whisper-Transcriber-v1.0.1-Windows.zip). Extract the downloaded ZIP completely.
2. Double-click `app.py`. On the first launch, it creates a local `.venv`, installs the Python packages, checks for FFmpeg, and opens the panel.
3. On later launches, double-click `app.py` again to open the panel directly.

**Requirement:** Python 3.10–3.14 must already be installed, and Windows must be configured to run `.py` files with Python. If Python is not installed, double-click `install_windows.cmd` first. The first setup needs an Internet connection and may take a while because some packages are large. Keep the setup window open while downloads are progressing. Later launches open the panel directly without reinstalling packages.

If FFmpeg is missing, the launcher tries to install it with WinGet. If WinGet is unavailable, install [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) and add its `bin` folder to PATH. URL downloading is disabled; Node.js and yt-dlp are not required. First-time package/model installation needs Internet access. Only transcribe media you are authorized to process.

## Usage

1. Select a local audio/video file.
2. Choose a new text output path; existing files and source files cannot be overwritten.
3. Choose a Whisper model and recognition language.
4. Click **開始轉錄 | Start Transcription**. The first use of each Whisper model downloads its model file.

The desktop interface includes Traditional Chinese and English labels.

## Troubleshooting

- **Double-clicking `app.py` does nothing:** confirm Python is installed and `.py` files are associated with Python. Otherwise, run `install_windows.cmd`.
- **Package installation fails:** check the Internet connection and retry `app.py`. Packages are installed into the project-local `.venv` using `--no-cache-dir`.
- **FFmpeg is not found:** install FFmpeg and add its `bin` directory to PATH, or use WinGet.
- **URL input:** URL mode is disabled in this release.

## Files

- `app.py`: one-click bootstrap launcher
- `whisper_gui.py`: bilingual Whisper desktop panel
- `assets/33works-logo.webp`: app and website logo
- `assets/whisper-transcriber-panel.webp`: historical desktop panel screenshot
- `requirements.txt`: Python dependencies
- `install_windows.cmd`: fallback setup for computers without Python
- `START_WHISPER.cmd`: command-line fallback launcher

See [README.md](./README.md) for Traditional Chinese instructions and licensing details.

Third-party dependencies and licensing observations: [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md).
