#!/usr/bin/env python3
"""v20: HTTP-check (a) every external URL found in the rl-book-project clone and (b) every URL the v20 lessons, attachments and library item cite.
Same method as v18 rev 3 / v19: http:// links are checked through their https:// upgrade (the box proxy returns 500 for plain http); per-host serialisation with retries.
Writes docs/rlbook_linkcheck.csv. Usage: rlbook_links.py <clone> <out csv>. Network step; run detached (nohup+timeout)."""
import re, sys, csv, subprocess, concurrent.futures, os, time, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parent.parent / "v10"))
import extras20 as X, g20a, g20b, g20c, mcpfix20
root = Path(sys.argv[1]); out = Path(sys.argv[2]); rows = {}
def add(u, kind, where, title=""):
    u = u.rstrip(".,;")
    r = rows.setdefault(u, dict(url=u, kind=kind, title=title, files=set())); r["files"].add(where)
SKIP = ("www.w3.org/2000/svg", "<user", "{host", "camo.githubusercontent")
for f in sorted(root.rglob("*")):
    if ".git" in f.parts or not f.is_file() or f.suffix not in (".md", ".tex", ".py", ".html"): continue
    for u in re.findall(r"https?://[^\s)>\"'}\]\\]+", f.read_text(errors="ignore")):
        if any(s in u for s in SKIP): continue
        add(u, "repo-outbound", str(f.relative_to(root)))
for m in (g20a, g20b, g20c):
    for s in m.S:
        for r in s["resources"]: add(r["url"], "atlas-v20", s["id"], r["title"])
for sid, r in X.RLB_ATTACH.items(): add(r["url"], "atlas-v20", sid, r["title"])
for sid, rs in X.SRC_ATTACH.items():
    for r in rs: add(r["url"], "atlas-v20", sid, r["title"])
add(X.LIB["url"], "atlas-v20", "library", X.LIB["title"]); add(mcpfix20.NEW_RES["url"], "atlas-v20", "g-mcp", mcpfix20.NEW_RES["title"])
add("https://github.com/dipeshgautam2012/rl-book-project/issues/2", "atlas-v20", "m-rltd", "issue 2")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def curl(u, head):
    a = ["curl", "-sL", "--max-time", "25", "--connect-timeout", "10", "-A", UA, "-o", "/dev/null", "-w", "%{http_code}|%{url_effective}|%{num_redirects}"]
    if head: a.insert(1, "-I")
    try: return subprocess.check_output(a + [u], stderr=subprocess.DEVNULL, text=True).split("|")
    except Exception: return ["000", u, "0"]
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
    for u in us: res[u] = chk_one(u); time.sleep(0.7)
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex: list(ex.map(run_host, byhost.values()))
host = lambda s: re.sub(r"^www\.", "", re.sub(r"^https?://", "", s).split("/")[0].lower())
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["url", "status", "final_url", "redirects", "kind", "title", "scheme", "cross_host_redirect", "n_files", "first_file", "checked_url"]); w.writeheader()
    for u, r in sorted(rows.items(), key=lambda x: (x[1]["kind"], x[0])):
        c, f, n = res[u]
        w.writerow(dict(url=u, status=c, final_url=f, redirects=n, kind=r["kind"], title=r["title"][:90], scheme=u.split(":")[0], cross_host_redirect=int(host(u) != host(f)),
                        n_files=len(r["files"]), first_file=sorted(r["files"])[0], checked_url=("https://" + u[7:]) if u.startswith("http://") else u))
ok = sum(1 for c, _, _ in res.values() if c[:1] in "23"); print(f"links={len(rows)} ok23={ok} bad={len(rows)-ok}")
