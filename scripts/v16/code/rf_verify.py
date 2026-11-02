# Independent-review gate in MOCK mode: no model, no network, no API key.
# Idea from "Rethinking Verification in Agent Harnesses": a separate critic sees the task requirements
# plus the CHANGES (not the agent's whole trajectory), must back every verdict with a probe it ran,
# and "I looked and saw nothing wrong" never counts as a pass.
# To go live, replace `mock_agent_revise` (and, if you like, the probes) with calls to your own
# Claude, Codex (OpenAI) or Grok client. Nothing below needs one.
import json

TASK = {"must": ["parse_ok", "rejects_negative", "handles_empty"]}

def build(ws):
    """The 'agent's solution': a function assembled from the patches it has applied so far (plain Python, nothing is executed from text)."""
    def total(s):
        if "empty" in ws["patches"] and not s: return 0
        vals = [int(x) for x in s.split(",")]
        if "negative" in ws["patches"] and any(v < 0 for v in vals): raise ValueError("negative")
        return sum(vals)
    return total

def probes(ws):
    """Each probe returns True/False. A requirement with no probe is UNVERIFIED, never PASS."""
    f = build(ws)
    return {
        "parse_ok": lambda: f("1,2,3") == 6,
        "rejects_negative": lambda: _raises(f, "1,-2"),
        "handles_empty": lambda: f("") == 0,
    }

def _raises(f, arg):
    try: f(arg)
    except ValueError: return True
    return False

def critic(task, ws):
    p = probes(ws)
    verdict = {}
    for req in task["must"]:
        if req not in p: verdict[req] = "UNVERIFIED"
        else:
            try: verdict[req] = "PASS" if p[req]() else "FAIL"
            except Exception: verdict[req] = "FAIL"      # a crashing probe is a failure, not a pass
    ok = all(v == "PASS" for v in verdict.values())
    return {"verdict": "ACCEPT" if ok else "REVISE", "evidence": verdict}

def mock_agent_revise(ws, feedback):
    patches = set(ws["patches"])
    if feedback["evidence"].get("rejects_negative") == "FAIL": patches.add("negative")
    if feedback["evidence"].get("handles_empty") == "FAIL": patches.add("empty")
    return {"patches": patches}

ws = {"patches": set()}
for rnd in range(1, 4):                      # bounded rounds: review is not free
    fb = critic(TASK, ws)
    print(f"round {rnd}:", json.dumps(fb), "patches:", sorted(ws["patches"]))
    if fb["verdict"] == "ACCEPT": break
    ws = mock_agent_revise(ws, fb)
assert fb["verdict"] == "ACCEPT" and rnd == 2

# a critic with no probe for a requirement must not accept
print("no-probe requirement ->", critic({"must": ["parse_ok", "is_fast"]}, ws)["evidence"])
assert critic({"must": ["is_fast"]}, ws)["verdict"] == "REVISE"
print("ok")
