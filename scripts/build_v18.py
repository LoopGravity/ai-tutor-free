#!/usr/bin/env python3
"""v18 build: System Design Primer review (donnemartin/system-design-primer).
Adds sysdesign level L6 with six lessons (scripts/v18/sd18a.py, sd18b.py), attaches the primer and verified sources to matching lessons,
adds the primer to the Library, an untimed path, glossary terms, reverse links, docs/anki_system_design.csv and docs/sdp_verification.json.
Applies on top of the committed v17 data and replaces its own content wholesale, so re-running is idempotent."""
import csv, io, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v18"))
import extras18 as X, sd18a, sd18b
NEW = {s["id"]: s for m in (sd18a, sd18b) for s in m.S}
assert sorted(NEW) == sorted(X.NEW_IDS), set(NEW) ^ set(X.NEW_IDS)
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
def clean(s):
    s = json.loads(json.dumps(s)); s["lesson"] = {k: v for k, v in s["lesson"].items() if v is not None}
    s["lesson"]["related"] = list(X.RELATED[s["id"]]); return s
track = next(t for t in cur["tracks"] if t["id"] == "sysdesign")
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
V18_RES = {(sid, r["url"]) for sid, r in X.PRIMER_ATTACH.items()} | {(sid, r["url"]) for sid, rs in X.SRC_ATTACH.items() for r in rs}
for sid, url in V18_RES: ALL[sid]["resources"] = [r for r in ALL[sid]["resources"] if r["url"] != url]
added = []
for sid, r in X.PRIMER_ATTACH.items(): ALL[sid]["resources"].append(dict(r)); added.append((sid, r["title"]))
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
# ---- primer verification record
import statistics
facts = json.loads((ROOT / "docs/sdp_facts.json").read_text()); meta = json.loads((ROOT / "docs/sdp_repo_meta.json").read_text())
lc = sd18b.lc(); rows = lc["rows"]
def kindsum(k):
    rs = [r for r in rows if r["kind"] == k]
    return dict(links=len(rs), **{c: sum(r["cls"] == c for r in rs) for c in ("ok", "dead", "https_unreachable", "bot_blocked", "login_wall", "other")}, moved_to_other_host=sum(r["moved"] == "1" for r in rs))
kinds = sorted({r["kind"] for r in rows})
def mapped(rx):
    return sorted(i for i, s in ALL.items() if re.search(rx, json.dumps(s, ensure_ascii=False), re.I))
cur["sdp"] = dict(
    source=X.SRC, checkedOn=X.CHECKED_ON, url=X.PRIMER_URL, repo=meta, measured=facts,
    linkcheck=dict(total_unique_links=lc["n"], by_status=dict(sorted(lc["statuses"].items())), ok=lc["ok"], dead_404=lc["dead"], bot_blocked_unverified=lc["bot_blocked"], login_wall=lc["login_wall"],
                   https_unreachable_from_box=lc["https_unreachable"], other=lc["other"], moved_to_other_host=lc["moved"], unique_http_urls=lc["http"], readme_http_link_occurrences=facts["readme_http_links"],
                   by_kind={k: kindsum(k) for k in kinds},
                   method="Plain http:// links were checked through their https:// upgrade because the review box's egress proxy returns HTTP 500 for every plain-http request (example.com included); the original scheme stays in docs/sdp_linkcheck.csv. 401/403/406/429 count as bot-blocked, not dead; status 000 means the https check failed from the review box (TLS, certificate or proxy) and is NOT proof of rot, see spot_checks.",
                   spot_checks=list(X.SPOT_CHECKS),
                   dead=[dict(url=r["url"], status=r["status"], kind=r["kind"], section=r["section"], title=r["title"]) for r in rows if r["cls"] == "dead"],
                   moved=[dict(url=r["url"], final_url=r["final_url"], status=r["status"], kind=r["kind"], title=r["title"]) for r in rows if r["moved"] == "1"],
                   blocked=[dict(url=r["url"], status=r["status"], kind=r["kind"], title=r["title"]) for r in rows if r["cls"] == "bot_blocked"],
                   https_unreachable=[dict(url=r["url"], kind=r["kind"], title=r["title"]) for r in rows if r["cls"] == "https_unreachable"]),
    gapMap=[dict(primer=a, atlasBefore=b, status=c, lessons=d, action=e) for a, b, c, d, e in X.MAP],
    extrapolation=[dict(topic=a, status=b, lessons=c, note=d) for a, b, c, d in X.EXTRAP],
    datedVsSound=[dict(verdict=a, item=b, evidence=c) for a, b, c in X.DATED_SOUND],
    bestSectionsForAzureArchitect=[dict(section=a, why=b) for a, b in X.BEST5],
    openGaps=[a for a, _, c, _, _ in X.MAP if c == "open"] + [a for a, b, _, _ in X.EXTRAP if b == "partial"],
)
(ROOT / "docs/sdp_verification.json").write_text(json.dumps(cur["sdp"], indent=2, ensure_ascii=False) + "\n")
# ---- Anki export of the System Design track's quiz
buf = io.StringIO(); w = csv.writer(buf, lineterminator="\n"); w.writerow(["Front", "Back", "Tags"]); n_anki = 0
for l in track["levels"]:
    for s in l["subjects"]:
        for q in s["quiz"]:
            front = q["q"] + "\n" + "\n".join(f"{'ABCD'[i]}) {c}" for i, c in enumerate(q["choices"]))
            w.writerow([front, f"{'ABCD'[q['answer']]}) {q['choices'][q['answer']]}\n{q['why']}", f"atlas sysdesign {s['id']}"]); n_anki += 1
