# 第三方相依與授權 / Third-party dependencies

本候選 ZIP 為原始碼包，不內附 Python 套件、模型、FFmpeg、Node.js、yt-dlp 或其他第三方執行檔。既有 MIT LICENSE 與 LICENSE_CHANGELOG.md 不變。安裝套件與首次下載模型需要網路。本機影音轉錄無網址下載入口；僅處理有權使用的內容。

* OpenAI Whisper — upstream MIT license, [repository](https://github.com/openai/whisper).
* Pillow — upstream HPND license, [repository](https://github.com/python-pillow/Pillow).
* CustomTkinter — [upstream](https://github.com/TomSchimansky/CustomTkinter); R7 installed 6.0.0 dist-info METADATA reports CC0, MIT classifier, licenses/LICENSE contains MIT. Original wheel was not located; upstream wheel consistency is unresolved; no re-licensing determination made. METADATA SHA-256 03d241f1f45f5dbb0bea80ccb2975bf9224c7a80346a359a71ba342075bfc6c4; LICENSE SHA-256 c973b8600e620159cb0473eb9b08783143e0d9ed5333f350fc933368d94d9e0d.
* FFmpeg — separately installed, applicable build-specific licenses (LGPL/GPL as configured), [licensing](https://ffmpeg.org/legal.html).
* yt-dlp — no longer an installed dependency or reachable from application UI; historical helper retained from approved safety source but unused.
* Transitive packages and model weights have separate licenses. The actual versions/terms depend on installation; no blanket commercial rights are asserted.

No third-party wheel or model is redistributed in this source candidate.
