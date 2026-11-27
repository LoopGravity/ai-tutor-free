#!/usr/bin/env python3
"""v19: extract every external link from every Markdown file of Ramakm/agentic-ai-from-scratch (README, phase docs, interviews, skills), tag it with its file, and HTTP-check it.
Same method as v18 rev 3: http:// links are checked via their https:// upgrade (this box's proxy returns 500 for plain http), balanced parentheses in URLs, per-host serialisation with retries.
Writes docs/aafs_linkcheck.csv. Usage: aafs_links.py <repo root> <out csv>. Network step; run detached (nohup+timeout)."""
import re, sys, csv, subprocess, concurrent.futures, json, os
from pathlib import Path
root = Path(sys.argv[1]); out = Path(sys.argv[2]); rows = {}
for f in sorted(root.rglob("*.md")):
    if ".git" in f.parts: continue
    rel = str(f.relative_to(root)); sec = "root" if "/" not in rel else rel.split("/")[0] + ("/" + rel.split("/")[1] if rel.startswith("phases/") else "")
    for t, u in re.findall(r"\[([^\]]*)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", f.read_text(errors="ignore")):
        if "camo.githubusercontent" in u or u.startswith("https://github.com/Ramakm/agentic-ai-from-scratch") or "img.shields.io" in u or "github.com/Ramakm.png" in u: continue
        r = rows.setdefault(u, dict(url=u, title=t, section=sec, kind="doc", files=set())); r["files"].add(rel)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def curl(u, head):
    a = ["curl", "-sL", "--max-time", "25", "--connect-timeout", "10", "-A", UA, "-o", "/dev/null", "-w", "%{http_code}|%{url_effective}|%{num_redirects}"]
    if head: a.insert(1, "-I")
    try: return subprocess.check_output(a + [u], stderr=subprocess.DEVNULL, text=True).split("|")
    except Exception: return ["000", u, "0"]
import time, threading, collections
def chk_one(u):
    tu = "https://" + u[len("http://"):] if u.startswith("http://") else u
    best = None
    for attempt in range(3):
        c, f, n = curl(tu, True)
        if c[:1] not in "23": c, f, n = curl(tu, False)
        best = (c, f, n)
        if c[:1] in "23" or c in ("404", "410"): break
        time.sleep(2 + attempt * 3)
    return best
res = {}; byhost = collections.defaultdict(list)
for u in rows: byhost[re.sub(r"^https?://", "", u).split("/")[0].lower()].append(u)
def run_host(us):
    for u in us:
        res[u] = chk_one(u); time.sleep(0.7)
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex: list(ex.map(run_host, byhost.values()))
tmp = out.with_suffix(".tmp")
with open(tmp, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["url", "status", "final_url", "redirects", "kind", "section", "title", "scheme", "cross_host_redirect", "checked_url", "n_files", "first_file"]); w.writeheader()
    for u, r in sorted(rows.items(), key=lambda x: (x[1]["kind"], x[0])):
        c, f, n = res[u]; host = lambda s: re.sub(r"^www\.", "", re.sub(r"^https?://", "", s).split("/")[0].lower())
        w.writerow(dict(url=u, status=c, final_url=f, redirects=n, kind=r["kind"], section=r["section"], title=r["title"][:90], scheme=u.split(":")[0], cross_host_redirect=int(host(u) != host(f)), n_files=len(r["files"]), first_file=sorted(r["files"])[0], checked_url=("https://" + u[7:]) if u.startswith("http://") else u))
os.replace(tmp, out)
ok = sum(1 for c, _, _ in res.values() if c[:1] in "23"); print(f"links={len(rows)} ok23={ok} bad={len(rows)-ok}")
