#!/usr/bin/env python3
"""v14 build: adds the practitioner 'Library' (Videos / Repos / Guides / Books) from Ansh Bhatnagar's roadmap post
(scripts/v14/extras14.py), rendered on the #/free page, and attaches the best items as annotated resources on matching
lessons. Applies on top of the committed v13 data (it does not re-run older builds). The library block is replaced
wholesale and resources are added only when the lesson does not already carry that URL, so re-running is idempotent."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "scripts/v14")); sys.path.insert(0, str(ROOT / "scripts/v10"))
import extras14 as X
cur = json.loads((ROOT / "data/curriculum.json").read_text()); concepts = json.loads((ROOT / "data/concepts.json").read_text())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
KEYS = ("group", "title", "by", "url", "kind", "cost", "note", "lessons", "postLabel", "labelNote")
items = [dict(zip(KEYS, t)) for t in X.LIB]
for it in items: it["lessons"] = list(it["lessons"])
cur["library"] = dict(intro=X.INTRO, groups=list(X.GROUPS), source=X.SRC, items=items,
                      deduped=[dict(title=t, url=u, reason=r) for t, u, r in X.DEDUPED],
                      dropped=[dict(title=t, url=u, reason=r) for t, u, r in X.DROPPED], notVisible=X.NOT_VISIBLE)
added = []
for sid, rs in X.EXISTING_ADD.items():
    s = ALL[sid]; have = {r["url"] for r in s["resources"]}
    for r in rs:
        if r["url"] not in have: s["resources"].append(dict(r)); have.add(r["url"]); added.append((sid, r["title"]))
errs = []; e = lambda c, w, m: c or errs.append((w, m))
COST = {"Free", "Paid", "Free (PDF); print is paid", "Free (code); book is paid", "Free (summaries); book is paid"}
e(len({i["url"] for i in items}) == len(items), "library", "duplicate url")
for i in items:
    e(i["group"] in X.GROUPS, i["title"], "group"); e(i["url"].startswith("https://"), i["title"], "https")
    e(i["cost"] in COST, i["title"], "cost " + i["cost"]); e(len(i["note"]) > 60, i["title"], "note length")
    e(i["lessons"] and all(l in ALL for l in i["lessons"]), i["title"], "lessons")
    e(bool(i["postLabel"]), i["title"], "postLabel")
for sid in X.EXISTING_ADD:
    s = ALL[sid]
    e(all(r.get("level") and len(r.get("why", "")) > 60 and r["url"].startswith("https://") for r in s["resources"]), sid, "resources")
    e(len({r["url"] for r in s["resources"]}) == len(s["resources"]), sid, "dup resource")
    e(all(r["url"] in {i["url"] for i in items} for r in X.EXISTING_ADD[sid]), sid, "added resource not in library")
for x in errs: print("FAIL", x)
if errs and "--force" not in sys.argv: sys.exit(1)
cur["meta"]["version"] = "14.0.0"
(ROOT / "data/curriculum.json").write_text(json.dumps(cur, indent=2, ensure_ascii=False))
(ROOT / "data/concepts.json").write_text(json.dumps(concepts, indent=2, ensure_ascii=False))
for t in cur["tracks"]: (ROOT / f"data/_{t['id']}.json").write_text(json.dumps(t, indent=2, ensure_ascii=False))
h = (ROOT / "index.html").read_text(); emb = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
for tag, obj in (("curriculum-data", cur), ("concepts-data", concepts)):
    assert f'<script id="{tag}"' in h, tag
    h = re.sub(rf'(<script id="{tag}" type="application/json">).*?(</script>)', lambda m: m.group(1) + "\n" + emb(obj) + "\n" + m.group(2), h, flags=re.S)
(ROOT / "index.html").write_text(h)
def W(s): return len(json.dumps(s, ensure_ascii=False).split()) if not isinstance(s, str) else len(s.split())
S = list(ALL.values()); EA = [(sid, r["url"]) for sid, rs in X.EXISTING_ADD.items() for r in rs]
stats = json.loads((ROOT / "docs/stats.json").read_text())
stats.update(version="14.0.0", resources=sum(len(s["resources"]) for s in S), annotated_resources=len({r["url"] for s in S for r in s["resources"]}),
    words=W(cur), words_with_concepts=W(cur) + W(concepts), library_items=len(items),
    library_by_group={g: sum(1 for i in items if i["group"] == g) for g in X.GROUPS},
    library_free=sum(1 for i in items if not i["cost"].startswith("Paid")), library_paid=sum(1 for i in items if i["cost"].startswith("Paid")),
    v14_library_items=len(items), v14_lesson_resources=len(EA), v14_lessons_touched=len(X.EXISTING_ADD),
    v14_label_mismatches=sum(1 for i in items if i["labelNote"]), v14_deduped=len(X.DEDUPED), v14_dropped=len(X.DROPPED), v14_source=X.SRC)
(ROOT / "docs/stats.json").write_text(json.dumps(stats, indent=2)); print(json.dumps({k: v for k, v in stats.items() if k.startswith(("v14", "library", "resources", "annotated", "version"))}))
print("newly added this run:", len(added))
