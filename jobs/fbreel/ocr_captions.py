#!/usr/bin/env python3
import json, re
from pathlib import Path
import pytesseract
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

frames = sorted(Path("/workspace/fbreel/frames").glob("frame_*.jpg"))
out = Path("/workspace/fbreel/ocr-captions.txt")
outj = Path("/workspace/fbreel/ocr-captions.json")
rows = []
lines = ["# Burned-in bottom captions OCR (crop of lower 18% of each 1fps frame)", ""]
prev_norm = ""
for i, fp in enumerate(frames, start=1):
    t = i - 1
    im = Image.open(fp).convert("RGB")
    w, h = im.size
    # caption sits near the bottom over a dark gradient
    crop = im.crop((int(w*0.05), int(h*0.82), int(w*0.95), int(h*0.97)))
    # upscale
    crop = crop.resize((crop.size[0]*3, crop.size[1]*3), Image.Resampling.LANCZOS)
    g = ImageOps.grayscale(crop)
    g = ImageOps.autocontrast(g)
    # captions are white text; invert sometimes helps if dark bg
    # try normal first
    text = pytesseract.image_to_string(g, lang="eng", config="--psm 7").strip()
    if len(text) < 3:
        text = pytesseract.image_to_string(ImageOps.invert(g), lang="eng", config="--psm 7").strip()
    text = re.sub(r"\s+", " ", text)
    norm = re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()
    is_dup = bool(norm and norm == prev_norm)
    rows.append({"t_sec": t, "frame": fp.name, "text": text, "is_dup": is_dup})
    if text and not is_dup:
        lines.append(f"[{t:02d}s] {text}")
        prev_norm = norm
        print(f"{t:02d}s {text}", flush=True)
    else:
        print(f"{t:02d}s (dup or empty) {text!r}", flush=True)

tmp = out.with_suffix(".txt.tmp")
tmp.write_text("\n".join(lines) + "\n")
tmp.rename(out)
tmpj = outj.with_suffix(".json.tmp")
tmpj.write_text(json.dumps(rows, indent=2))
tmpj.rename(outj)
print(f"wrote {out}", flush=True)
