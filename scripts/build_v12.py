#!/usr/bin/env python3
"""v12 build: runs build_v11, then adds the 'ML & Deep Learning Foundations' track (scripts/v12/ml12a.py, ml12b.py),
two concept cards, the ML capstone, role and path mappings, the 'AI Engineer (Dhanush N roadmap)' path, glossary terms,
free-course resources and the free-course catalogue (scripts/v12/extras12.py). Also normalises glossary keys
(v10/v11 entries used 'definition' while the app reads 'def'). Idempotent: v12 content is replaced on every run."""
import json, re, sys, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v12"))
# NOTE: unlike v9-v11, this build does NOT re-run the older chain: build_v8/v9 read the current curriculum.json and fail once
# v11 subjects exist (their notes table does not know v11 URLs). v12 applies on top of the committed v11 data and replaces
# its own content wholesale, so re-running it is idempotent.
import extras12 as X, ml12a, ml12b
NEW = {s["id"]: s for s in ml12a.S + ml12b.S}
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}; return s
assert sorted(s for _, _, ids in X.LEVELS for s in ids) == sorted(NEW)
cur["tracks"] = [t for t in cur["tracks"] if t["id"] != "ml"]
track = dict(id=X.TRACK["id"], name=X.TRACK["name"], role=X.TRACK["role"], icon=X.TRACK["icon"],
             levels=[dict(id=i, name=n, subjects=[clean(NEW[s]) for s in ids]) for i, n, ids in X.LEVELS])
bi = next((i for i, t in enumerate(cur["tracks"]) if t["id"] == "backend"), -1)
cur["tracks"].insert(bi + 1, track)
ids = {c["id"] for c in X.CONCEPTS}; concepts = [c for c in concepts if c["id"] not in ids] + X.CONCEPTS
cur["conceptIds"] = [c["id"] for c in concepts]
cur["capstones"]["ml"] = X.CAPSTONE
for r in cur["roles"]:
    for sid in X.ROLE_ADD.get(r["id"], []):
        if sid not in r["subjects"]: r["subjects"].append(sid)
u = next(p for p in cur["paths"] if p["id"] == "universal-agentic")
st = [x for x in u["steps"] if x[1] not in NEW]
# v11 lessons were appended after the capstones because their anchor (g-browser) is not on this path; move them next to g-frameworks
v11 = [x for x in st if x[1] in ("g-cua", "g-reflect", "g-consensus")]
if v11 and st.index(v11[0]) > max(i for i, x in enumerate(st) if x[0] == "capstone"):
    st = [x for x in st if x not in v11]; j = next(i for i, x in enumerate(st) if x[1] == "g-frameworks") + 1; st = st[:j] + v11 + st[j:]
j = next(i for i, x in enumerate(st) if x[1] == X.UNIVERSAL_AFTER) + 1
u["steps"] = st[:j] + X.UNIVERSAL + st[j:]
cur["paths"] = [p for p in cur["paths"] if p["id"] != X.PATH["id"]] + [X.PATH]
for g in cur["glossary"]:
    if "definition" in g: g["def"] = g.pop("definition")
have = {g["term"].lower() for g in cur["glossary"]}
cur["glossary"] += [dict(term=t, **{"def": d}) for t, d in X.GLOSSARY if t.lower() not in have]
cur["glossary"].sort(key=lambda g: g["term"].lower())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
added = []
for sid, rs in X.EXISTING_ADD.items():
    s = ALL[sid]; urls = {r["url"] for r in s["resources"]}
    for r in rs:
        if r["url"] not in urls: s["resources"].append(dict(r)); added.append((sid, r["url"]))
# dead/moved links found by the v12 linkcheck (re-verified live 2026-10-20)
URL_FIX = {"https://wiki.python.org/moin/TimeComplexity": "https://wiki.python.org/python/language/TimeComplexity.html",   # old MoinMoin URL now 404s
           "https://stanford-cs336.github.io/spring2025/": "https://cs336.stanford.edu/spring2025/"}                       # old host times out
for s_ in ALL.values():
    seen = set()
    for r in list(s_["resources"]):
        r["url"] = URL_FIX.get(r["url"], r["url"])
        if r["url"] in seen: s_["resources"].remove(r)
        seen.add(r["url"])
cur["freeCourses"] = [dict(topic=t, title=ti, provider=p, url=u_, level=lv, why=w, lessons=ls) for t, ti, p, u_, lv, w, ls in X.FREE]
cur["freeCoursesDropped"] = [dict(name=n, url=u_, reason=r) for n, u_, r in X.DROPPED_FREE]
# ---- validation (v9-v11 bar) for new subjects + global integrity
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
WID = {"softmax", "tokenizer", "attention", "kvcache", "batching", "quant", "rag", "agentloop", "eval", "routing", "budget"}
errs = []; e = lambda c, sid, m: c or errs.append((sid, m)); ref = ALL["g-browser"]
for sid in NEW:
    s = ALL[sid]; L = s["lesson"]
    e(set(ref) <= set(s), sid, f"keys missing {set(ref)-set(s)}")
    e(W(L["intuition"]) >= 40 and len(L["how"]) >= 3 and W(L["example"]) >= 40, sid, "intuition/how/example")
    e(len(L["mistakes"]) >= 3 and W(L["enterprise"]) >= 25 and len(L["takeaways"]) >= 3, sid, "mistakes/enterprise/takeaways")
    e(L.get("diagram") and len(L.get("diagramAlt", "")) > 30, sid, "diagram"); e(L.get("code"), sid, "code")
    e(not L.get("widget") or L["widget"] in WID, sid, "widget"); e(L.get("enterpriseLabel") == "Illustrative scenario", sid, "label")
    if "case" in L:
        c = L["case"]; e(c["url"].startswith("https://") and 2 <= len(re.findall(r"[.!?](\s|$)", c["summary"])) <= 5, sid, f"case sentences {len(re.findall(r'[.!?](\s|$)', c['summary']))}")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    for c in s["conceptIds"]: e(c in cur["conceptIds"], sid, "concept " + c)
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}")
        e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
for sid, url in added: e(len(next(r for r in ALL[sid]["resources"] if r["url"] == url)["why"]) > 60, sid, "added why")
for f in cur["freeCourses"]:
    e(f["url"].startswith("https://") and len(f["why"]) > 60 and all(l in ALL for l in f["lessons"]), "free", f["title"])
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
for r in cur["roles"]:
    for sid in r["subjects"]: e(sid in ALL, r["id"], "role subj " + sid)
e(all("def" in g and "definition" not in g for g in cur["glossary"]), "glossary", "keys")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "12.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="12.0.0", tracks=len(cur["tracks"]), subjects=len(S), lessons=len(S), concepts=len(concepts), paths=len(cur["paths"]), glossary=len(cur["glossary"]), capstones=len(cur["capstones"]), roles=len(cur["roles"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    concept_diagrams=sum(1 for c in concepts if c.get("mermaid")), words=W(cur), words_with_concepts=W(cur) + W(concepts),
    real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code),
    code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    conceptual_lessons=sum(1 for s in S if s["lesson"].get("conceptual")), free_courses=len(cur["freeCourses"]), lessons_with_widget=sum(1 for s in S if s["lesson"].get("widget")), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v12_new_subjects=len(NEW), v12_new_concepts=len(X.CONCEPTS), v12_resources_added_to_existing=sum(1 for sid, rs in X.EXISTING_ADD.items() for r in rs if any(x["url"] == r["url"] for x in ALL[sid]["resources"])), v12_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps(stats))
