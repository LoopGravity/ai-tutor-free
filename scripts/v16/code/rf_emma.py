# Scoped, guarded memory edits in MOCK mode: pure Python, no model, no network.
# Mirrors the idea in "EMMA": a reflector proposes an edit after a failed attempt, a scope->action table
# says which edits are allowed, guards can refuse, and a refusal goes back to the reflector.
# Persistent refusal defaults to "no_change". Memory is frozen after training; nothing is written at inference.
# To go live, `reflect` would be a call to your own Claude, Codex (OpenAI) or Grok client; the guards stay as code.
ALLOWED = {                       # scope -> actions (paper Table 1 style)
    "execution_slip":     {"revise_plan", "no_change"},
    "agent_behavior":     {"refine_prompt"},
    "procedure":          {"revise_skill", "create_skill"},
    "missing_capability": {"create_skill", "create_agent"},
    "routing":            {"memory_note", "revise_plan"},
}
MAX_PROMPT_GROWTH, MAX_SKILLS = 200, 20          # bounded memory growth (toy limits)

def guards(memory, edit, history):
    s, a = edit["scope"], edit["action"]
    if a not in ALLOWED.get(s, set()): return "scope-action mismatch"
    if a == "refine_prompt" and not edit["new_prompt"].startswith(memory["agents"][edit["agent"]]):
        return "prompt not preserved (must extend, not replace)"
    if a == "refine_prompt" and len(edit["new_prompt"]) - len(memory["agents"][edit["agent"]]) > MAX_PROMPT_GROWTH:
        return "prompt grew too much"
    if a in {"create_skill"} and len(memory["skills"]) >= MAX_SKILLS: return "skill pool full"
    if "task_id" in edit.get("text", ""): return "leakage: task-specific identifier in durable memory"
    if len(history) >= 2 and all(h["level"] == edit["level"] for h in history[-2:]): return "same level edited twice in a row: change strategy"
    return None

def apply(memory, edit):
    a = edit["action"]
    if a == "create_skill": memory["skills"][edit["name"]] = edit["text"]
    if a == "refine_prompt": memory["agents"][edit["agent"]] = edit["new_prompt"]

def reflect_and_apply(memory, proposals, history):
    for edit in proposals:                       # reflector retries after each refusal
        why = guards(memory, edit, history)
        if why is None:
            apply(memory, edit); history.append(edit); return "applied", edit["action"]
        history.append({"level": "refused"})
    return "no_change", "persistent refusals"

mem = {"agents": {"coder": "You write code."}, "skills": {}}
hist = []
bad = {"scope": "execution_slip", "action": "create_skill", "level": "skill", "name": "x", "text": "one-off"}
leak = {"scope": "procedure", "action": "create_skill", "level": "skill", "name": "y", "text": "for task_id 17 do ..."}
good = {"scope": "procedure", "action": "create_skill", "level": "skill", "name": "csv-join", "text": "Join on normalised keys first."}
print(reflect_and_apply(mem, [bad, leak, good], hist), "| skills:", list(mem["skills"]))
assert list(mem["skills"]) == ["csv-join"]
print(reflect_and_apply(mem, [bad, leak], []), "-> memory unchanged:", list(mem["skills"]) == ["csv-join"])
assert guards(mem, {"scope": "agent_behavior", "action": "refine_prompt", "level": "agent", "agent": "coder",
                    "new_prompt": "Be terse."}, []) == "prompt not preserved (must extend, not replace)"
print("ok")
