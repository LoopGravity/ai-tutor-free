# One-time handoff in MOCK mode: pure Python, no model, no network.
# "AgentBaton" trains a small detector to say HANDOFF_READY once (1) a substantive artifact exists,
# (2) execution gave concrete feedback, and (3) remaining work is localized repair or validation.
# This file is NOT that detector: it is a hand-written rule stand-in over a synthetic log, so you can
# practise the plumbing (logfile transfer, fresh-session prompt, cost split). PRICES ARE TOY NUMBERS.
# To go live, the "capable" and "efficient" roles would be your own Claude / Codex (OpenAI) / Grok clients.
import json, tempfile, os

LOG = [  # one record per source-model turn: index, response, actions with command / return code / output
 {"turn": 1, "response": "Explore repo", "actions": [{"command": "ls", "returncode": 0, "stdout": "app.py tests/", "stderr": ""}]},
 {"turn": 2, "response": "Write parser", "actions": [{"command": "write app.py", "returncode": 0, "stdout": "", "stderr": ""}]},
 {"turn": 3, "response": "Run tests", "actions": [{"command": "pytest -q", "returncode": 1, "stdout": "1 failed, 8 passed", "stderr": ""}]},
 {"turn": 4, "response": "Look at failure", "actions": [{"command": "pytest -q -k edge", "returncode": 1, "stdout": "off-by-one in line 41", "stderr": ""}]},
]

def ready(records):
    wrote = any("write" in a["command"] for r in records for a in r["actions"])             # sign 1: artifact exists
    feedback = any(a["command"].startswith("pytest") for r in records for a in r["actions"]) # sign 2: concrete feedback
    last = records[-1]["actions"][-1]
    localized = "line" in last["stdout"] or "assert" in last["stdout"]                       # sign 3: localized repair left
    return "HANDOFF_READY" if (wrote and feedback and localized) else "HANDOFF_NOT_READY"

def write_logfile(records, path):
    with open(path, "w") as f:
        for r in records: f.write(json.dumps(r) + "\n")                                      # .jsonl, one record per turn

def fresh_session_prompt(task, path):
    return (f"Task: {task}\nA previous model already worked on this. Its turn log is at {path} "
            "(JSON lines: turn, response, actions[command, returncode, stdout, stderr]).\n"
            "Read the FINAL records first, then continue in the current workspace.")

PRICE = {"capable": 10.0, "efficient": 1.0}      # toy $ per 1k turns-equivalents
def cost(turns_capable, turns_efficient): return (turns_capable * PRICE["capable"] + turns_efficient * PRICE["efficient"]) / 1000

h = None
for i in range(1, len(LOG) + 1):                  # check after every capable-model turn, hand off ONCE
    if ready(LOG[:i]) == "HANDOFF_READY": h = i; break
print("handoff after turn", h)
assert h == 4 and ready(LOG[:2]) == "HANDOFF_NOT_READY"
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "handoff.jsonl"); write_logfile(LOG[:h], p)
    back = [json.loads(l) for l in open(p)]
    assert back == LOG[:h]
    print(fresh_session_prompt("fix the parser", "handoff.jsonl").splitlines()[0])
total_turns = 12                                   # pretend the whole task needs 12 turns
print("capable only:", cost(total_turns, 0), "| with handoff:", cost(h, total_turns - h))
assert cost(h, total_turns - h) < cost(total_turns, 0)
print("ok")