(ROOT / "docs/anki_system_design.csv").write_text(buf.getvalue())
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
    e("gemini" not in blob and "vertex" not in blob and "ollama" not in blob and "openrouter" not in blob and "kimi" not in blob, sid, "forbidden provider named")
for sid, rs in list(X.SRC_ATTACH.items()) + [(k, [v]) for k, v in X.PRIMER_ATTACH.items()]:
    e(all(r.get("level") and len(r["why"]) > 60 and r["url"].startswith("https://") for r in rs), sid, "attached resource")
    e(len({r["url"] for r in ALL[sid]["resources"]}) == len(ALL[sid]["resources"]), sid, "dup after attach")
for p in cur["paths"]:
    for tr, sid, _ in p["steps"]: e(TR.get(sid) == tr or (tr == "capstone" and sid in cur["capstones"]), p["id"], f"step {tr}/{sid}")
e(len({i["url"] for i in LB["items"]}) == len(LB["items"]), "library", "dup url"); e(lib["url"].startswith("https://") and len(lib["note"]) > 60 and lib["lessons"] and all(l in ALL for l in lib["lessons"]), "library", "primer item")
e(len({g["term"].lower() for g in cur["glossary"]}) == len(cur["glossary"]), "glossary", "dups")
e(cur["sdp"]["linkcheck"]["total_unique_links"] > 200 and cur["sdp"]["linkcheck"]["ok"] > 100, "sdp", "link rows")
e(len(cur["sdp"]["gapMap"]) == len(X.MAP) and n_anki == sum(len(s["quiz"]) for l in track["levels"] for s in l["subjects"]), "sdp", "counts")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "18.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False)); (ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
S = list(ALL.values()); code = [s for s in S if s["lesson"].get("code")]; NS = [ALL[i] for i in NEW]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="18.0.0", subjects=len(S), lessons=len(S), paths=len(cur["paths"]), glossary=len(cur["glossary"]),
    topics=sum(len(s["topics"]) for s in S), subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]), quiz=sum(len(s["quiz"]) for s in S),
    resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}), lesson_diagrams=sum(1 for s in S if s["lesson"].get("diagram")),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), real_case_studies=sum(1 for s in S if "case" in s["lesson"]), case_sources=len({s["lesson"]["case"]["url"] for s in S if "case" in s["lesson"]}),
    illustrative_only=sum(1 for s in S if "case" not in s["lesson"]), lessons_with_code=len(code), code_by_lang={l: sum(1 for s in code if s["lesson"]["lang"] == l) for l in sorted({s["lesson"]["lang"] for s in code})},
    library_items=len(LB["items"]), subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
    v18_new_lessons=len(NEW), v18_new_quiz=sum(len(s["quiz"]) for s in NS), v18_new_glossary=len(X.GLOSSARY), v18_anki_rows=n_anki, v18_lesson_resources_added=len(added),
    v18_cross_links=sum(len(s["lesson"]["related"]) for s in NS), v18_reverse_links=sum(len(v) for v in X.REVERSE.values()), v18_primer_links_checked=lc["n"], v18_primer_links_ok=lc["ok"], v18_primer_links_dead_404=lc["dead"], v18_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith("v18") or k in ("version", "lessons", "quiz", "library_items", "glossary", "paths")}, indent=1))
