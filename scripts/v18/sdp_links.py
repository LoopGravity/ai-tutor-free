#!/usr/bin/env python3
"""v18 (rev 3: balanced parentheses in URLs): this build box returns a proxy 500 for EVERY plain http:// request (example.com included), so http:// links are checked via their https:// upgrade and flagged insecure_scheme; requests are serialised per host with retries.
v18: extract every external link in the System Design Primer README, tag it with its section, and HTTP-check it.
Writes docs/sdp_linkcheck.csv. Usage: sdp_links.py <README path> <out csv>. Network step; run detached (nohup+timeout)."""
import re, sys, csv, subprocess, concurrent.futures, json, os
from pathlib import Path
readme = Path(sys.argv[1]).read_text(); out = Path(sys.argv[2])
sec = "top"; rows = {}; kind = lambda s: ("real-world" if s in ("Real world architectures", "Company architectures") else "eng-blogs" if s == "Company engineering blogs" else "topic-reading")
for line in readme.splitlines():
    m = re.match(r"^(#{1,4}) (.*)", line)
    if m: sec = m.group(2).strip(); continue
    for t, u in re.findall(r"\[([^\]]*)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)", line):
        if "camo.githubusercontent" in u or u.startswith("https://github.com/donnemartin/system-design-primer"): continue
        rows.setdefault(u, dict(url=u, title=t, section=sec, kind=kind(sec)))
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
    w = csv.DictWriter(fh, fieldnames=["url", "status", "final_url", "redirects", "kind", "section", "title", "scheme", "cross_host_redirect", "checked_url"]); w.writeheader()
    for u, r in sorted(rows.items(), key=lambda x: (x[1]["kind"], x[0])):
        c, f, n = res[u]; host = lambda s: re.sub(r"^www\.", "", re.sub(r"^https?://", "", s).split("/")[0].lower())
        w.writerow(dict(url=u, status=c, final_url=f, redirects=n, kind=r["kind"], section=r["section"], title=r["title"][:90], scheme=u.split(":")[0], cross_host_redirect=host(u) != host(f), checked_url=("https://" + u[7:]) if u.startswith("http://") else u))
os.replace(tmp, out)
ok = sum(1 for c, _, _ in res.values() if c[:1] in "23"); print(f"links={len(rows)} ok23={ok} bad={len(rows)-ok}")
