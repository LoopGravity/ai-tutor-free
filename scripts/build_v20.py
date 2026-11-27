#!/usr/bin/env python3
"""v20 build: RL book review (dipeshgautam2012/rl-book-project) plus the owed g-mcp rewrite for the MCP 2026-07-28 revision.
Adds three levels (ml m-l5, engineer e-l6, agentic g-l7) with eight lessons (scripts/v20/g20a.py, g20b.py, g20c.py), attaches the repository and verified sources to matching lessons,
adds the repository to the Library, an untimed path, glossary terms, reverse links, level art and docs/rlbook_verification.json; rewrites g-mcp (scripts/v20/mcpfix20.py).
Applies on top of the committed v19 data and replaces its own content wholesale, so re-running is idempotent."""
import csv, io, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v20")); sys.path.insert(0, str(ROOT / "scripts/v10"))
import extras20 as X, g20a, g20b, g20c, mcpfix20
NEW = {s["id"]: s for m in (g20a, g20b, g20c) for s in m.S}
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
# level art: copy the previous level's art for the track, new gradient id, label and an extra mark (deterministic)
for tid, lid, lname, ids in X.LEVELS:
    track = next(t for t in cur["tracks"] if t["id"] == tid); n = len(track["levels"])
    prev = (ROOT / f"assets/img/level-{tid}-{n-1}.svg").read_text()
    if f'id="g{tid}{n-1}"' not in prev: prev = (ROOT / f"assets/img/level-{tid}-4.svg").read_text()
    m = re.search(r'id="(g[a-z]+)(\d+)"', prev); gid_old = m.group(1) + m.group(2); gid_new = f"g{tid}{n}"
    svg = prev.replace(gid_old, gid_new); svg = re.sub(r'aria-label="[^"]*"', f'aria-label="Level {n} {lname.split(" ", 1)[1]}"', svg)
    svg = svg.replace("</svg>", f'<circle cx="56" cy="20" r="3" fill="#34d399"/><circle cx="84" cy="20" r="3" fill="#34d399"/></svg>') if "cx=\"56\"" not in svg else svg
    (ROOT / f"assets/img/level-{tid}-{n}.svg").write_text(svg)
# ---- g-mcp rewrite (owed from v19) and earlier-revision labels on other lessons' MCP spec links
mcp_log = mcpfix20.apply(ALL["g-mcp"]); mcp_errs = mcpfix20.verify(ALL["g-mcp"])
SUF = " An earlier MCP revision; the current 2026-07-28 revision is stateless (see MCP on the Wire)."
OLDREV = {"g-tools": "https://modelcontextprotocol.io/specification/2025-11-25", "sd-ai-agents": "https://modelcontextprotocol.io/specification/2025-06-18", "d-connect": "https://modelcontextprotocol.io/specification/2025-06-18"}
for sid, url in OLDREV.items():
    for r in ALL[sid]["resources"]:
        if r["url"] == url and SUF not in r["why"]: r["why"] += SUF
# ---- reverse links, attached resources (strip own previous additions first)
for s in ALL.values():
    if s["id"] in NEW: continue
    rel = s["lesson"].get("related")
    if rel is not None or s["id"] in X.REVERSE:
        rel = [r for r in (rel or []) if r not in NEW]
        s["lesson"]["related"] = rel + list(X.REVERSE.get(s["id"], []))
ATT = [(sid, r) for sid, r in X.RLB_ATTACH.items()] + [(sid, r) for sid, rs in X.SRC_ATTACH.items() for r in rs]
for sid, r in ATT: ALL[sid]["resources"] = [x for x in ALL[sid]["resources"] if not (x["url"] == r["url"] and x["title"] == r["title"])]      # strip our own earlier additions (same url and title), never a pre-existing resource with another title
added, skipped = [], []
for sid, r in ATT:
    if any(x["url"] == r["url"] for x in ALL[sid]["resources"]): skipped.append((sid, r["url"])); continue      # already cited by that lesson before v20
    ALL[sid]["resources"].append(dict(r)); added.append((sid, r["title"]))
