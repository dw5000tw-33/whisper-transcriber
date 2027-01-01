# Whisper Transcriber v1.0.1

### 繁體中文

- 本機音訊／影片轉錄，暫停 YouTube／網址下載；不需要 Node.js 或 yt-dlp。
- 安全輸出：來源與輸出不得相同，既有檔案不覆寫，請另選新檔；原子建立輸出檔。
- 首次安裝與首次取得 Whisper 模型須網路；模型下載完成後，本機轉錄可使用該模型。僅處理有權使用的影音。
- 既有 MIT 授權不變，保留舊版 v1.0.0。原始碼 ZIP 不包含依賴套件或模型；見 THIRD_PARTY_NOTICES.md。
- R7 已驗證 GUI 拒絕網址、同來源及既有輸出，合成 WAV 真實 Whisper tiny 轉錄成功。未聲稱全新 Windows 環境或所有模型均實測。

### English

- Local audio/video transcription only. YouTube/URL downloading is paused; Node.js and yt-dlp are not required.
- Create-only atomic transcript saving. Source files and existing destinations cannot be overwritten; choose a new output path.
- Internet access is required for initial dependency setup and Whisper model downloads. Only process media you have permission to use.
- The MIT license and previously granted rights are unchanged. v1.0.0 remains available. Source ZIP does not bundle third-party packages or models; see THIRD_PARTY_NOTICES.md.
- R7 tested URL rejection, source/output collision, existing destination refusal, and real Whisper tiny transcription from synthetic WAV. Clean Windows installations and all models have not been verified.
