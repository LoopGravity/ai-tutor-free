#!/usr/bin/env python3
"""v19 build: Agentic AI from Scratch review (Ramakm/agentic-ai-from-scratch).
Adds agentic level L6 with seven lessons (scripts/v19/g19a.py, g19b.py), attaches the repository and verified sources to matching lessons,
adds the repository to the Library, an untimed path, glossary terms, reverse links and docs/aafs_verification.json.
Applies on top of the committed v18 data and replaces its own content wholesale, so re-running is idempotent."""
import csv, io, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v19"))
import extras19 as X, g19a, g19b
NEW = {s["id"]: s for m in (g19a, g19b) for s in m.S}
assert sorted(NEW) == sorted(X.NEW_IDS), set(NEW) ^ set(X.NEW_IDS)
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}
    s["lesson"]["related"] = list(X.RELATED[s["id"]]); return s
track = next(t for t in cur["tracks"] if t["id"] == "agentic")
track["levels"] = [l for l in track["levels"] if l["id"] != X.LEVEL[0]]
track["levels"].append(dict(id=X.LEVEL[0], name=X.LEVEL[1], subjects=[clean(NEW[i]) for i in X.LEVEL[2]]))
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
# reverse links + attached resources (strip own previous additions first)
for s in ALL.values():
    if s["id"] in NEW: continue
    rel = s["lesson"].get("related")
    if rel is not None or s["id"] in X.REVERSE:
        rel = [r for r in (rel or []) if r not in NEW]
        s["lesson"]["related"] = rel + list(X.REVERSE.get(s["id"], []))
V19_RES = {(sid, r["url"]) for sid, r in X.AAFS_ATTACH.items()} | {(sid, r["url"]) for sid, rs in X.SRC_ATTACH.items() for r in rs}
for sid, url in V19_RES: ALL[sid]["resources"] = [r for r in ALL[sid]["resources"] if r["url"] != url]
added = []
for sid, r in X.AAFS_ATTACH.items(): ALL[sid]["resources"].append(dict(r)); added.append((sid, r["title"]))
for sid, rs in X.SRC_ATTACH.items():
    for r in rs: ALL[sid]["resources"].append(dict(r)); added.append((sid, r["title"]))
# library, glossary, path
KEYS = ("group", "title", "by", "url", "kind", "cost", "note", "lessons", "postLabel", "labelNote", "badge")
LB = cur["library"]; lib = dict(X.LIB)
if not lib["badge"]: lib.pop("badge")
LB["items"] = [i for i in LB["items"] if i["url"] != X.LIB["url"]] + [lib]
cur["library"] = LB
gl = {t.lower() for t, _ in X.GLOSSARY}
cur["glossary"] = [g for g in cur["glossary"] if g["term"].lower() not in gl] + [dict(term=t, **{"def": d}) for t, d in X.GLOSSARY]
cur["glossary"].sort(key=lambda g: g["term"].lower())
TR = {s["id"]: t["id"] for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]}; TR.update({s["id"]: "shared" for s in cur["shared_core"]["subjects"]})
path = dict(X.PATH); path["steps"] = [[TR[sid], sid, label] for sid, label in X.PATH["steps"]]
cur["paths"] = [p for p in cur["paths"] if p["id"] != path["id"]] + [path]
# ---- AAFS verification record
facts = json.loads((ROOT / "docs/aafs_facts.json").read_text()); meta = json.loads((ROOT / "docs/aafs_repo_meta.json").read_text())
import csv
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
rows = list(csv.DictReader(open(ROOT / "docs/aafs_linkcheck.csv")))
for r in rows:
    r["cls"] = cls(r); r["moved"] = "1" if r["cls"] != "https_unreachable" and r["final_url"] and host(r["url"]) != host(r["final_url"]) else "0"
statuses = {}
for r in rows: statuses[r["status"]] = statuses.get(r["status"], 0) + 1
CL = ("ok", "dead", "https_unreachable", "bot_blocked", "other"); cnt = {c: sum(r["cls"] == c for r in rows) for c in CL}
moved = sum(r["moved"] == "1" for r in rows)
def mapped(rx):
    return sorted(i for i, s in ALL.items() if re.search(rx, json.dumps(s, ensure_ascii=False), re.I))