# ---- library, glossary, path
LB = cur["library"]; lib = dict(X.LIB)
if not lib["badge"]: lib.pop("badge")
LB["items"] = [i for i in LB["items"] if i["url"] != X.LIB["url"]] + [lib]
gl = {t.lower() for t, _ in X.GLOSSARY}
cur["glossary"] = [g for g in cur["glossary"] if g["term"].lower() not in gl] + [dict(term=t, **{"def": d}) for t, d in X.GLOSSARY]
cur["glossary"].sort(key=lambda g: g["term"].lower())
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
path = dict(X.PATH); path["steps"] = [[TR[sid], sid, label] for sid, label in X.PATH["steps"]]
cur["paths"] = [p for p in cur["paths"] if p["id"] != path["id"]] + [path]
# ---- v19 follow-up: the gap-map row for MCP is no longer "g-mcp not rewritten"
if cur.get("aafs"):
    for row in cur["aafs"]["gapMap"]:
        if row["aafs"].startswith("Phase 07 Model Context Protocol"):
            row["action"] = "New lesson g-wire; current spec attached to g-mcp; g-mcp body rewritten for the 2026-07-28 revision in v20 (earlier handshake kept, labelled)"
    (ROOT / "docs/aafs_verification.json").write_text(json.dumps(cur["aafs"], indent=2, ensure_ascii=False) + "\n")
# ---- RL book verification record
facts = json.loads((ROOT / "docs/rlbook_facts.json").read_text()); meta = json.loads((ROOT / "docs/rlbook_repo_meta.json").read_text())
def host(u):
    from urllib.parse import urlsplit
    h = (urlsplit(u).hostname or "").lower(); return h[4:] if h.startswith("www.") else h
def cls(r):
    st = r["status"]
    if st.startswith("2"): return "ok"
    if st in ("404", "410"): return "dead"
    if st == "000": return "https_unreachable"
    if st in ("401", "403", "406", "429", "999"): return "bot_blocked"
    return "other"
rows = list(csv.DictReader(open(ROOT / "docs/rlbook_linkcheck.csv")))
for r in rows: r["cls"] = cls(r)
statuses = {}
for r in rows: statuses[r["status"]] = statuses.get(r["status"], 0) + 1
CL = ("ok", "dead", "https_unreachable", "bot_blocked", "other"); cnt = {c: sum(r["cls"] == c for r in rows) for c in CL}
def by(kind, c=None): return [r for r in rows if r["kind"] == kind and (c is None or r["cls"] == c)]
confirmed = {c["url"] for c in X.SPOT_CHECKS if c["second_network"] == "404"}
slim = {k: v for k, v in facts.items() if k not in ("runs",)}
cur["rlbook"] = dict(
    source=X.SRC, checkedOn=X.CHECKED_ON, url=meta["url"], repo=meta, measured=slim,
    standalone_runs={k: dict(exit=v.get("exit"), syntax=v["syntax"], error=v.get("error", "")) for k, v in facts["runs"].items()},
    linkcheck=dict(total_unique_links=len(rows), repo_outbound=len(by("repo-outbound")), atlas_v20_links=len(by("atlas-v20")), by_status=dict(sorted(statuses.items())), ok=cnt["ok"], dead_404=cnt["dead"],
                   bot_blocked_unverified=cnt["bot_blocked"], https_unreachable_from_box=cnt["https_unreachable"], other=cnt["other"],
                   method="URLs were extracted from every Markdown, TeX, Python and HTML file in the clone (the book cites papers by reference, not by URL, so the outbound set is small) and from every v20 lesson resource. Plain http:// links were checked through their https:// upgrade because the review box's egress proxy returns HTTP 500 for plain-http requests. 403 is bot blocking and unverified; 000 means the check failed from the box and is not proof the page is gone; 404 counts as dead only when a second network (the WebFetch tool) also returned 404.",
                   spot_checks=list(X.SPOT_CHECKS), dead_confirmed_on_two_networks=sorted(confirmed),
                   dead=[dict(url=r["url"], status=r["status"], kind=r["kind"], first_file=r["first_file"], confirmed_second_network=r["url"] in confirmed) for r in rows if r["cls"] == "dead"],
                   blocked=[dict(url=r["url"], status=r["status"], kind=r["kind"]) for r in rows if r["cls"] == "bot_blocked"],
                   https_unreachable=[dict(url=r["url"], kind=r["kind"]) for r in rows if r["cls"] == "https_unreachable"],
                   other_status=[dict(url=r["url"], status=r["status"], kind=r["kind"]) for r in rows if r["cls"] == "other"]),
    gapMap=[dict(book=a, atlasBefore=b, status=c, lessons=d, action=e) for a, b, c, d, e in X.MAP],
    extrapolation=[dict(topic=a, status=b, lessons=c, note=d) for a, b, c, d in X.EXTRAP],
    soundVsBug=[dict(verdict=a, item=b, evidence=c) for a, b, c in X.DATED_SOUND],
    bestPartsForLearner=[dict(part=a, why=b) for a, b in X.BEST5],
    mcpFix=dict(lesson="g-mcp", revision="2026-07-28", changes=mcp_log, verification_errors=mcp_errs, consistent_with="g-wire",
                other_lessons_relabelled=sorted(OLDREV), method="mcpfix20.verify(): every string in g-mcp that mentions initialize or notifications/initialized must sit in a unit that names an earlier revision; the example must show per-request _meta; the diagram must show server/discover and the earlier-revision note; the old 'initialize must come first' quiz item must be gone."),
    method_limits="Gap-map mention counts are keyword hits across lesson JSON (resources included); they show where a topic is named, not how well it is taught. Behaviour checks use 3 to 5 seeds on toys; they show that a defect exists, not how often it matters in real training.",
    openGaps=[a for a, _, c, _, _ in X.MAP if c in ("open", "partial")] + [a for a, b, _, _ in X.EXTRAP if b in ("partial", "open")],
)
(ROOT / "docs/rlbook_verification.json").write_text(json.dumps(cur["rlbook"], indent=2, ensure_ascii=False) + "\n")
# ---- validation (v9-v13 lesson bar + integrity)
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
    e(not any(w in blob for w in ("gemini", "vertex", "google ai studio", "ollama", "openrouter", "kimi", "minimax", "fugu")), sid, "forbidden provider named")
    e(len({q["answer"] for q in s["quiz"]}) > 1, sid, "quiz answers all in one position")
