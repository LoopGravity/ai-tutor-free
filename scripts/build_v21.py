#!/usr/bin/env python3
"""v21 build: planning/coordination frameworks, RL beyond tables, advantages/PRMs/distillation, tenancy/MapReduce/transport, lakehouse/pipelines;
plus QA fixes (quiz rotation, orphan links, IR-book DOI, moved vLLM URL, reel courses, third-party pip labels).
Applies on top of the committed v20 data and replaces its own content wholesale, so re-running is idempotent."""
import ast, hashlib, importlib.util, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v21")); sys.path.insert(0, str(ROOT / "scripts/v20")); sys.path.insert(0, str(ROOT / "scripts/v10"))
import extras21 as X, g21a, g21b, g21c
from common20 import Q as RQ
NEW = {s["id"]: s for m in (g21a, g21b, g21c) for s in m.S}
assert sorted(NEW) == sorted(X.NEW_IDS), set(NEW) ^ set(X.NEW_IDS)
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())

def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}
    s["lesson"]["related"] = list(X.RELATED[s["id"]]); return s

for tid, lid, lname, ids in X.LEVELS:
    track = next(t for t in cur["tracks"] if t["id"] == tid)
    track["levels"] = [l for l in track["levels"] if l["id"] != lid]
    track["levels"].append(dict(id=lid, name=lname, subjects=[clean(NEW[i]) for i in ids]))
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})

# level art: copy previous level's art
for tid, lid, lname, ids in X.LEVELS:
    track = next(t for t in cur["tracks"] if t["id"] == tid); n = len(track["levels"])
    prev_path = ROOT / f"assets/img/level-{tid}-{n-1}.svg"
    prev = prev_path.read_text() if prev_path.exists() else (ROOT / f"assets/img/level-{tid}-4.svg").read_text()
    m = re.search(r'id="(g[a-z]+)(\d+)"', prev)
    if m:
        gid_old = m.group(1) + m.group(2); gid_new = f"g{tid}{n}"
        svg = prev.replace(gid_old, gid_new)
    else:
        svg = prev
    svg = re.sub(r'aria-label="[^"]*"', f'aria-label="Level {n} {lname.split(" ", 1)[1] if " " in lname else lname}"', svg)
    if 'cx="56"' not in svg: svg = svg.replace("</svg>", '<circle cx="56" cy="20" r="3" fill="#34d399"/><circle cx="84" cy="20" r="3" fill="#34d399"/></svg>')
    (ROOT / f"assets/img/level-{tid}-{n}.svg").write_text(svg)

# reverse links, strip previous v21 related additions first
for s in ALL.values():
    if s["id"] in NEW: continue
    rel = s["lesson"].get("related")
    if rel is not None or s["id"] in X.REVERSE or s["id"] in X.ORPHAN_LINKS:
        rel = [r for r in (rel or []) if r not in NEW and r not in X.ORPHAN_LINKS.get(s["id"], [])]
        s["lesson"]["related"] = rel + list(X.REVERSE.get(s["id"], [])) + [r for r in X.ORPHAN_LINKS.get(s["id"], []) if r not in rel and r != s["id"]]

# attach resources (strip our own previous additions by url+title)
ATT = [(sid, r) for sid, rs in X.SRC_ATTACH.items() for r in rs]
for sid, r in ATT:
    ALL[sid]["resources"] = [x for x in ALL[sid]["resources"] if not (x["url"] == r["url"] and x["title"] == r["title"])]
added, skipped = [], []
for sid, r in ATT:
    if any(x["url"] == r["url"] for x in ALL[sid]["resources"]): skipped.append((sid, r["url"])); continue
    ALL[sid]["resources"].append(dict(r)); added.append((sid, r["title"]))

# URL fixes (moved pages)
for (sid, old), newr in X.URL_FIX.items():
    for i, r in enumerate(ALL[sid]["resources"]):
        if r["url"] == old: ALL[sid]["resources"][i] = dict(newr)

# stale code fixes
code_fixed = []
for sid, pairs in X.CODE_FIX.items():
    for old, new in pairs:
        if old in ALL[sid]["lesson"]["code"]: ALL[sid]["lesson"]["code"] = ALL[sid]["lesson"]["code"].replace(old, new); code_fixed.append(sid)
# quiz text fixes (duplicates)
for (sid, old), new in X.QTEXT_FIX.items():
    for q in ALL[sid]["quiz"]:
        if q["q"] == old: q["q"] = new
# quiz answer-position rotation for lessons that still have all answers in one slot
rotated = 0
for s in ALL.values():
    if s["id"] in NEW: continue
    quiz = s.get("quiz") or []
    if len(quiz) < 2: continue
    if len({q["answer"] for q in quiz}) > 1: continue
    # skip if any choice text references a letter/position ("option A", "choice 1", "the first")
    blob = " ".join(c for q in quiz for c in q["choices"]).lower()
    if any(p in blob for p in ("option a", "option b", "option c", "option d", "choice a", "choice b", "the first option", "the second option", "the third option", "the fourth option")): continue
    newq = []
    for q in quiz:
        # reconstruct as if answer were at index 0 then rotate with the same helper
        ch0 = list(q["choices"]); a = q["answer"]; ch0 = [ch0[a]] + ch0[:a] + ch0[a+1:]
        newq.append(RQ(q["q"], ch0, 0, q["why"]))
    if len({x["answer"] for x in newq}) == 1:   # hash rotation coincided; shift question i by i more positions (deterministic)
        for i, x in enumerate(newq):
            n = len(x["choices"]); k = i % n
            if k: x["choices"] = x["choices"][-k:] + x["choices"][:-k]; x["answer"] = (x["answer"] + k) % n
    assert len({x["answer"] for x in newq}) > 1
    s["quiz"] = newq; rotated += 1

