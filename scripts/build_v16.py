#!/usr/bin/env python3
"""v16 build: the 'Research Frontier' section (track `research`, page #/research): ten lessons on the papers in DAIR.AI's 'Top AI Papers
of the Week (Oct 26 - Nov 1, 2026)', each verified against the paper itself (scripts/v16/verify_papers.py writes
docs/research_verification.json; this build refuses to run if the lessons and that record disagree). It adds the intro and
critical-reading guide, reverse cross-links on existing lessons, the untimed 'Research Frontier (DAIR.AI Oct 26 - Nov 1 2026)' path and
audit rows. It applies on top of the committed v15 data and replaces its own content wholesale, so re-running it is idempotent."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v16"))
import extras16 as X, common16 as C, rf16a, rf16b5, rf16b, rf16c, make_art
NEW = {s["id"]: s for m in (rf16a, rf16b5, rf16b, rf16c) for s in m.S}
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
VER = json.loads((ROOT / "docs/research_verification.json").read_text())
assert list(NEW) != [] and sorted(NEW) == sorted(X.ORDER), set(NEW) ^ set(X.ORDER)
# ---- remove any previous v16 content (idempotent)
cids = {c["id"] for c in X.CONCEPTS}; concepts = [c for c in concepts if c["id"] not in cids] + X.CONCEPTS
cur["conceptIds"] = [i for i in cur["conceptIds"] if i not in cids] + [c["id"] for c in X.CONCEPTS]
cur["tracks"] = [t for t in cur["tracks"] if t["id"] != X.TRACK["id"]]
cur["paths"] = [p for p in cur["paths"] if p["id"] != X.PATH["id"]]
for t in cur["tracks"]:
    for l in t["levels"]:
        for s in l["subjects"]:
            if s["lesson"].get("related"): s["lesson"]["related"] = [r for r in s["lesson"]["related"] if not r.startswith("rf-")]
for s in cur["shared_core"]["subjects"]:
    if s["lesson"].get("related"): s["lesson"]["related"] = [r for r in s["lesson"]["related"] if not r.startswith("rf-")]
EXIST = {s["id"]: s for s in cur["shared_core"]["subjects"]}; EXIST.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
INT = {a: set(b) for a, b in X.INTERNAL.items()}
for a, bs in X.INTERNAL.items():
    for b in bs: INT.setdefault(b, set()).add(a)
def clean(s):
    s = json.loads(json.dumps(s)); s["conceptIds"] = list(dict.fromkeys(list(s.get("conceptIds", [])) + [c["id"] for c in X.CONCEPTS])); L = s["lesson"]; L = {k: v for k, v in L.items() if v is not None}
    L["results"] = [{k: v for k, v in r.items() if k != "needles"} for r in L["results"]]
    L["related"] = list(L["related"]) + [x for x in X.ORDER if x in INT.get(s["id"], ())]; s["lesson"] = L; return s
subs = {i: clean(NEW[i]) for i in X.ORDER}
track = dict(id=X.TRACK["id"], name=X.TRACK["name"], role=X.TRACK["role"], icon=X.TRACK["icon"],
             levels=[dict(id=i, name=n, subjects=[subs[s] for s in ids]) for i, n, ids in X.LEVELS])
cur["tracks"].append(track)
for sid in X.ORDER:                                                    # reverse links on the existing lessons (both ways)
    for r in NEW[sid]["lesson"]["related"]:
        t = EXIST[r]["lesson"]; t.setdefault("related", [])
        if sid not in t["related"]: t["related"].append(sid)
ALL = dict(EXIST); ALL.update(subs); TR.update({i: "research" for i in X.ORDER})
steps = []
for sid in X.ORDER:
    b, lab = X.BASE[sid]; steps += [[TR[b], b, lab], ["research", sid, X.PATH_LABELS[sid]]]
path = dict(X.PATH, steps=steps); cur["paths"].append(path)
# ---- verification summary (built from the saved verification record)
vp = VER["papers"]; papers = []
for n, sid in enumerate(X.ORDER, 1):
    P = subs[sid]["lesson"]["paper"]; rec = vp[P["id"]]
    papers.append(dict(n=n, sid=sid, id=P["id"], short=P["short"], title=P["title"], authors=P["authors"], submitted=P["submitted"], abs=P["abs"], html=P["html"], pdf=P["pdf"],
        status=P["verification"], notes=P["notes"], studyOnly=bool(subs[sid]["lesson"].get("studyOnly")), lessonTitle=subs[sid]["title"],
        claimsChecked=len(rec["claims"]), claimsFound=sum(1 for c in rec["claims"] if c["found"])))
cur["research"] = dict(intro=X.INTRO, source=X.SRC, how=[dict(title=a, text=b) for a, b in X.HOW], questions=list(X.OPEN_Q), pathId=X.PATH["id"],
                       verifiedOn=VER["checked_on"], checkedAgainst=VER["checked_against"], log=[dict(item=a, text=b) for a, b in X.LOG], papers=papers)
# ---- validation
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
errs = []; e = lambda c, sid, m: c or errs.append((sid, m)); ref = ALL["g-browser"]
STD = {"math", "random", "json", "re", "collections", "itertools", "statistics", "hashlib", "textwrap", "dataclasses", "typing", "time", "string", "heapq", "functools", "bisect"}
for i, sid in enumerate(X.ORDER, 1):
    s = ALL[sid]; L = s["lesson"]; P = L["paper"]
    e(set(ref) <= set(s), sid, f"keys missing {set(ref)-set(s)}")
    e(W(L["intuition"]) >= 40 and len(L["how"]) >= 3 and W(L["example"]) >= 40, sid, "intuition/how/example")
    e(len(L["mistakes"]) >= 3 and W(L["enterprise"]) >= 25 and len(L["takeaways"]) >= 3, sid, "mistakes/enterprise/takeaways")
    e(L.get("diagram") and len(L.get("diagramAlt", "")) > 30, sid, "diagram"); e(L.get("lang") == "python" and L.get("code"), sid, "code")
    e(L.get("enterpriseLabel") == "Illustrative scenario", sid, "label"); e(all(r in ALL and r != sid for r in L["related"]), sid, "related")
    e(any(r in EXIST for r in L["related"]), sid, "links an existing lesson")
    for r in L["related"]:
        if r in ALL: e(sid in ALL[r]["lesson"].get("related", []), sid, f"reverse link missing on {r}")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    e(any(r["url"] == P["abs"] for r in s["resources"]), sid, "abs page among resources")
    for c in s["conceptIds"]: e(c in cur["conceptIds"], sid, "concept " + c)
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}"); e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
    # research-specific bar
    e(L.get("research") is True and bool(L.get("studyOnly")) == (sid == "rf-embgemma"), sid, "research/studyOnly flags")
    e(f"({P['id']})" in s["title"], sid, "arXiv id in lesson title")
    e(P["abs"] == f"https://arxiv.org/abs/{P['id']}" and P["verification"].startswith("Confirmed") and len(P["notes"]) > 60, sid, "paper header")
    e(P["title"] == C.PAPERS[P["id"]]["title"] and P["submitted"] == C.PAPERS[P["id"]]["submitted"], sid, "paper header matches common16")
    e(len(L["results"]) >= 5 and all(r["url"] == f"https://arxiv.org/html/{P['id']}#{r['sec']}" and len(r["t"]) > 40 for r in L["results"]), sid, "results with section links")
    e(all(L["epistemic"].get(k) and len(L["epistemic"][k]) >= 2 for k in ("established", "claimed", "opinion")), sid, "established/claimed/opinion box")
    e(L["club"].startswith("Paper club drill:") and W(L["club"]) >= 40, sid, "paper club")
    e(L["intuition"] and "exercise" in L["example"].lower(), sid, "example describes the exercise")
    rec = vp.get(P["id"]); e(rec and rec["title_match"] and rec["date_match"] and rec["authors_match"], sid, "verification record: metadata")
    e(rec and len(rec["claims"]) == len(L["results"]) and all(c["found"] for c in rec["claims"]), sid, "verification record: all claims found")
    if rec: e(all(c["text"] == r["t"] and c["section"] == r["sec"] for c, r in zip(rec["claims"], L["results"])), sid, "verification record is stale: re-run scripts/v16/verify_papers.py --write")
    code = L["code"]; imps = set(re.findall(r"^\s*(?:import|from)\s+([A-Za-z_][\w.]*)", code, re.M)); imps = {x.split(".")[0] for x in imps}
    e(imps <= STD, sid, f"code imports non-stdlib {imps - STD}")
    e(not re.search(r"subprocess|os\.system|socket|urllib|http\.client|\beval\(|\bexec\(|api[_-]?key|openrouter|ollama|llama[_.-]?cpp|\btransformers\b|\btorch\b|huggingface|vertexai|genai|google\.", code, re.I), sid, "code uses no model API, network or execution")
    e(code.rstrip().endswith('print("ok")'), sid, "code ends with ok marker")
    e(bool(re.search(r"mock|toy|synthetic|invented|made-up|no model", code + L["example"], re.I)), sid, "labelled mock/toy")
e(subs["rf-embgemma"]["title"].startswith("Study only:") and "study-only" in subs["rf-embgemma"]["lesson"]["example"].lower(), "rf-embgemma", "study-only label")
e(not re.search(r"gemma|gemini|google", subs["rf-embgemma"]["lesson"]["code"], re.I) or "STUDY ONLY" in subs["rf-embgemma"]["lesson"]["code"], "rf-embgemma", "code header")
for sid in X.ORDER:
    if sid != "rf-embgemma": e(not subs[sid]["title"].startswith("Study only"), sid, "only lesson 10 is study only")
for tr, sid, _ in path["steps"]: e(TR.get(sid) == tr, path["id"], f"step {tr}/{sid}")
for c in X.CONCEPTS: e(all(c.get(k) for k in ("id", "title", "summary", "body", "example", "mermaid", "trackHints")), "concept", c["id"])
e(len(papers) == 10 and [p["n"] for p in papers] == list(range(1, 11)) and all(p["claimsChecked"] == p["claimsFound"] > 0 for p in papers), "research", "papers table")
e(len(cur["research"]["how"]) >= 6 and "ACTIVE RESEARCH" in X.INTRO, "research", "intro and reading guide")
e(len({p["id"] for p in cur["paths"]}) == len(cur["paths"]), "paths", "dup path id")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "16.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
make_art.write(ROOT)
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list({s["id"]: s for s in cur["shared_core"]["subjects"] + [s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]]}.values()); NS = [subs[i] for i in X.ORDER]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="16.0.0", tracks=len(cur["tracks"]), subjects=len(S), lessons=len(S), paths=len(cur["paths"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=sum(1 for s in S if s["lesson"].get("code")),
    code_by_lang={l: sum(1 for s in S if s["lesson"].get("code") and s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in S if s["lesson"].get("code")})},
    subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v16_research_lessons=len(NS), v16_papers_verified=len(papers), v16_claims_checked=sum(p["claimsChecked"] for p in papers), v16_claims_found=sum(p["claimsFound"] for p in papers),
    v16_new_concepts=len(X.CONCEPTS), concepts=len(concepts), v16_study_only=sum(1 for s in NS if s["lesson"].get("studyOnly")), v16_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v16_path_steps=len(steps), v16_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith(("v16", "version", "tracks", "lessons", "paths"))}))