for sid, r in ATT:
    e(r.get("level") and len(r["why"]) > 60 and r["url"].startswith("https://"), sid, "attached resource"); e(len({x["url"] for x in ALL[sid]["resources"]}) == len(ALL[sid]["resources"]), sid, "dup after attach")
for er in mcp_errs: errs.append(("g-mcp", er))
for sid in ("g-mcp",):
    s = ALL[sid]; e(len(s["quiz"]) >= 3 and all(q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz"); e(all(len(r["why"]) > 60 for r in s["resources"]), sid, "res why")
    for t in s["topics"]: e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
e(len({i["url"] for i in LB["items"]}) == len(LB["items"]), "library", "dup url"); e(lib["url"].startswith("https://") and len(lib["note"]) > 60 and all(l in ALL for l in lib["lessons"]), "library", "rlbook item")
e(len({g["term"].lower() for g in cur["glossary"]}) == len(cur["glossary"]), "glossary", "dups")
e(cur["rlbook"]["linkcheck"]["total_unique_links"] > 25 and cur["rlbook"]["linkcheck"]["ok"] > 20, "rlbook", "link rows")
e(len(cur["rlbook"]["gapMap"]) == len(X.MAP) and len(X.NEW_IDS) == 8, "rlbook", "counts")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "20.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False)); (ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]; NS = [ALL[i] for i in NEW]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="20.0.0", subjects=len(S), lessons=len(S), paths=len(cur["paths"]), glossary=len(cur["glossary"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code), code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    library_items=len(LB["items"]), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v20_new_lessons=len(NEW), v20_new_levels=len(X.LEVELS), v20_new_quiz=sum(len(s["quiz"]) for s in NS), v20_new_glossary=len(X.GLOSSARY), v20_lesson_resources_added=len(added),
    v20_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v20_reverse_links=sum(len(v) for v in X.REVERSE.values()), v20_rlbook_links_checked=len(rows), v20_rlbook_links_ok=cnt["ok"], v20_rlbook_links_dead_404=cnt["dead"],
    v20_gmcp_rewritten=True, v20_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith("v20") and k != "v20_source" or k in ("version", "lessons", "quiz", "library_items", "glossary", "paths")}, indent=1))
print("attached", len(added), "skipped (already cited)", skipped)
