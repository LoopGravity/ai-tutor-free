#!/usr/bin/env python3
"""Whole-site content validator (v21): quizzes, lesson bar, ids, paths, related links, duplicates, orphans, glossary.
Writes docs/content_validation.json; exits 1 on any hard error. Warnings are reported but do not fail."""
import json, re, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
d = json.loads((ROOT / "data/curriculum.json").read_text())
S = list(d["shared_core"]["subjects"]); TR = {s["id"]: "shared" for s in S}
for t in d["tracks"]:
    for l in t["levels"]:
        for s in l["subjects"]: S.append(s); TR[s["id"]] = t["id"]
ALL = {s["id"]: s for s in S}
err, warn = [], []
E_ = lambda sid, m: err.append(f"{sid}: {m}"); W_ = lambda sid, m: warn.append(f"{sid}: {m}")
ids = [s["id"] for s in S]
for k, v in collections.Counter(ids).items():
    if v > 1: E_(k, f"duplicate id x{v}")
titles = collections.Counter(s["title"].strip().lower() for s in S)
for k, v in titles.items():
    if v > 1: W_(k, f"duplicate title x{v}")
qtext = collections.defaultdict(list); nq = 0
for s in S:
    sid = s["id"]
    if len(s.get("quiz", [])) < 3: E_(sid, f"only {len(s.get('quiz', []))} quiz questions")
    for i, q in enumerate(s.get("quiz", [])):
        nq += 1; qtext[q["q"].strip().lower()].append(sid)
        if not isinstance(q.get("answer"), int) or not (0 <= q["answer"] < len(q.get("choices", []))): E_(sid, f"q{i} answer index out of range")
        if len(q.get("choices", [])) < 2: E_(sid, f"q{i} fewer than 2 choices")
        if len({c.strip().lower() for c in q["choices"]}) != len(q["choices"]): E_(sid, f"q{i} duplicate choices")
        if not (q.get("why") or "").strip(): E_(sid, f"q{i} no explanation")
        if any(not str(c).strip() for c in q["choices"]): E_(sid, f"q{i} empty choice")
    pos = {q["answer"] for q in s.get("quiz", [])}
    if len(s.get("quiz", [])) >= 4 and len(pos) == 1: W_(sid, "all quiz answers at one position")
    L = s.get("lesson", {})
    for k in ("intuition", "how", "example", "mistakes", "takeaways"):
        if not L.get(k): E_(sid, f"lesson.{k} missing")
    if not L.get("diagram") and not L.get("widget"): E_(sid, "no diagram or widget")
    if not L.get("code") and not L.get("conceptual"): E_(sid, "no code and not marked conceptual")
    for r in L.get("related", []) or []:
        if r not in ALL: E_(sid, f"related -> missing {r}")
        if r == sid: E_(sid, "related to itself")
    urls = [r["url"] for r in s.get("resources", [])]
    if len(set(urls)) != len(urls): E_(sid, "duplicate resource URL")
    for r in s.get("resources", []):
        if not r["url"].startswith("https://"): E_(sid, f"non-https resource {r['url']}")
for k, v in qtext.items():
    if len(v) > 1: W_(",".join(v), f"same quiz question in {len(v)} lessons: {k[:70]}")
inbound = collections.Counter(r for s in S for r in (s["lesson"].get("related") or []))
inpath = {st[1] for p in d["paths"] for st in p["steps"]}
orphans = [s["id"] for s in S if inbound[s["id"]] == 0 and not (s["lesson"].get("related")) and s["id"] not in inpath]
for o in orphans: W_(o, "orphan: no related links in or out and in no path (still reachable from its track)")
for p in d["paths"]:
    seen = set()
    for tr, sid, _ in p["steps"]:
        if tr == "capstone": continue
        if sid not in ALL: E_(p["id"], f"path step -> missing lesson {sid}")
        elif TR[sid] != tr: E_(p["id"], f"path step {sid} track {tr} != {TR[sid]}")
        if sid in seen: W_(p["id"], f"path repeats {sid}")
        seen.add(sid)
    if p.get("weeks") or re.search(r"\b\d+\s*weeks?\b", json.dumps(p)): W_(p["id"], "path mentions weeks (paths are meant to be untimed)")
g = collections.Counter(x["term"].strip().lower() for x in d["glossary"])
for k, v in g.items():
    if v > 1: E_("glossary", f"duplicate term {k}")
out = dict(lessons=len(S), quiz_questions=nq, paths=len(d["paths"]), glossary=len(d["glossary"]), errors=err, warnings=warn, orphans=orphans)
(ROOT / "docs/content_validation.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(dict(lessons=len(S), quiz=nq, paths=len(d["paths"]), errors=len(err), warnings=len(warn), orphans=len(orphans)))); [print("ERR", x) for x in err[:40]]; [print("WARN", x) for x in warn[:60]]
sys.exit(1 if err else 0)
