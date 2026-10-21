#!/usr/bin/env python3
"""v15 build: AI Engineer Interview Prep (#/interview). It has 17 modules (diva's 15 concepts plus a coding round and an AI
system design round), with mapped lessons, practice questions with strong-answer checklists and weak answers, whiteboard
prompts, the typical interview structure, a project deep-dive template tied to the Project Ladder, an untimed path, one
pruning subtopic that fills a gap found while mapping, and audit rows (scripts/v15/). It applies on top of the committed
v14 data and replaces its own content wholesale, so re-running it is idempotent."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v15"))
import extras15 as X, iv15a, iv15b
MODS = iv15a.M + iv15b.M
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
PROJ = {p["id"] for p in cur["projects"]}
mods = []
for m in MODS:
    m = json.loads(json.dumps(m))
    for i, q in enumerate(m["questions"]): q["id"] = f"{m['id']}-q{i+1}"
    mods.append(m)
cur["interview"] = dict(intro=X.INTRO, source=X.SRC, structure=[dict(stage=a, what=b) for a, b in X.STRUCTURE], structureNote=X.STRUCTURE_NOTE,
                        deepDive=dict(intro=X.DEEPDIVE["intro"], sections=[dict(title=a, prompt=b) for a, b in X.DEEPDIVE["sections"]], projects=list(X.DEEPDIVE["projects"])),
                        pathId=X.PATH["id"], modules=mods)
cur["paths"] = [p for p in cur["paths"] if p["id"] != X.PATH["id"]] + [json.loads(json.dumps(X.PATH))]
for ps in X.SUBS:
    top = next(t for t in ALL[ps["subject"]]["topics"] if t["id"] == ps["topic"])
    top["subtopics"] = [x for x in top["subtopics"] if x["id"] != ps["sub"]["id"]] + [dict(ps["sub"])]
# ---- validation
errs = []; e = lambda c, w, m: c or errs.append((w, m))
e(len(mods) == 17 and [m["n"] for m in mods] == list(range(1, 18)), "modules", "17 numbered modules")
e(len({m["id"] for m in mods}) == 17, "modules", "unique ids")
for m in mods:
    e(m["lessons"] and all(l in ALL for l in m["lessons"]), m["id"], "lessons exist")
    e(all(p in PROJ for p in m["projects"]), m["id"], "projects exist")
    e(5 <= len(m["questions"]) <= 8, m["id"], f"question count {len(m['questions'])}")
    e({"junior", "senior"} <= {q["level"] for q in m["questions"]} or m["id"] == "iv-sysdesign", m["id"], "junior→senior spread")
    e(len(m["whiteboard"].split()) >= 12, m["id"], "whiteboard")
    for q in m["questions"]:
        e(q["level"] in ("junior", "mid", "senior") and len(q["covers"]) >= 3 and len(q["weak"]) > 10 and q["q"].strip().rstrip("'\"”").endswith(("?", ".")), q["id"], "question shape")
drill = [q for m in mods for q in m["questions"] if "refund policy" in q["q"]]
e(len(drill) == 1 and len(drill[0]["covers"]) >= 6, "drill", "refund-policy drill present")
e(not re.search(r"90 ?%", json.dumps(cur["interview"]).replace("'90% of interviews'", "")), "interview", "unsourced 90% claim repeated")
e(all(p in PROJ for p in X.DEEPDIVE["projects"]), "deepdive", "projects")
for tr, sid, _ in X.PATH["steps"]: e(TR.get(sid) == tr, X.PATH["id"], f"step {tr}/{sid}")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "15.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
S = list(ALL.values())
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="15.0.0", paths=len(cur["paths"]), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]),
    subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")), words=W(cur), words_with_concepts=W(cur) + W(concepts),
    interview_modules=len(mods), interview_questions=sum(len(m["questions"]) for m in mods),
    interview_questions_by_level={l: sum(1 for m in mods for q in m["questions"] if q["level"] == l) for l in ("junior", "mid", "senior")},
    interview_lesson_links=sum(len(m["lessons"]) for m in mods), interview_unique_lessons=len({l for m in mods for l in m["lessons"]}),
    v15_path_steps=len(X.PATH["steps"]), v15_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith(("interview", "v15", "version", "paths", "subtopic"))}))
