"""Run lesson snippets that need third-party packages in their own venvs; writes docs/thirdparty_snippets.json."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
cur = json.loads((ROOT / "data/curriculum.json").read_text())
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
VENVS = {"g-pydanticai": "/workspace/jobs/atlas-v21/pai-venv", "g-maf": "/workspace/jobs/atlas-v21/maf-venv", "m-transformer": "/workspace/atlas-ml-venv", "m-pytorch": "/workspace/atlas-ml-venv"}
env = dict(os.environ, PYDANTIC_AI_NO_BANNER="1", NO_VERSION_CHECK="1")
res = {}
for sid, venv in VENVS.items():
    py = f"{venv}/bin/python"
    if not os.path.exists(py): res[sid] = dict(status="venv missing", venv=venv); continue
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f: f.write(ALL[sid]["lesson"]["code"]); fn = f.name
    p = subprocess.run([py, fn], capture_output=True, text=True, timeout=600, env=env)
    res[sid] = dict(exit=p.returncode, venv=venv, stdout_tail=p.stdout.strip().splitlines()[-6:], stderr_tail=p.stderr.strip().splitlines()[-3:] if p.returncode else [])
    os.unlink(fn)
(ROOT / "docs/thirdparty_snippets.json").write_text(json.dumps(res, indent=1))
print(json.dumps({k: v.get("exit", v.get("status")) for k, v in res.items()}))
sys.exit(1 if any(v.get("exit") != 0 for v in res.values()) else 0)
