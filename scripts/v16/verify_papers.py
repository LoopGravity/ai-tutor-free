#!/usr/bin/env python3
"""Re-verify the v16 research lessons against the papers themselves.

For every paper it checks (1) that the arXiv abstract page resolves, and that the title, every author name and the submission
date in common16.PAPERS match it, and (2) that every 'needle' attached to a lesson result (a figure, a quoted phrase) occurs in
the section of the paper's arXiv HTML that the lesson links to. Anything that does not match is printed as MISMATCH.

Usage:  python3 scripts/v16/verify_papers.py [--cache DIR] [--write]
  --cache DIR   read abs-<id>.html and h-<id>.html from DIR instead of fetching arxiv.org (what the v16 build session used)
  --write       write docs/research_verification.json with the per-claim results
Needs beautifulsoup4. Network access is only needed without --cache."""
import json, re, subprocess, sys
from pathlib import Path
from bs4 import BeautifulSoup
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "scripts/v16"))
import common16 as C
import rf16a, rf16b5, rf16b, rf16c
SUBJECTS = [s for m in (rf16a, rf16b5, rf16b, rf16c) for s in m.S]
cache = Path(sys.argv[sys.argv.index("--cache") + 1]) if "--cache" in sys.argv else None
norm = lambda t: re.sub(r"\s+", " ", t.replace("\u2212", "-").replace("\u2013", "-").replace("\u2011", "-")).strip()
def fetch(url, name):
    if cache and (cache / name).exists(): return (cache / name).read_text(encoding="utf8", errors="ignore")
    return subprocess.check_output(["curl", "-sL", "--max-time", "60", url], text=True)
def sec_text(soup, sec):
    s = soup.find(id=sec)
    if not s: return None
    s = BeautifulSoup(str(s), "html.parser")
    for m in s.select("math"): m.replace_with(" " + (m.get("alttext") or "") + " ")
    for t in s.select("table"):
        t.replace_with(" [TABLE] " + " ".join(" | ".join(re.sub(r"\s+", " ", c.get_text(" ")).strip() for c in tr.find_all(["th", "td"])) for tr in t.find_all("tr")) + " [/TABLE] ")
    return norm(s.get_text(" "))
report = {}; bad = 0
for s in SUBJECTS:
    L = s["lesson"]; pid = L["paper"]["id"]; meta = C.PAPERS[pid]
    abs_html = fetch(f"https://arxiv.org/abs/{pid}", f"abs-{pid}.html"); a = BeautifulSoup(abs_html, "html.parser")
    title = norm(a.find("h1", class_="title").get_text(" ").replace("Title:", ""))
    authors = [x.get_text(strip=True) for x in a.select("div.authors a")]
    hist = norm(a.select_one(".submission-history").get_text(" "))
    mon = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
    m = re.search(r"\[v1\] \w+, (\d+) (\w+) (\d{4})", hist); date = f"{m.group(3)}-{mon[m.group(2)]:02d}-{int(m.group(1)):02d}" if m else None
    rec = dict(id=pid, arxiv_title=title, title_match=title == meta["title"], title_note="" if title == meta["title"] else "differs (case or wording)",
               authors_arxiv=len(authors), submitted_arxiv=date, date_match=date == meta["submitted"],
               authors_match=all(n.strip() in authors for n in re.split(r",\s*", re.sub(r", and about.*", "", meta["authors"])) if n.strip()), claims=[])
    for k in ("title_match", "date_match", "authors_match"):
        if not rec[k]: print(f"MISMATCH {pid} {k}: site={meta['title']!r}/{meta['submitted']} arXiv={title!r}/{date}"); bad += 1
    soup = BeautifulSoup(fetch(f"https://arxiv.org/html/{pid}", f"h-{pid}.html"), "html.parser"); cache_sec = {}
    for r in L["results"]:
        txt = cache_sec.setdefault(r["sec"], sec_text(soup, r["sec"]))
        miss = [n for n in r["needles"] if txt is None or norm(n) not in txt]
        rec["claims"].append(dict(section=r["sec"], text=r["t"], needles=r["needles"], found=txt is not None and not miss, missing=miss))
        nums = sorted({n for n in re.findall(r"\d+\.\d+|\d+(?=\s?(?:%|percent))", r["t"]) if txt is not None and n not in txt})
        if nums: rec["claims"][-1]["numbers_not_in_section"] = nums; rec["claims"][-1]["found"] = False; print(f"NUMBER-CHECK {pid} {r['sec']}: {nums} not in section  <- {r['t'][:70]}"); bad += 1
        if miss or txt is None: print(f"MISMATCH {pid} {r['sec']}: {miss or 'section not found'}  <- {r['t'][:70]}"); bad += 1
    report[pid] = rec
    print(f"{pid} {'OK ' if all(c['found'] for c in rec['claims']) and rec['title_match'] and rec['date_match'] and rec['authors_match'] else 'CHECK'} claims={len(rec['claims'])} arXiv authors={len(authors)} title_match={rec['title_match']}")
if "--write" in sys.argv:
    (ROOT / "docs/research_verification.json").write_text(json.dumps(dict(checked_against="arXiv abstract page and arXiv HTML version of each paper", checked_on=C.VERIFIED_ON, papers=report), indent=1, ensure_ascii=False))
print("mismatches:", bad); sys.exit(1 if bad else 0)
