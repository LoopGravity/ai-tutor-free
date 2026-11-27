#!/usr/bin/env python3
"""v20: reads a local clone of dipeshgautam2012/rl-book-project and writes docs/rlbook_facts.json: facts MEASURED from the files, plus the three behaviour checks.
Usage: verify_rlbook.py <clone dir> <docs dir> [venv python for stand-alone runs]. Deterministic for a given commit (stand-alone runs use fixed seeds inside the listings or are marked as fragments)."""
import json, os, re, subprocess, sys, pathlib, shutil, tempfile
clone, docs = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); py = sys.argv[3] if len(sys.argv) > 3 else sys.executable
git = lambda *a: subprocess.run(["git", "-C", str(clone), *a], capture_output=True, text=True).stdout.strip()
read = lambda p: p.read_text(encoding="utf-8", errors="ignore")
mds = sorted((clone / "md").rglob("*.md")); code = sorted((clone / "code").rglob("*.py"))
words = sum(len(read(p).split()) for p in mds if p.name not in ("main.md",))
# syntax check and stand-alone runs of every code file (in a scratch copy; 60 s limit; CartPole DQN is run separately because it trains for minutes)
tmp = pathlib.Path(tempfile.mkdtemp()); shutil.copytree(clone / "code", tmp / "code"); stub = tmp / "stub"; stub.mkdir()
(stub / "matplotlib.py").write_text("class _A:\n    def __getattr__(s,n): return lambda *a,**k: _A()\n    def __iter__(s): return iter([_A(),_A()])\nplt=_A()\nimport sys; sys.modules['matplotlib.pyplot']=plt\n")
runs = {}
for p in code:
    rel = str(p.relative_to(clone)); src = read(p)
    try: compile(src, rel, "exec"); syn = "ok"
    except SyntaxError as e: syn = f"SyntaxError line {e.lineno}: {e.msg}"
    row = dict(lines=src.count("\n") + 1, syntax=syn, question_marks_in_code_lines=sum(1 for l in src.splitlines() if "?" in l and not l.lstrip().startswith("#")))
    if syn == "ok" and "cartpole_dqn" not in rel:
        try:
            r = subprocess.run([py, str(tmp / rel)], capture_output=True, text=True, timeout=60, cwd=tmp, env=dict(os.environ, PYTHONPATH=str(stub)))
            row.update(exit=r.returncode, error=(r.stderr.strip().splitlines() or [""])[-1][:120], prints=bool(r.stdout.strip()))
        except subprocess.TimeoutExpired: row.update(exit="timeout")
    runs[rel] = row
shutil.rmtree(tmp, ignore_errors=True)
mdtxt = "\n".join(read(p) for p in mds)
prose = re.sub(r"```.*?```", "", mdtxt, flags=re.S)
facts = dict(
    clone_head=git("rev-parse", "HEAD"), clone_head_date=git("log", "-1", "--format=%cI"), clone_head_subject=git("log", "-1", "--format=%s"),
    commits_in_clone=int(git("rev-list", "--count", "HEAD")), first_commit_date=git("log", "--reverse", "--format=%cI").splitlines()[0],
    top_level=sorted(os.listdir(clone)), license_file_present=any((clone / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")),
    code_files=len(code), code_lines=sum(r["lines"] for r in runs.values()), md_files=len(mds), words_in_md_chapters_and_appendices=words,
    chapters=sorted(p.name for p in (clone / "md/chapters").glob("*.md")), appendices=sorted(p.name for p in (clone / "md/appendix").glob("*.md")),
    pdf_bytes=(clone / "tex/main.pdf").stat().st_size if (clone / "tex/main.pdf").exists() else None,
    syntax_errors={k: v["syntax"] for k, v in runs.items() if v["syntax"] != "ok"},
    standalone_nonzero_exit=sorted(k for k, v in runs.items() if v.get("exit") not in (0, None)),
    files_with_question_mark_symbol_loss=sorted(k for k, v in runs.items() if v["question_marks_in_code_lines"]),
    empty_parentheses_in_markdown_prose=len(re.findall(r" \(\)", prose)),
    mentions=dict(gymnasium=len(re.findall(r"gymnasium", mdtxt, re.I)), gym_import=len(re.findall(r"import gym\b", mdtxt)), dpo=len(re.findall(r"\bDPO\b", mdtxt)), gae=len(re.findall(r"\bGAE\b|generalized advantage", mdtxt, re.I)),
                  bandit=len(re.findall(r"bandit", mdtxt, re.I)), dyna=len(re.findall(r"Dyna\b", mdtxt)), gemini=len(re.findall(r"gemini", mdtxt, re.I))),
    runs=runs)
for name in ("rlbook_check_mc_dp_kl", "rlbook_check_behaviour", "rlbook_check_kl_sweep"): facts[name] = json.loads((docs / f"{name}.json").read_text())
(docs / "rlbook_facts.json").write_text(json.dumps(facts, indent=1, ensure_ascii=False) + "\n"); print(json.dumps({k: v for k, v in facts.items() if k not in ("runs", "rlbook_check_mc_dp_kl", "rlbook_check_behaviour", "rlbook_check_kl_sweep")}, indent=1)[:3500])
