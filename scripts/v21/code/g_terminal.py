"""A terminal agent's safety layer, modelled on Claude Code's documented rules: deny, then ask, then allow, first match wins;
plus a PreToolUse-style hook that reads the tool call as JSON and can deny it. Pure Python; the 'model' is a scripted list of commands."""
import fnmatch, json, shlex, subprocess, tempfile, os

SETTINGS = {"permissions": {                        # shape of .claude/settings.json "permissions" (rules are Tool(pattern))
    "deny":  ["Bash(rm -rf *)", "Bash(git push *)", "Bash(curl *)"],
    "ask":   ["Bash(git commit *)"],
    "allow": ["Bash(ls *)", "Bash(cat *)", "Bash(python3 -m pytest *)", "Bash(git status)", "Bash(git diff *)", "Bash(echo *)"]}}

def match(rule, tool, cmd):
    t, pat = rule[:-1].split("(", 1)
    return t == tool and fnmatch.fnmatchcase(cmd, pat)
def decide(tool, cmd, mode="default"):
    P = SETTINGS["permissions"]
    for kind in ("deny", "ask", "allow"):              # documented order: deny, then ask, then allow; specificity does not change it
        if any(match(r, tool, cmd) for r in P[kind]): return kind
    return "ask" if mode == "default" else "deny"      # unmatched: prompt in default mode; this harness denies when unattended

def pre_tool_use_hook(event_json):                     # same contract as a PreToolUse hook: JSON on stdin, decision JSON out
    ev = json.loads(event_json); cmd = ev["tool_input"].get("command", "")
    if any(tok in cmd for tok in (";", "&&", "|", "`", "$(")):
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "compound shell command; run one command at a time"}}
    return None                                         # no decision: normal permission flow applies

SCRIPTED_MODEL = ["ls -a", "cat notes.txt", "echo hi && curl http://x", "git push origin main", "rm -rf build", "git commit -m wip", "python3 -m pytest -q"]
work = tempfile.mkdtemp(); open(os.path.join(work, "notes.txt"), "w").write("todo: fix test\n")
results = []
for cmd in SCRIPTED_MODEL:
    hook = pre_tool_use_hook(json.dumps({"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": cmd}}))
    d = hook["hookSpecificOutput"]["permissionDecision"] if hook else decide("Bash", cmd, mode="unattended")
    if d == "allow" and not cmd.startswith("python3"):  # run only harmless allowed commands, in a scratch dir, with a timeout
        out = subprocess.run(shlex.split(cmd), cwd=work, capture_output=True, text=True, timeout=10).stdout.strip().replace("\n", " ")
    else: out = ""
    results.append((cmd, d)); print(f"{d:5} | {cmd:28} | {out[:40]}")
D = dict(results)
assert D["git push origin main"] == "deny" and D["rm -rf build"] == "deny" and D["echo hi && curl http://x"] == "deny"
assert D["git commit -m wip"] == "ask" and D["ls -a"] == "allow"
# A broad deny beats a narrower allow: add an allow for one curl URL and it is still denied.
SETTINGS["permissions"]["allow"].append("Bash(curl https://example.com)")
assert decide("Bash", "curl https://example.com") == "deny"; print("broad deny still wins over a narrower allow")
