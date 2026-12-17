#!/usr/bin/env python3
"""OCR all 1fps frames, write ocr.txt (deduped) and ocr.json."""
import json, hashlib, re
from pathlib import Path
from collections import OrderedDict
import pytesseract
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

frames_dir = Path("/workspace/fbreel/frames")
out_txt = Path("/workspace/fbreel/ocr.txt")
out_json = Path("/workspace/fbreel/ocr.json")
raw_dir = Path("/workspace/fbreel/ocr-raw")
raw_dir.mkdir(exist_ok=True)

def preprocess(im: Image.Image) -> Image.Image:
    # work on a slightly sharpened, high-contrast grayscale upscale
    im = im.convert("RGB")
    # upscale 1.5x for small text
    w, h = im.size
    im = im.resize((int(w * 1.5), int(h * 1.5)), Image.Resampling.LANCZOS)
    g = ImageOps.grayscale(im)
    g = ImageOps.autocontrast(g)
    g = g.filter(ImageFilter.SHARPEN)
    # bump contrast
    g = ImageEnhance.Contrast(g).enhance(1.4)
    return g

def normalize(text: str) -> str:
    t = text.strip()
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t

def fingerprint(text: str) -> str:
    # collapse whitespace and lowercase for near-dup detection
    t = re.sub(r"\s+", " ", text).strip().lower()
    t = re.sub(r"[^a-z0-9./:\- ]+", "", t)
    return t

frames = sorted(frames_dir.glob("frame_*.jpg"))
print(f"frames={len(frames)}", flush=True)

records = []
# keep first occurrence of each fingerprint; also keep if substantially new lines
seen_fp = OrderedDict()
unique_blocks = []
list_or_url_frames = []

for i, fp in enumerate(frames, start=1):
    # frame_0001.jpg is t=1s with fps=1 (ffmpeg fps=1 first frame is at t=1.0 typically? 
    # Actually ffmpeg fps=1 starts at 0? Documentation: fps filter outputs at 1,2,3... or 0?
    # Default fps starts from frame at t=0. So frame_0001 is ~0s, frame_0002 is ~1s, ...
    # We'll record both index and approx timestamp: (i-1) seconds.
    t = i - 1
    im = Image.open(fp)
    pre = preprocess(im)
    # psm 6 = assume a uniform block of text; also try 4 (single column)
    text6 = pytesseract.image_to_string(pre, lang="eng", config="--psm 6")
    text = normalize(text6)
    raw_path = raw_dir / f"{fp.stem}.txt"
    raw_path.write_text(text + "\n")
    fpprint = fingerprint(text)
    is_dup = fpprint in seen_fp or (fpprint and any(
        # consider dup if one contains the other and length close
        fpprint == prev or (len(fpprint) > 40 and (fpprint in prev or prev in fpprint) and abs(len(fpprint)-len(prev)) < 30)
        for prev in seen_fp
    ))
    has_url = bool(re.search(r"(https?://|www\.|\.ai\b|\.com\b|\.org\b|\.io\b|youtu\.be)", text, re.I))
    has_list = bool(re.search(r"(^\s*(?:[\-\*•●▪▶►]|\d+[\).:]|[1️⃣-🔟])|\bSTEP\b|\bCourse\b|\bhttp)", text, re.I|re.M))
    rec = {
        "frame": fp.name,
        "t_sec": t,
        "text": text,
        "is_dup": bool(is_dup),
        "has_url": has_url,
        "has_list": has_list,
        "nchars": len(text),
    }
    records.append(rec)
    flag = ""
    if has_url or has_list:
        list_or_url_frames.append(rec)
        flag = " [LIST/URL]"
    if text and not is_dup:
        seen_fp[fpprint] = t
        unique_blocks.append((t, fp.name, text, has_url or has_list))
    print(f"{fp.name} t={t}s chars={len(text)} dup={is_dup}{flag}", flush=True)

lines = [
    "# OCR of Facebook reel 1686410483095167",
    f"# tesseract 5.5.0, psm 6, 1 fps, {len(frames)} frames, deduped unique text blocks below",
    "# Frames that look like lists or contain URLs are flagged.",
    "",
    "## UNIQUE TEXT BLOCKS (first occurrence)",
    "",
]
for t, name, text, flagged in unique_blocks:
    flag = " [LIST/URL]" if flagged else ""
    lines.append(f"--- t={t:02d}s {name}{flag} ---")
    lines.append(text)
    lines.append("")

lines.append("## FRAMES WITH LISTS OR URLS")
lines.append("")
for rec in list_or_url_frames:
    lines.append(f"- {rec['frame']} t={rec['t_sec']}s dup={rec['is_dup']} url={rec['has_url']} list={rec['has_list']} chars={rec['nchars']}")

tmp = out_txt.with_suffix(".txt.tmp")
tmp.write_text("\n".join(lines) + "\n")
tmp.rename(out_txt)
tmpj = out_json.with_suffix(".json.tmp")
tmpj.write_text(json.dumps({"n_frames": len(frames), "n_unique": len(unique_blocks), "n_list_or_url": len(list_or_url_frames), "records": records}, indent=2))
tmpj.rename(out_json)
print(f"wrote {out_txt} unique={len(unique_blocks)} list_or_url={len(list_or_url_frames)}", flush=True)
