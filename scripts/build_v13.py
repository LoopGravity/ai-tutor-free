#!/usr/bin/env python3
"""v13 build: adds the 'System Design & Distributed Systems' track (scripts/v13/sd13a-e.py: 28 lessons, including Neo Kim's
15 case studies), two concept cards, the system-design capstone, role mappings, the universal-path insertion, the untimed
'System Design (Neo Kim case studies)' path, glossary terms and cross-links to existing lessons (scripts/v13/extras13.py).
Applies on top of the committed v12 data (it does not re-run older builds) and replaces its own content wholesale, so
re-running it is idempotent."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v13"))
import extras13 as X, sd13a, sd13b, sd13c, sd13d, sd13e
NEW = {s["id"]: s for m in (sd13a, sd13b, sd13c, sd13d, sd13e) for s in m.S}
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}
    s["lesson"]["related"] = list(X.RELATED.get(s["id"], [])); return s
assert sorted(X.ALL_IDS) == sorted(NEW), set(X.ALL_IDS) ^ set(NEW)
cur["tracks"] = [t for t in cur["tracks"] if t["id"] != X.TRACK["id"]]
track = dict(id=X.TRACK["id"], name=X.TRACK["name"], role=X.TRACK["role"], icon=X.TRACK["icon"],
             levels=[dict(id=i, name=n, subjects=[clean(NEW[s]) for s in ids]) for i, n, ids in X.LEVELS])
mi = next(i for i, t in enumerate(cur["tracks"]) if t["id"] == "ml")
cur["tracks"].insert(mi + 1, track)                                   # backend, ml, sysdesign, architect, ...
ids = {c["id"] for c in X.CONCEPTS}; concepts = [c for c in concepts if c["id"] not in ids] + X.CONCEPTS
cur["conceptIds"] = [c["id"] for c in concepts]
cur["capstones"]["sysdesign"] = X.CAPSTONE
for r in cur["roles"]:
    r["subjects"] = [s for s in r["subjects"] if s not in NEW] + list(X.ROLE_ADD.get(r["id"], []))
u = next(p for p in cur["paths"] if p["id"] == "universal-agentic")
st = [x for x in u["steps"] if x[1] not in NEW]
j = next(i for i, x in enumerate(st) if x[1] == X.UNIVERSAL_AFTER) + 1
u["steps"] = st[:j] + X.UNIVERSAL + st[j:]
cur["paths"] = [p for p in cur["paths"] if p["id"] != X.PATH["id"]] + [X.PATH]
for g in cur["glossary"]:
    if "definition" in g: g["def"] = g.pop("definition")
have = {g["term"].lower() for g in cur["glossary"]}
cur["glossary"] += [dict(term=t, **{"def": d}) for t, d in X.GLOSSARY if t.lower() not in have]
cur["glossary"].sort(key=lambda g: g["term"].lower())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
# ---- validation (v9-v12 bar) for new subjects + global integrity
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
WID = {"softmax", "tokenizer", "attention", "kvcache", "batching", "quant", "rag", "agentloop", "eval", "routing", "budget"}
errs = []; e = lambda c, sid, m: c or errs.append((sid, m)); ref = ALL["g-browser"]
for sid in NEW:
    s = ALL[sid]; L = s["lesson"]
    e(set(ref) <= set(s), sid, f"keys missing {set(ref)-set(s)}")
    e(W(L["intuition"]) >= 40 and len(L["how"]) >= 3 and W(L["example"]) >= 40, sid, "intuition/how/example")
    e(len(L["mistakes"]) >= 3 and W(L["enterprise"]) >= 25 and len(L["takeaways"]) >= 3, sid, "mistakes/enterprise/takeaways")
    e(L.get("diagram") and len(L.get("diagramAlt", "")) > 30, sid, "diagram")
    e((L.get("code") and L.get("lang") == "python") or (L.get("conceptual") is True and sid == "sd-interview"), sid, "code or approved conceptual")
    e(not L.get("widget") or L["widget"] in WID, sid, "widget"); e(L.get("enterpriseLabel") == "Illustrative scenario", sid, "label")
    e(all(r in ALL and r != sid for r in L["related"]), sid, "related")
    if "case" in L:
        c = L["case"]; e(c["url"].startswith("https://") and 2 <= len(re.findall(r"[.!?](\s|$)", c["summary"])) <= 5, sid, f"case sentences {len(re.findall(r'[.!?](\s|$)', c['summary']))}")
    else: e(L["enterprise"].startswith("Illustrative scenario") or "case" not in L, sid, "illustrative")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    for c in s["conceptIds"]: e(c in cur["conceptIds"], sid, "concept " + c)
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}")
        e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
for c in X.CONCEPTS: e(all(c.get(k) for k in ("id", "title", "summary", "body", "example", "mermaid", "trackHints")), "concept", c["id"])
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
for r in cur["roles"]:
    for sid in r["subjects"]: e(sid in ALL, r["id"], "role subj " + sid)
    e(len(r["subjects"]) == len(set(r["subjects"])), r["id"], "dup role subj")
e(all("def" in g and "definition" not in g for g in cur["glossary"]), "glossary", "keys")
e(len({g["term"].lower() for g in cur["glossary"]}) == len(cur["glossary"]), "glossary", "dups")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "13.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]; NS = [ALL[i] for i in NEW]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="13.0.0", tracks=len(cur["tracks"]), subjects=len(S), lessons=len(S), concepts=len(concepts), paths=len(cur["paths"]), glossary=len(cur["glossary"]), capstones=len(cur["capstones"]), roles=len(cur["roles"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    concept_diagrams=sum(1 for c in concepts if c.get("mermaid")), words=W(cur), words_with_concepts=W(cur) + W(concepts),
    real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code),
    code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    conceptual_lessons=sum(1 for s in S if s["lesson"].get("conceptual")), free_courses=len(cur.get("freeCourses", [])), lessons_with_widget=sum(1 for s in S if s["lesson"].get("widget")), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v13_new_subjects=len(NEW), v13_new_concepts=len(X.CONCEPTS), v13_real_case_studies=sum(1 for s in NS if "case" in s["lesson"]), v13_illustrative=sum(1 for s in NS if "case" not in s["lesson"]),
    v13_new_glossary=len(X.GLOSSARY), v13_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v13_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps(stats))
