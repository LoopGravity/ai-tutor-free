# Files left out of this repository

Checked 16 Dec 2026 (America/Detroit). Everything else related to the AI Learning Atlas that was on the build machine was brought into this repository (see "What was swept in" below). The paths below stay on the build machine only.

## Excluded

| Path | Size | Reason |
|---|---|---|
| `/workspace/jobs/atlas-v21/maf-venv/` | 40 MB | Python virtual environment (agent-framework-core 1.28.0). Rebuild with `python3 -m venv maf-venv && maf-venv/bin/pip install agent-framework-core==1.28.0`. |
| `/workspace/jobs/atlas-v21/pai-venv/` | 62 MB | Python virtual environment (pydantic-ai-slim 2.82.0). Rebuild the same way with `pydantic-ai-slim==2.82.0`. |
| `/workspace/qa-venv/` | – | Virtual environment for the Playwright QA scripts. Rebuild with `pip install playwright numpy pyyaml && playwright install`. |
| `/workspace/atlas-ml-venv/` | – | Virtual environment with CPU torch 2.14.1, used to run the torch snippets. |
| `**/__pycache__/`, `*.pyc` | – | Python bytecode caches. |
| `/workspace/jobs/atlas-v21/vercel/` | 31 MB | Copy of the built site uploaded to Vercel; identical to `index.html`, `assets/`, `data/` and `docs/` in this repo. |
| `/workspace/jobs/atlas-v21/src/*.pdf` | about 55 MB | PDFs of third-party papers and books (Sutton and Barto, Lattimore and Szepesvári, PPO, GAE, Delta Lake and others), downloaded to verify facts. We do not redistribute them; `jobs/atlas-v21/sources/index.json` lists the source URL of each. |
| `/workspace/jobs/atlas-v21/src/*.txt` | about 8 MB | Text extracted from those third-party sources; same reason. |
| `/workspace/fbreel/reel.mp4`, `hd-raw.mp4`, `ytdlp.mp4` | – | The Facebook reel video, third-party media; we have no rights to republish it. |
| `/workspace/fbreel/frames/`, `preview_*.jpg`, `ocr-raw/`, `ytdlp.jpg` | about 17 MB | Frames and preview images taken from the reel; same reason. |
| `/workspace/fbreel/audio.wav` | – | Audio extracted from the reel; same reason. |
| `/workspace/fbreel/page.html`, `headers.txt`, `get-headers.txt`, `hd_url.txt`, `browser_native_hd_url.txt`, `browser_native_sd_url.txt` | – | Raw page capture and CDN URLs with expiring signatures from the download; no learning value, and the URLs are not stable. |
| `/workspace/aafs/agentic-ai-from-scratch/`, `/workspace/aafs/run/` | 11 MB each | Clone (and run copy) of the third-party repository `Ramakm/agentic-ai-from-scratch` reviewed in v19; not ours to republish. Our run outputs are in `docs/reviews/v19-aafs/outs/`. |
| `/workspace/sdp/system-design-primer/` | 24 MB | Clone of the third-party repository `donnemartin/system-design-primer` reviewed in v18; not ours to republish. |
| `/workspace/rlbook/rl-book-project/`, `/workspace/rlbook/run/` | 11 MB each | Clone (and run copy) of the third-party repository `dipeshgautam2012/rl-book-project` reviewed in v20; not ours to republish. Our listing outputs are in `docs/reviews/v20-rlbook/`. |
| `/workspace/rlbook/stub/` | 16 KB | A stub `matplotlib` module used to run listings without the dependency; generated helper. |
| `/workspace/rlbook/sb.pdf` | 0 bytes | Empty file from a failed download. |

## What was swept in

| From | To | Contents |
|---|---|---|
| `/workspace/jobs/atlas-v21/` | `jobs/atlas-v21/` | `status.json`, regression scripts and logs for v20 and v21, candidate link statuses, third-party snippet results, Vercel deploy log and deployed-site check script |
| `/workspace/jobs/atlas-v21/src/index.json`, `fetch.py` | `jobs/atlas-v21/sources/` | List of verified source URLs (md5-named files) and the fetch script |
| `/workspace/fbreel/` and `/workspace/jobs/fbreel/` | `jobs/fbreel/` | Reel resource extraction (AT-5): `resources.json`, `transcript.txt`/`.json`, `ocr.txt`/`.json`, caption OCR, scripts, `TOOLS_USED.md`, URL checks, video descriptions, job logs and status |
| `/workspace/ai-learning-app/` | `docs/archive/ai-learning-app-precursor/` | Earlier precursor build (build script, curriculum JSON, index.html, preview) |
| `/workspace/ai-learning-atlas.zip` | `docs/archive/` | Snapshot archive of the Atlas from 11 Oct 2026 |
| `/workspace/aafs/outs/`, `runmains.sh`, `spec/` | `docs/reviews/v19-aafs/` | v19 review: outputs of running the reviewed repo's lesson code, the runner script, saved MCP specification pages |
| `/workspace/rlbook/out_*.txt` | `docs/reviews/v20-rlbook/` | v20 review: outputs of running the RL book's listings |
| `/workspace/ai-learning-atlas/jobs/atlas-v18..v20/` | already in the repo | Earlier job records |
