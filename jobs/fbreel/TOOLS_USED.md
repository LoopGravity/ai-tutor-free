# TOOLS_USED / EVIDENCE — AT-5 Facebook reel resource extraction

STATUS: done
UP-FRONT CAVEATS / FAILURES:
- faster-whisper/small with VAD dropped ~28s of speech (30–58s). A no-VAD faster-whisper run returned 0 segments. First faster-whisper attempt also hit a PyAV 19.0.2 incompatibility (`metadata_errors`). Final transcript is openai-whisper/small (fp32 CPU), 22 segments covering 0.00–89.44s. Path: `/workspace/fbreel/transcript.txt`.
- YouTube auto-captions for the two caption-linked videos (ZSOecQCdea4, 6RADVVSDZK8) failed with HTTP 429. Their descriptions were saved. Those longer videos were not fully transcribed; the Facebook reel itself already shows the courses.
- `baswe.ai` / `www.baswe.ai` redirected to `http://www.skool.com/baswe-ai` and returned HTTP 500. Working URL: `https://www.skool.com/baswe-ai`.
- The Blog Platform tutorial printed on screen (`https://youtu.be/1NrHkjIWVhM`) is unavailable (yt-dlp error + YouTube oembed HTTP 404). No replacement URL was invented.
- Full-frame Tesseract OCR is noisy on whiteboard handwriting. Course names and URLs were confirmed by visually reading the list/URL frames and by targeted OCR of those overlays. Raw OCR remains in `/workspace/fbreel/ocr.txt` and `/workspace/fbreel/ocr-raw/`.
- Instagram profile curl hit a login redirect. TikTok, X, LinkedIn, and Facebook page URLs returned HTTP 200.
- yt-dlp view count was 52,345; Facebook og:title at fetch time said “177K views · 1.3K reactions”. Both are reported.
- No new Atlas version was built, per the brief.
- The user's computer was offline; fetches used this box's network, not the user's computer.

### TOOLS_USED / EVIDENCE
| Planned Step / Tool | Status | Evidence |
|---|---|---|
| Resolve share link with curl -L | USED | Final URL `https://www.facebook.com/reel/1686410483095167/…` (HTTP 302 then 200). Headers: `/workspace/fbreel/get-headers.txt`. Page HTML: `/workspace/fbreel/page.html` (1,756,438 bytes). Meta: `/workspace/fbreel/page_meta.json`. Publish time 1793809221 = 2026-11-04T11:20:21-05:00 America/Detroit. |
| yt-dlp --write-info-json --write-description | USED | yt-dlp 2026.12.06, no login, exit 0. Log: `/workspace/jobs/fbreel/ytdlp.log`. Outputs: `/workspace/fbreel/ytdlp.mp4` (VP9 1080x1920+AAC, sha256 `95ee0afbde33e4bf57a2c020fe18c08fbfc96b5050abfcbe19db5311fe8c3873`), `/workspace/fbreel/ytdlp.info.json`, `/workspace/fbreel/ytdlp.description`. |
| Copy/re-encode to reel.mp4 H.264 | USED | ffmpeg libx264 crf 18 + AAC from ytdlp.mp4. `/workspace/fbreel/reel.mp4`: H.264 1080x1920 30fps + AAC, 89.47s, 44,702,055 bytes, sha256 `c43e86a52c56084cb9704d1d7705e0477c3dc72e033038cb036be5ffe6f3df9d`. ffprobe confirms h264+aac. Log: `/workspace/jobs/fbreel/ffmpeg-encode.log`. |
| Transcribe with faster-whisper or openai-whisper | USED (openai-whisper after faster-whisper failures, both attempted) | Final: openai-whisper 20250625 model `small`, `/workspace/fbreel/transcript.txt` (sha256 below), `/workspace/fbreel/transcript.json`. Logs: `/workspace/jobs/fbreel/whisper.log`, `/workspace/jobs/fbreel/whisper-openai.log`. |
| ffmpeg frames every ~1s + tesseract OCR deduped | USED | 89 frames in `/workspace/fbreel/frames/` (frame_0001 = t=0s). tesseract 5.5.0. `/workspace/fbreel/ocr.txt` (unique blocks + list/URL frame index), `/workspace/fbreel/ocr.json`, `/workspace/fbreel/ocr-raw/`, caption-bar OCR `/workspace/fbreel/ocr-captions.txt`. |
| resources.json with verified official URLs | USED | `/workspace/fbreel/resources.json`. curl -L results: `/workspace/fbreel/urlcheck/curl-results.tsv`, `/workspace/fbreel/urlcheck/curl-extra.tsv`. YouTube titles/durations via yt-dlp. DL.ai pages saved under `/workspace/fbreel/urlcheck/*.html`. |
| Compare to AI Learning Atlas; do not build a new version | USED | Grep/parse of `/workspace/ai-learning-atlas/data/curriculum.json` (freeCourses, library, tracks). No Atlas build scripts were run. |
| resilient-jobs status.json | USED | `/workspace/jobs/fbreel/status.json` and logs under `/workspace/jobs/fbreel/`. |
| No login-wall bypass | USED | Facebook reel was public. No cookies. YouTube subs 429 was not worked around with a login. |

### BRIEF SELF-CHECK
- [PASS] Resolve share link — final reel URL and publish date recorded.
- [PASS] Download with yt-dlp including info JSON and description — files on disk, exit 0.
- [PASS] reel.mp4 is H.264 mp4 at `/workspace/fbreel/reel.mp4` — ffprobe + sha256.
- [PASS] Transcript with timestamps — `/workspace/fbreel/transcript.txt` (openai-whisper/small after documented faster-whisper failures).
- [PASS] 1 fps frames + tesseract OCR deduped, list/URL frames noted — `/workspace/fbreel/ocr.txt`.
- [PASS] resources.json: name, official URL or explicit “not found”, source in reel, free/paid, flags, in-Atlas yes/no. No invented URLs.
- [PASS] Atlas comparison only; no new Atlas version.
- [PASS] Failures listed first.

### DEVIATIONS FROM BRIEF
- Transcript engine: brief allowed faster-whisper or openai-whisper. Both were tried; openai-whisper is the successful one.
- Also fetched descriptions (not full transcripts) of the two YouTube videos named in the Facebook caption, because the caption calls one of them the “full list of exact learning resources”. Extra links found only in those descriptions are labeled as such in resources.json.
- Did not build a new Atlas version (explicitly out of scope).

