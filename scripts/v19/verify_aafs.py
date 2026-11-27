#!/usr/bin/env python3
"""v19: reads a local clone of Ramakm/agentic-ai-from-scratch (+ optional test/run logs) and writes docs/aafs_facts.json (facts MEASURED from the files).
Usage: verify_aafs.py <clone dir> <out json> [tests.log] [mains.log]. Deterministic for a given commit and logs."""
import json, os, re, subprocess, sys, pathlib
clone = pathlib.Path(sys.argv[1]); out = sys.argv[2]
git = lambda *a: subprocess.run(["git", "-C", str(clone), *a], capture_output=True, text=True).stdout.strip()
read = lambda p: p.read_text(encoding="utf-8", errors="ignore")
cur = json.loads(read(clone / "curriculum.json")); phases = {}
live = planned = 0
for ph in cur["phases"]:
    rows = []
    for ls in ph["lessons"]:
        d = clone / "phases" / ph["id"] / ls["id"]; is_live = (d / "docs/en.md").exists(); live += is_live; planned += not is_live
        rows.append(is_live)
    phases[ph["id"]] = dict(total=len(rows), live=sum(rows))
lessons = sorted(clone.glob("phases/*/*/docs/en.md"))
quiz_q = []; arts = {"skill": 0, "prompt": 0, "other": 0}
for d in (p.parent.parent for p in lessons):
    q = d / "quiz.json"
    if q.exists():
        j = json.loads(read(q)); j = j if isinstance(j, list) else j.get("questions", [])
        quiz_q.append(len(j))
    for f in (d / "outputs").glob("*") if (d / "outputs").exists() else []:
        arts["skill" if f.name.startswith("skill-") else "prompt" if f.name.startswith("prompt-") else "other"] += 1
cards = json.loads(read(clone / "interviews/cards.json")); iv = sum(1 for _ in (clone / "interviews").glob("*/[0-9]*.md"))
code_files = [p for p in clone.glob("phases/*/*/code/main.py")]
def files_with(rx, glob="phases/*/*/code/main.py", flags=re.I): return sorted(str(p.relative_to(clone)) for p in clone.glob(glob) if re.search(rx, read(p), flags))
words = sum(len(read(p).split()) for p in lessons)
prov = {k: dict(code_files=len(files_with(rx)), doc_files=len(files_with(rx, "phases/*/*/docs/en.md"))) for k, rx in
        dict(ollama="ollama", openai="openai", anthropic="anthropic|claude", gemini="gemini", openrouter="openrouter", groq="groq").items()}
prov["llama3.2_mentions_in_phases"] = sum(len(re.findall("llama3.2", read(p))) for p in clone.glob("phases/**/*") if p.is_file() and p.suffix in (".py", ".md"))
mcp = sorted({m for p in clone.glob("phases/07-*/**/*.py") for m in re.findall(r'PROTOCOL_VERSION = "([^"]+)"', read(p))})
rd = read(clone / "README.md")
facts = dict(
    clone_head=git("rev-parse", "HEAD"), clone_head_date=git("log", "-1", "--format=%cI"), clone_head_subject=git("log", "-1", "--format=%s"),
    commits_in_clone=int(git("rev-list", "--count", "HEAD")), is_shallow=git("rev-parse", "--is-shallow-repository"), first_commit_date=git("log", "--reverse", "--format=%cI").splitlines()[0],
    authors={re.split(r"\s+", k.strip(), maxsplit=1)[1]: int(re.split(r"\s+", k.strip(), maxsplit=1)[0]) for k in git("shortlog", "-sn", "HEAD").splitlines()},
    curriculum_lessons_total=live + planned, lessons_live=live, lessons_planned=planned, phases=phases,
    readme_badge_lessons=(re.search(r"lessons-(\d+)-", rd) or [None, None])[1], readme_says_most_lessons_unwritten="most lessons still need writing" in rd,
    roadmap_says=(re.search(r"(\d+) of (\d+) lessons are live", read(clone / "ROADMAP.md")) or [None])[0],
    main_py_files=len(code_files), test_files=len(list(clone.glob("phases/*/*/code/test_main.py"))), quiz_files=len(quiz_q), quiz_questions=sum(quiz_q), quiz_questions_per_lesson=sorted(set(quiz_q)),
    output_artifacts=arts, lesson_doc_words=words, interview_cards=len(cards), interview_questions=iv, skills=sorted(p.parent.name for p in clone.glob("skills/*/SKILL.md")),
    providers=prov, mcp_protocol_versions_in_code=mcp,
    risky_primitives=dict(shell_true=files_with(r"shell=True"), rmtree=files_with(r"rmtree"), docker_run_flag=files_with(r"subprocess\.run\(docker_argv"), eval_or_exec=files_with(r"(?<![.\w])(eval|exec)\(")),
    ci=dict(python_matrix=re.findall(r'"(3\.\d+)"', read(clone / ".github/workflows/ci.yml")), steps=["test_lessons.py", "build.mjs --check", "node --check site js"]),
)
if len(sys.argv) > 3 and os.path.exists(sys.argv[3]):
    t = read(pathlib.Path(sys.argv[3])); facts["offline_test_run"] = dict(suites_ok=len(re.findall(r"^ok ", t, re.M)), suites_failed=re.findall(r"^FAIL  (\S+)", t, re.M),
        tests_run=sum(int(x) for x in re.findall(r"Ran (\d+) tests", t)), summary=(re.findall(r"\d+/\d+ lesson suites passed", t) or [None])[0])
if len(sys.argv) > 4 and os.path.exists(sys.argv[4]):
    rows = [l.split() for l in read(pathlib.Path(sys.argv[4])).splitlines() if re.match(r"^\d+ [\d.]+ phases/", l)]
    facts["offline_main_run"] = dict(scripts=len(rows), exit0=sum(r[0] == "0" for r in rows), nonzero=[(r[2].split("phases/")[1], int(r[0])) for r in rows if r[0] != "0"])
json.dump(facts, open(out, "w"), indent=1, ensure_ascii=False); print(json.dumps({k: facts[k] for k in ("clone_head", "lessons_live", "lessons_planned", "main_py_files", "test_files", "quiz_questions", "interview_questions", "mcp_protocol_versions_in_code", "offline_test_run", "offline_main_run") if k in facts}, indent=1))