# third-party pip labels for lessons that import non-stdlib modules
STD = set(sys.stdlib_module_names)
pip_labelled = 0
for s in ALL.values():
    L = s["lesson"]; src = L.get("code") or ""; lang = L.get("lang")
    if lang != "python" or not src: continue
    try: tree = ast.parse(src)
    except SyntaxError: continue
    mods = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names} | \
           {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    third = sorted(m for m in mods - STD if m in X.PIP)
    if not third: continue
    packs = sorted({X.PIP[m] for m in third}); note = "Requires " + ", ".join(f"pip install {p}" for p in packs)
    if s["id"] in X.VERIFIED_WITH: note += f" ({X.VERIFIED_WITH[s['id']]})"
    else: note += "."
    # put the note above the code by prepending a comment; also store as codeNote for future UI
    if not src.lstrip().startswith("# Requires "):
        L["code"] = "# " + note + "\n" + src
    L["codeNote"] = note; pip_labelled += 1

# free courses from the reel
fc = cur.setdefault("freeCourses", [])
seen = {c["url"] for c in fc}
added_courses = []
for c in X.COURSES:
    if c["url"] in seen: continue
    # validate lesson ids
    assert all(l in ALL for l in c["lessons"]), c
    fc.append(dict(c)); seen.add(c["url"]); added_courses.append(c["title"])
cur["freeCourses"] = fc
if "library" in cur and "v21Source" not in cur["library"]:
    cur["library"]["v21Source"] = X.LIB_SOURCE_NOTE

# glossary + path
gl = {t.lower() for t, _ in X.GLOSSARY}
cur["glossary"] = [g for g in cur["glossary"] if g["term"].lower() not in gl] + [dict(term=t, **{"def": d}) for t, d in X.GLOSSARY]
cur["glossary"].sort(key=lambda g: g["term"].lower())
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
path = dict(X.PATH); path["steps"] = [[TR[sid], sid, label] for sid, label in X.PATH["steps"]]
cur["paths"] = [p for p in cur["paths"] if p["id"] != path["id"]] + [path]

# validation
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
errs = []; e = lambda c, sid, m: c or errs.append((sid, m)); ref = ALL["g-browser"]
for sid in NEW:
    s = ALL[sid]; L = s["lesson"]
    e(set(ref) <= set(s), sid, f"keys missing {set(ref)-set(s)}")
    e(W(L["intuition"]) >= 40 and len(L["how"]) >= 3 and W(L["example"]) >= 40, sid, "intuition/how/example")
    e(len(L["mistakes"]) >= 3 and W(L["enterprise"]) >= 25 and len(L["takeaways"]) >= 3, sid, "mistakes/enterprise/takeaways")
    e(L.get("diagram") and len(L.get("diagramAlt", "")) > 30, sid, "diagram"); e(L.get("code") and L.get("lang") == "python", sid, "python code")
    e(L.get("enterpriseLabel") == "Illustrative scenario", sid, "label"); e(all(r in ALL and r != sid for r in L["related"]), sid, "related")
    e(L["enterprise"].startswith("Illustrative scenario"), sid, "illustrative")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}"); e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
    blob = json.dumps(s, ensure_ascii=False).lower()
    e(not any(w in blob for w in ("gemini", "vertex", "google ai studio", "ollama", "openrouter", "kimi", "minimax", "fugu", "cursor")), sid, "forbidden provider named")
    e(len({q["answer"] for q in s["quiz"]}) > 1, sid, "quiz answers all in one position")
for sid, r in ATT:
    e(r.get("level") and len(r["why"]) > 60 and r["url"].startswith("https://"), sid, "attached resource"); e(len({x["url"] for x in ALL[sid]["resources"]}) == len(ALL[sid]["resources"]), sid, "dup after attach")
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
e(len({g["term"].lower() for g in cur["glossary"]}) == len(cur["glossary"]), "glossary", "dups")
e(len({c["url"] for c in cur["freeCourses"]}) == len(cur["freeCourses"]), "freeCourses", "dup url")
e(len(X.NEW_IDS) == 16, "v21", "lesson count")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)

cur["meta"]["version"] = "21.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False)); (ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)

S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]; NS = [ALL[i] for i in NEW]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="21.0.0", subjects=len(S), lessons=len(S), paths=len(cur["paths"]), glossary=len(cur["glossary"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code), code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    library_items=len(cur["library"]["items"]), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    free_courses=len(cur["freeCourses"]),
    v21_new_lessons=len(NEW), v21_new_levels=len(X.LEVELS), v21_new_quiz=sum(len(s["quiz"]) for s in NS), v21_new_glossary=len(X.GLOSSARY),
    v21_lesson_resources_added=len(added), v21_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v21_reverse_links=sum(len(v) for v in X.REVERSE.values()),
    v21_quiz_rotated=rotated, v21_orphan_links=sum(len(v) for v in X.ORPHAN_LINKS.values()), v21_pip_labelled=pip_labelled, v21_courses_added=len(added_courses), v21_code_fixed=sorted(set(code_fixed)) or sorted(X.CODE_FIX),
    v21_checked_on=X.CHECKED_ON)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2))
print(json.dumps({k: v for k, v in stats.items() if k.startswith("v21") or k in ("version", "lessons", "quiz", "paths", "glossary", "free_courses", "library_items")}, indent=1))
print("attached", len(added), "skipped", skipped, "courses", added_courses)
