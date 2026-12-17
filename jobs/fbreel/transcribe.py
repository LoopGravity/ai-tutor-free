#!/usr/bin/env python3
import json, wave
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

audio_path = Path("/workspace/fbreel/audio.wav")
out_txt = Path("/workspace/fbreel/transcript.txt")
out_json = Path("/workspace/fbreel/transcript.json")

with wave.open(str(audio_path), "rb") as w:
    assert w.getnchannels() == 1
    sr = w.getframerate()
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
print(f"wav sr={sr} duration={len(audio)/sr:.3f}s", flush=True)

print("loading model small...", flush=True)
model = WhisperModel("small", device="cpu", compute_type="int8")
print("transcribing (no VAD)...", flush=True)
segments, info = model.transcribe(
    audio,
    language="en",
    beam_size=5,
    vad_filter=False,
    word_timestamps=True,
    condition_on_previous_text=True,
)
print(f"language={info.language} p={info.language_probability:.3f}", flush=True)

rows = []
lines = [
    "# Transcript of Facebook reel 1686410483095167",
    f"# language={info.language} probability={info.language_probability:.3f} duration={info.duration:.3f}s model=faster-whisper/small/int8-cpu vad_filter=False",
    "",
]
prev = 0.0
for seg in segments:
    text = seg.text.strip()
    ts = f"[{seg.start:06.2f} -> {seg.end:06.2f}] {text}"
    print(ts, flush=True)
    if seg.start - prev > 1.5:
        print(f"  # GAP {prev:.2f}-{seg.start:.2f}", flush=True)
    lines.append(ts)
    words = []
    if seg.words:
        for w in seg.words:
            words.append({"start": w.start, "end": w.end, "word": w.word, "prob": getattr(w, "probability", None)})
    rows.append({"start": seg.start, "end": seg.end, "text": text, "words": words})
    prev = seg.end

tmp = out_txt.with_suffix(".txt.tmp")
tmp.write_text("\n".join(lines) + "\n")
tmp.rename(out_txt)
tmpj = out_json.with_suffix(".json.tmp")
tmpj.write_text(json.dumps({
    "language": info.language,
    "language_probability": info.language_probability,
    "duration": info.duration,
    "model": "faster-whisper/small/int8-cpu",
    "vad_filter": False,
    "av_workaround": "numpy wav (PyAV 19 incompatible with faster-whisper 1.2.1 metadata_errors)",
    "segments": rows,
}, indent=2))
tmpj.rename(out_json)
print(f"wrote {out_txt} segments={len(rows)} last_end={prev:.2f}", flush=True)