confirmed = {c["url"] for c in X.SPOT_CHECKS if c["second_network"] == "404"}
cur["aafs"] = dict(
    source=X.SRC, checkedOn=X.CHECKED_ON, url=X.AAFS_URL, repo=meta, measured=facts,
    linkcheck=dict(total_unique_links=len(rows), by_status=dict(sorted(statuses.items())), ok=cnt["ok"], dead_404=cnt["dead"], bot_blocked_unverified=cnt["bot_blocked"],
                   https_unreachable_from_box=cnt["https_unreachable"], other=cnt["other"], moved_to_other_host=moved, unique_http_urls=sum(r["scheme"] == "http" for r in rows),
                   method="Links were extracted from every Markdown file in the clone. Plain http:// links were checked through their https:// upgrade because the review box's egress proxy returns HTTP 500 for plain-http requests; the original scheme stays in docs/aafs_linkcheck.csv. 401/403/406/429 count as bot-blocked, not dead; status 000 means the https check failed from the review box (non-standard port, TLS or proxy) and is NOT proof of rot. A 404 counts as dead only when confirmed on a second network (spot_checks); the fetch tool used for the second network cannot fetch non-standard ports.",
                   spot_checks=list(X.SPOT_CHECKS), dead_confirmed_on_two_networks=sorted(confirmed),
                   dead=[dict(url=r["url"], status=r["status"], title=r["title"], first_file=r["first_file"], confirmed_second_network=r["url"] in confirmed) for r in rows if r["cls"] == "dead"],
                   blocked=[dict(url=r["url"], status=r["status"], title=r["title"]) for r in rows if r["cls"] == "bot_blocked"],
                   https_unreachable=[dict(url=r["url"], title=r["title"]) for r in rows if r["cls"] == "https_unreachable"]),
    gapMap=[dict(aafs=a, atlasBefore=b, status=c, lessons=d, action=e) for a, b, c, d, e in X.MAP],
    extrapolation=[dict(topic=a, status=b, lessons=c, note=d) for a, b, c, d in X.EXTRAP],
    datedVsSound=[dict(verdict=a, item=b, evidence=c) for a, b, c in X.DATED_SOUND],
    bestSectionsForAgentBuilder=[dict(section=a, why=b) for a, b in X.BEST5],
    method_limits="Gap-map mention counts are keyword hits across lesson JSON (resources included); they show where a topic is named, not how well it is taught.",
    openGaps=[a for a, _, c, _, _ in X.MAP if c in ("open", "partial")] + [a for a, b, _, _ in X.EXTRAP if b in ("partial", "open")],
)
(ROOT / "docs/aafs_verification.json").write_text(json.dumps(cur["aafs"], indent=2, ensure_ascii=False) + "\n")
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
    if "case" in L:
        c = L["case"]; k = len(re.findall(r"[.!?](\s|$)", c["summary"])); e(c["url"].startswith("https://") and 2 <= k <= 5, sid, f"case sentences {k}")
    else: e(L["enterprise"].startswith("Illustrative scenario"), sid, "illustrative")
    e(len(s["quiz"]) >= 3 and all(q.get("why") and q["answer"] in range(len(q["choices"])) for q in s["quiz"]), sid, "quiz")
    e(len(s["resources"]) >= 3 and all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    for t in s["topics"]:
        e(60 <= W(t["explainer"]) <= 150, sid, f"topic words {t['id']} {W(t['explainer'])}"); e(sum(1 for x in t["subtopics"] if x.get("text")) >= 2, sid, "subs " + t["id"])
    blob = json.dumps(s, ensure_ascii=False).lower()
    e(not any(w in blob for w in ("gemini", "vertex", "google ai studio", "ollama", "openrouter", "kimi", "minimax", "fugu")), sid, "forbidden provider named")
for sid, rs in list(X.SRC_ATTACH.items()) + [(k, [v]) for k, v in X.AAFS_ATTACH.items()]:
    e(all(r.get("level") and len(r["why"]) > 60 and r["url"].startswith("https://") for r in rs), sid, "attached resource")
    e(len({r["url"] for r in ALL[sid]["resources"]}) == len(ALL[sid]["resources"]), sid, "dup after attach")
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
e(len({i["url"] for i in LB["items"]}) == len(LB["items"]), "library", "dup url"); e(lib["url"].startswith("https://") and len(lib["note"]) > 60 and lib["lessons"] and all(l in ALL for l in lib["lessons"]), "library", "aafs item")
e(len({g["term"].lower() for g in cur["glossary"]}) == len(cur["glossary"]), "glossary", "dups")
e(cur["aafs"]["linkcheck"]["total_unique_links"] > 200 and cur["aafs"]["linkcheck"]["ok"] > 100, "aafs", "link rows")
e(len(cur["aafs"]["gapMap"]) == len(X.MAP) and len(X.NEW_IDS) == 7 and len(confirmed) == 6, "aafs", "counts")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "19.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False)); (ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]; NS = [ALL[i] for i in NEW]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="19.0.0", subjects=len(S), lessons=len(S), paths=len(cur["paths"]), glossary=len(cur["glossary"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code), code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    library_items=len(LB["items"]), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v19_new_lessons=len(NEW), v19_new_quiz=sum(len(s["quiz"]) for s in NS), v19_new_glossary=len(X.GLOSSARY), v19_lesson_resources_added=len(added),
    v19_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v19_reverse_links=sum(len(v) for v in X.REVERSE.values()), v19_aafs_links_checked=len(rows), v19_aafs_links_ok=cnt["ok"], v19_aafs_links_dead_404=cnt["dead"], v19_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith("v19") or k in ("version", "lessons", "quiz", "library_items", "glossary", "paths")}, indent=1))
