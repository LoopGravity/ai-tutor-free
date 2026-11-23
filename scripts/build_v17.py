#!/usr/bin/env python3
"""v17 build: reviews Kirisando's 24-link 'free' list (X post 2124655056309936233), adds the ones worth
adding to the Library and #/free with clean URLs only, attaches the strong ones to matching lessons,
refreshes stale AutoGen wording in g-frameworks, and writes docs/kirisando_verification.json.
Applies on top of the committed v16 data and replaces its own content wholesale, so re-running is idempotent."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/v17"))
import extras17 as X

cur = json.loads((ROOT / "data/curriculum.json").read_text())
concepts = json.loads((ROOT / "data/concepts.json").read_text())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}
ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})

KEYS = ("group", "title", "by", "url", "kind", "cost", "note", "lessons", "postLabel", "labelNote", "badge")
COST = {
    "Free", "Paid", "Paid (Coursera certificate)", "Archived (read-only)",
    "Free (PDF); print is paid", "Free (code); book is paid", "Free (summaries); book is paid",
}

# ---- remove any previous v17 Library / free / resource / framework edits (idempotent)
V17_LIB = {t[3] for t in X.LIB_NEW}
V17_FREE = {f["url"] for f in X.FREE_NEW}
V17_RES = {r["url"] for rs in X.EXISTING_ADD.values() for r in rs}
LB = cur.setdefault("library", {})
items = [i for i in LB.get("items", []) if i.get("url") not in V17_LIB]
# refresh notes on items that already existed
for i in items:
    if i["url"] in X.NOTE_UPDATES:
        i["note"] = X.NOTE_UPDATES[i["url"]]
# drop a leftover badge key from a previous v17 run on non-v17 items? leave other fields
new_items = []
for t in X.LIB_NEW:
    d = dict(zip(KEYS, t))
    d["lessons"] = list(d["lessons"])
    if not d["badge"]:
        d.pop("badge")
    if not d["labelNote"]:
        pass  # keep empty string for consistent keys with v14 items
    new_items.append(d)
LB["items"] = items + new_items
LB["addenda"] = list(X.ADDENDA)
LB["v17Source"] = X.SRC
cur["library"] = LB

free = [f for f in cur.get("freeCourses", []) if f.get("url") not in V17_FREE]
for f in free:
    if f["url"] in X.FREE_WHY_UPDATES:
        f["why"] = X.FREE_WHY_UPDATES[f["url"]]
cur["freeCourses"] = free + [dict(f) for f in X.FREE_NEW]

# resources: drop previous v17 URLs then re-add
added = []
for sid, s in ALL.items():
    s["resources"] = [r for r in s["resources"] if r.get("url") not in V17_RES]
for sid, rs in X.EXISTING_ADD.items():
    s = ALL[sid]
    have = {r["url"] for r in s["resources"]}
    for r in rs:
        if r["url"] not in have:
            s["resources"].append(dict(r))
            have.add(r["url"])
            added.append((sid, r["title"]))

# ---- g-frameworks AutoGen / Agent Framework wording
fw = ALL["g-frameworks"]
if X.FW_LESSON_OLD in fw["explainer"]:
    fw["explainer"] = fw["explainer"].replace(X.FW_LESSON_OLD, X.FW_LESSON_NEW)
t1 = next(t for t in fw["topics"] if t["id"] == "g-frameworks-t1")
if X.FW_TOPIC_OLD in t1["explainer"]:
    t1["explainer"] = t1["explainer"].replace(X.FW_TOPIC_OLD, X.FW_TOPIC_NEW)
# subtopics: always set s5 text; replace or insert s6
subs = [st for st in t1["subtopics"] if st["id"] != "g-frameworks-t1-s6"]
s5 = next(st for st in subs if st["id"] == "g-frameworks-t1-s5")
s5["text"] = X.S5_TEXT
subs.append(dict(X.S6))
t1["subtopics"] = subs

# ---- verification record
cur["kirisando"] = dict(
    source=X.SRC, post=X.POST_URL, checkedOn=X.CHECKED_ON, addenda=list(X.ADDENDA),
    dario=X.DARIO, links=list(X.LINKS), dropped=list(X.DROPPED), already=list(X.ALREADY),
    gapsFilled=list(X.GAPS_FILLED), gapsOpen=list(X.GAPS_OPEN),
)
(ROOT / "docs/kirisando_verification.json").write_text(
    json.dumps(cur["kirisando"], indent=2, ensure_ascii=False) + "\n"
)

# ---- validation
errs = []
e = lambda c, w, m: c or errs.append((w, m))
e(len({i["url"] for i in LB["items"]}) == len(LB["items"]), "library", "duplicate url")
e(len({f["url"] for f in cur["freeCourses"]}) == len(cur["freeCourses"]), "free", "duplicate url")
for i in new_items:
    e(i["group"] in LB.get("groups", ["Videos", "Repos", "Guides", "Books"]), i["title"], "group")
    e(i["url"].startswith("https://"), i["title"], "https")
    e(i["cost"] in COST, i["title"], "cost " + i["cost"])
    e(len(i["note"]) > 60, i["title"], "note length")
    e(i["lessons"] and all(l in ALL for l in i["lessons"]), i["title"], "lessons")
    e(bool(i["postLabel"]), i["title"], "postLabel")
    e(not any(n in (i["url"] + i["note"]) for n in X.AFFILIATE_NEEDLES if n != "imp.i384100.net"), i["title"], "affiliate in item")
    # disclosure may mention the affiliate host in addenda only, never as a href
    e("imp.i384100.net" not in i["url"], i["title"], "affiliate url")
for f in X.FREE_NEW:
    e(f["url"].startswith("https://"), f["title"], "https")
    e(len(f["why"]) > 60, f["title"], "why")
    e(all(l in ALL for l in f["lessons"]), f["title"], "free lessons")
    e(not any(n in f["url"] for n in X.AFFILIATE_NEEDLES), f["title"], "affiliate free url")
for sid in X.EXISTING_ADD:
    s = ALL[sid]
    e(all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    e(all(r["url"] in {i["url"] for i in LB["items"]} or r["url"] in V17_FREE for r in X.EXISTING_ADD[sid]), sid, "added resource not in library/free")
# intro MCP is in #/free but not Library — allow V17_FREE
blob = json.dumps(cur, ensure_ascii=False)
for n in ("ojrq.net", "irclickid", "irgwc="):
    e(n not in blob, "affiliate", n)
e("imp.i384100.net" in json.dumps(X.ADDENDA) or "imp.i384100.net" in json.dumps(cur["kirisando"]), "affiliate", "disclosure missing")
e(X.FW_LESSON_NEW in fw["explainer"] and X.FW_LESSON_OLD not in fw["explainer"], "g-frameworks", "lesson wording")
e(X.FW_TOPIC_NEW in t1["explainer"] and X.FW_TOPIC_OLD not in t1["explainer"], "g-frameworks", "topic wording")
tw = len(t1["explainer"].split())
e(60 <= tw <= 160, "g-frameworks", f"t1 word count {tw}")
e(s5.get("text") and X.S6["id"] in {st["id"] for st in t1["subtopics"]}, "g-frameworks", "s5/s6")
e(any(i.get("badge") == "Study only: Gemini/Vertex-specific" for i in LB["items"]), "library", "study-only badge")
e(any(i["cost"].startswith("Archived") for i in LB["items"]), "library", "autogen archived cost")
e(len(X.LINKS) == 24, "verify", "24 links")
e("unverified paraphrase" == X.DARIO["status"], "dario", "status")

for x in errs:
    print("FAIL", x)
if errs and "--force" not in sys.argv:
    sys.exit(1)

# ---- CSS (idempotent)
h = (ROOT / "index.html").read_text()
CSS = (
    "/* v17: library badges for study-only and archived items */"
    ".lib-badge{display:inline-block;font-size:.68rem;font-weight:600;padding:.1rem .45rem;border-radius:999px;"
    "margin-left:.3rem;vertical-align:middle;border:1px solid rgba(251,113,133,.55);color:var(--hot,#fb7185);"
    "background:rgba(251,113,133,.12)}"
    ".lib-badge-arch{color:#fbbf24;border-color:rgba(251,191,36,.55);background:rgba(251,191,36,.1)}"
    ".cost-archived{color:#fbbf24;border:1px solid rgba(251,191,36,.45);background:rgba(251,191,36,.1)}"
    ".library-addenda{margin:.6rem 0 0;font-size:.92rem}.library-addenda p{margin:.35rem 0}"
)
if "/* v17:" not in h:
    assert "<!-- v14 library -->" in h or "/* v14 library */" in h
    h = h.replace("/* v14 library */", "/* v14 library */\n" + CSS, 1)
    (ROOT / "index.html").write_text(h)

# ---- embed JSON + data files
cur["meta"]["version"] = "17.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]:
    (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text()
emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(
        rf'(<script id="{tag}" type="application/json">).*?(</script>)',
        lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2),
        h, flags=re.S,
    )
(ROOT / "index.html").write_text(h)

def W(s):
    return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())

S = list(ALL.values())
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(
    version="17.0.0",
    resources=sum(len(s["resources"]) for s in S),
    annotated_resources=len({r["url"] for s in S for r in s["resources"]}),
    words=W(cur), words_with_concepts=W(cur) + W(concepts),
    library_items=len(LB["items"]),
    library_by_group={g: sum(1 for i in LB["items"] if i["group"] == g) for g in LB.get("groups", [])},
    library_free=sum(1 for i in LB["items"] if not i["cost"].startswith("Paid") and not i["cost"].startswith("Archived")),
    library_paid=sum(1 for i in LB["items"] if i["cost"].startswith("Paid")),
    free_courses=len(cur["freeCourses"]),
    v17_library_added=len(new_items),
    v17_free_added=len(X.FREE_NEW),
    v17_lesson_resources=len(added),
    v17_lessons_touched=len({s for s, _ in added}),
    v17_dropped=len(X.DROPPED),
    v17_links_checked=len(X.LINKS),
    v17_source=X.SRC,
    topics=sum(len(s["topics"]) for s in S),
    subtopics=sum(len(t["subtopics"]) for s in S for t in s["topics"]),
    subtopic_explanations=sum(1 for s in S for t in s["topics"] for x in t["subtopics"] if x.get("text")),
)

(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2))
print(json.dumps({k: v for k, v in stats.items() if k.startswith(("v17", "version", "library", "free", "resources"))}, indent=2))
print("newly added resources this run:", len(added))
