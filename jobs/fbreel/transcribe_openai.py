#!/usr/bin/env python3
import json, warnings
from pathlib import Path
import whisper

warnings.filterwarnings("ignore")
audio = "/workspace/fbreel/audio.wav"
print("loading whisper small...", flush=True)
model = whisper.load_model("small")
print("transcribing...", flush=True)
result = model.transcribe(
    audio,
    language="en",
    word_timestamps=True,
    verbose=True,
    fp16=False,
)
out_txt = Path("/workspace/fbreel/transcript.txt")
out_json = Path("/workspace/fbreel/transcript.json")
lines = [
    "# Transcript of Facebook reel 1686410483095167",
    f"# language={result.get('language')} duration_model=openai-whisper/small/fp32-cpu vad_filter=n/a",
    "",
]
segs = []
for s in result["segments"]:
    text = s["text"].strip()
    ts = f"[{s['start']:06.2f} -> {s['end']:06.2f}] {text}"
    print(ts, flush=True)
    lines.append(ts)
    words = []
    for w in s.get("words") or []:
        words.append({"start": w.get("start"), "end": w.get("end"), "word": w.get("word"), "prob": w.get("probability")})
    segs.append({"start": s["start"], "end": s["end"], "text": text, "words": words})

tmp = out_txt.with_suffix(".txt.tmp")
tmp.write_text("\n".join(lines) + "\n")
tmp.rename(out_txt)
# keep previous faster-whisper attempt as backup already overwritten - ok
tmpj = out_json.with_suffix(".json.tmp")
tmpj.write_text(json.dumps({
    "language": result.get("language"),
    "model": "openai-whisper/small/fp32-cpu",
    "full_text": result.get("text"),
    "segments": segs,
}, indent=2))
tmpj.rename(out_json)
print(f"wrote {out_txt} segments={len(segs)}", flush=True)
