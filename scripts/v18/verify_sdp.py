#!/usr/bin/env python3
"""Reads a local clone of donnemartin/system-design-primer and writes docs/sdp_facts.json (facts measured from the files).
Usage: verify_sdp.py <clone dir> <out json>. Deterministic for a given commit."""
import json, os, re, sqlite3, subprocess, sys, tempfile, zipfile, collections
clone, out = sys.argv[1], sys.argv[2]
rd = open(os.path.join(clone, "README.md"), encoding="utf-8").read()
git = lambda *a: subprocess.run(["git", "-C", clone, *a], capture_output=True, text=True).stdout.strip()
TERMS = ["kubernetes", "docker", "container", "serverless", "lambda", "grpc", "kafka", "raft", "paxos", "consistent hashing", "crdt", "vector", "machine learning", "llm",
         "rate limit", "circuit breaker", "idempotent", "idempotency", "saga", "service mesh", "opentelemetry", "observability", "load shedding", "back pressure", "azure", "aws",
         "websocket", "graphql", "quic", "tls", "oauth", "multi-tenant", "microservice", "memcached", "redis", "cassandra", "mongo", "mapreduce"]
counts = {t: len(re.findall(re.escape(t), rd, re.I)) for t in TERMS}
sec = rd[rd.index("### Company architectures"):rd.index("### Company engineering blogs")]
years = collections.Counter(re.findall(r"highscalability\.com/blog/(\d{4})/", sec))
anki = {}
for f in sorted(os.listdir(os.path.join(clone, "resources/flash_cards"))):
    p = os.path.join(clone, "resources/flash_cards", f); d = tempfile.mkdtemp(); zipfile.ZipFile(p).extractall(d)
    db = [x for x in os.listdir(d) if x.startswith("collection")][0]
    anki[f] = dict(bytes=os.path.getsize(p), notes=sqlite3.connect(os.path.join(d, db)).execute("select count(*) from notes").fetchone()[0])
sols = {k: sorted(os.listdir(os.path.join(clone, "solutions", k))) for k in ("system_design", "object_oriented_design")}
heads = re.findall(r"^(#{2,3}) (.+)$", rd, re.M)
facts = dict(
    clone_head=git("rev-parse", "HEAD"), clone_head_date=git("log", "-1", "--format=%cI"), clone_head_subject=git("log", "-1", "--format=%s"),
    readme_lines=rd.count("\n") + 1, readme_http_links=len(re.findall(r"\]\((http://[^)\s]+)\)", rd)), readme_https_links=len(re.findall(r"\]\((https://[^)\s]+)\)", rd)),
    readme_term_mentions=counts, company_architecture_highscalability_years=dict(sorted(years.items())),
    company_architecture_dated_links=sum(years.values()), anki_decks=anki, solutions=sols, system_design_solutions=len([x for x in sols["system_design"] if x != "template"]),
    oo_solutions=len(sols["object_oriented_design"]),
    license_head=open(os.path.join(clone, "LICENSE.txt"), encoding="utf-8").read()[:400] if os.path.exists(os.path.join(clone, "LICENSE.txt")) else None,
    security_section_self_assessment=next((l.strip() for l in rd.splitlines() if "could use some updates" in l), None),
    under_development=[l.strip() for l in rd[rd.index("## Under development"):].splitlines()[:12] if l.strip().startswith(("*", "-"))],
    commits_since_2026=int(git("rev-list", "--count", "--since=2026-01-01", "HEAD")), commits_since_2025=int(git("rev-list", "--count", "--since=2025-01-01", "HEAD")),
    shallow_clone_note="clone depth 50: commit counts are lower bounds beyond the window",
    toc_sections=[h for lv, h in heads if lv == "##"],
)
json.dump(facts, open(out, "w"), indent=1, ensure_ascii=False); print(json.dumps({k: facts[k] for k in ("clone_head", "readme_lines", "anki_decks", "system_design_solutions", "oo_solutions", "commits_since_2026", "security_section_self_assessment", "under_development")}, indent=1))
