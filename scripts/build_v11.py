#!/usr/bin/env python3
"""v11 build: runs build_v10, then adds three agentic lessons (computer-use agents, reflection loops, consensus/voting)
from Suraj Sharma's '12 stages of AI agent engineering' post (scripts/v11/agentic11.py). Idempotent."""
import json, re, sys, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v11"))
subprocess.run([sys.executable, str(ROOT / "scripts/build_v10.py")] + (["--force"] if "--force" in sys.argv else []), check=True, stdout=subprocess.DEVNULL)
import agentic11 as X
NEW = {s["id"]: s for s in X.S}
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}; return s
ag = next(t for t in cur["tracks"] if t["id"] == "agentic")
for l in ag["levels"]:
    l["subjects"] = [s for s in l["subjects"] if s["id"] not in NEW] + [clean(NEW[s]) for s in X.PLACEMENT.get(l["id"], [])]
ids = {c["id"] for c in X.CONCEPTS}; concepts = [c for c in concepts if c["id"] not in ids] + X.CONCEPTS
cur["conceptIds"] = [c["id"] for c in concepts]
for sid in ("g-reflect", "g-consensus"):
    pass
for r in cur["roles"]:
    for sid in X.ROLE_ADD.get(r["id"], []):
        if sid not in r["subjects"]: r["subjects"].append(sid)
def insert(p, after, add):
    st = [x for x in p["steps"] if x[1] not in NEW]
    j = next((i for i, x in enumerate(st) if x[1] == after), None)
    j = len(st) if j is None else j + 1
    p["steps"] = st[:j] + add + st[j:]
for p in cur["paths"]:
    if p["id"] == "universal-agentic": insert(p, X.UNIVERSAL_AFTER, X.UNIVERSAL)
    elif p["id"] in X.PATH_ADD:
        last = max((i for i, x in enumerate(p["steps"]) if x[0] == "agentic" and x[1] not in NEW), default=None)
        insert(p, p["steps"][last][1] if last is not None else None, X.PATH_ADD[p["id"]])
have = {g["term"] for g in cur["glossary"]}
cur["glossary"] += [dict(term=t, definition=d) for t, d in X.GLOSSARY if t not in have]
cur["glossary"].sort(key=lambda g: g["term"].lower())
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
errs = []; e = lambda c, sid, m: c or errs.append((sid, m)); ref = ALL["g-browser"]
for sid in NEW:
    s = ALL[sid]; L = s["lesson"]
    e(set(ref) <= set(s), sid, f"keys missing {set(ref)-set(s)}")
    e(W(L["intuition"]) >= 40 and len(L["how"]) >= 3 and W(L["example"]) >= 40, sid, "intuition/how/example")
    e(len(L["mistakes"]) >= 3 and W(L["enterprise"]) >= 25 and len(L["takeaways"]) >= 3, sid, "mistakes/enterprise/takeaways")
    e(L.get("diagram") and len(L.get("diagramAlt", "")) > 30, sid, "diagram"); e(L.get("code"), sid, "code")
    e(L.get("enterpriseLabel") == "Illustrative scenario", sid, "label")
    if "case" in L:
        c = L["case"]; e(c["url"].startswith("https://") and 2 <= len(re.findall(r"[.!?](\s|$)", c["summary"])) <= 5, sid, "case")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}")
        e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
for r in cur["roles"]:
    for sid in r["subjects"]: e(sid in ALL, r["id"], "role subj " + sid)
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "11.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="11.0.0", subjects=len(S), lessons=len(S), concepts=len(concepts), glossary=len(cur["glossary"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    concept_diagrams=sum(1 for c in concepts if c.get("mermaid")), words=W(cur), words_with_concepts=W(cur) + W(concepts),
    real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code),
    code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    conceptual_lessons=sum(1 for s in S if s["lesson"].get("conceptual")), v11_new_subjects=len(NEW), v11_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps(stats))
