# 🎙 Whisper 語音轉文字

**語言 / Language：繁體中文 | [English](README_EN.md)**

> **Windows 實測成功**：解壓縮後雙擊 `app.py`，首次執行會建立專案環境、安裝套件，完成後自動開啟面板；之後再雙擊即可啟動。執行 `.py` 仍需要電腦已安裝 Python；若沒有 Python，請先雙擊 ZIP 內的 `install_windows.cmd`。

使用 OpenAI Whisper 在自己的 Windows 電腦上將音訊轉成文字，支援本機音訊與影片檔，並可輸出 UTF-8 的 `.txt` 檔。

> **版本狀態：**v1.0.1 正式版只支援本機音訊／影片，含輸出安全修正；網址模式暫停。舊版 v1.0.0 仍保留於 Releases，既有 MIT 權利不變。
> 如果這個工具幫你把音訊轉成文字，歡迎按下 Star，讓其他需要本機轉錄的人更容易找到它。

> 轉錄在你的電腦上執行。第一次使用所選 Whisper 模型時，程式會下載模型檔，請保持網路連線；模型檔大小依模型而異。

## 功能

- 支援 mp3、mp4、wav、m4a、aac、flac、ogg、wma、webm 等音訊或影片檔
- 可選擇 tiny、base、small、medium、large 模型及辨識語言
- 即時顯示結果，並儲存或另存為文字檔

本版介面已移除網址及下載位置欄位；歷史展示素材不代表本版。

首次執行時會下載 Python 套件，速度依網路而異；請保持安裝視窗開啟。套件安裝完成後，後續啟動會直接開啟面板。

## Windows 快速開啟

### 下載與啟動

1. 前往 [v1.0.1 Release](https://github.com/dw5000tw-33/whisper-transcriber/releases/tag/v1.0.1)，下載 [Whisper-Transcriber-v1.0.1-Windows.zip](https://github.com/dw5000tw-33/whisper-transcriber/releases/download/v1.0.1/Whisper-Transcriber-v1.0.1-Windows.zip)，完整解壓縮。
2. 在資料夾中雙擊 `app.py`。首次開啟會自動建立 `.venv`、安裝 Python 套件，並檢查 FFmpeg；完成後自動開啟面板。
3. 之後再次雙擊 `app.py`，就會直接開啟面板，不必輸入 CMD 命令。

**必要條件：**Windows 需要先安裝 Python 3.10–3.14，且 `.py` 檔案已關聯到 Python。若電腦沒有 Python，請先雙擊 `install_windows.cmd`；安裝完成後即可改用 `app.py` 開啟。首次安裝套件需要網路；套件檔案較大時可能需要等待一段時間。安裝視窗有下載進度時請保持開啟。

若找不到 FFmpeg，`app.py` 會透過 WinGet 嘗試安裝。若電腦沒有 WinGet，請先安裝 [FFmpeg](https://www.gyan.dev/ffmpeg/builds/) 並將 `bin` 資料夾加入 PATH。

本版本不需要 Node.js 或 yt-dlp，沒有網址下載入口。請僅轉錄您有權處理的本機影音檔。首次安裝套件及模型仍需網路。

### 備用安裝方式

若雙擊 `app.py` 沒有啟動，或電腦尚未安裝 Python，請雙擊 `install_windows.cmd`。它會檢查並安裝 Python、FFmpeg 與套件，完成後開啟面板。也可用 CMD 手動操作：

```bat
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install --no-cache-dir -r requirements.txt
.venv\Scripts\python.exe whisper_gui.py
```

## 操作方式

1. 在「本機音訊 / 影片」選擇本機檔案。
2. 選擇新的文字檔輸出位置，不可與來源相同或覆寫既有檔案。
3. 選擇模型與語言。
4. 按「開始轉錄」並等待完成。

首次使用 Whisper 模型會下載模型資料；較大的模型需要更多下載時間、記憶體與處理時間。

## 常見問題

### 雙擊 app.py 沒有反應，或顯示 Python 未找到

執行 `.py` 檔需要先有 Python。請先雙擊 `install_windows.cmd` 安裝所需環境，或安裝 Python 3.10 至 3.14 並確認 `.py` 檔案關聯到 Python。

### 安裝套件失敗

確認網路正常、Python 版本是 3.10 至 3.14，再重新雙擊 `app.py`。套件會安裝在專案資料夾內的 `.venv`。

### 程式提示找不到 FFmpeg

在 CMD 執行 `ffmpeg -version`。若找不到，請安裝 FFmpeg 並把其 `bin` 資料夾加入 PATH，然後重新開啟程式。

### 網址轉錄

本版只支援本機影音；網址模式已停用。

### 第一次轉錄等待較久

程式正在下載所選的 Whisper 模型。保持網路連線並等待下載完成即可。

## 專案檔案

- `app.py`：一鍵啟動器，首次開啟時建立環境並啟動面板
- `whisper_gui.py`：Whisper 桌面操作面板（繁體中文／English）
- `assets/33works-logo.webp`：應用程式與網站 LOGO
- `assets/whisper-transcriber-panel.webp`：舊版歷史面板畫面
- `install_windows.cmd`：Windows 依賴安裝與捷徑建立
- `install_windows.ps1`：偵測與安裝 Python、FFmpeg，並完成環境設定
- `START_WHISPER.cmd`：命令列備用啟動方式
- `create_shortcut.ps1`：建立桌面與開始功能表捷徑
- `requirements.txt`：Python 套件清單

## 授權狀態與未來版本規劃

> **授權公告（2026-10-08）**：目前已公開的 Whisper Transcriber 原始碼採用本儲存庫既有的 [MIT License](./LICENSE)。依該授權合法取得的版本，仍可按 MIT 條款使用、修改、散布及商業使用；本公告**不追溯撤銷**既有 MIT 授權。
>
> 33 Works 規劃對**未來另行發布、且確認擁有完整授權權利的原創部分**，改採「個人非商業用途免費；商業用途、修改、再散布或販售須另行取得授權」的專有條款。**新條款尚未生效**；正式適用範圍、起始版本及生效日期，將於完成第三方程式碼與依賴授權盤點後另行公告。
>
> OpenAI Whisper、CustomTkinter、yt-dlp 等第三方元件仍適用各自的授權，33 Works 的未來條款不限制這些第三方作品原本授予的權利。詳細說明見 [授權變更紀錄](./LICENSE_CHANGELOG.md)。

第三方相依與授權查核：[THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)。

## 作者與支持

GitHub：[dw5000tw-33](https://github.com/dw5000tw-33)

如果這個工具對你有幫助，歡迎自由支持後續開發與維護。支持完全自願，不影響工具的免費使用。

[透過綠界支持 33 Works](https://p.ecpay.com.tw/304E8B5)
