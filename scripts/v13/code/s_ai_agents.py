# A multi-tenant agent platform core: durable execution by event-sourced replay, idempotent tool activities, a policy-checked tool gateway
import json
POLICY = {"acme": {"search_docs", "create_ticket"}, "globex": {"search_docs"}}
BUDGET = {"acme": 3, "globex": 2}                            # tool calls per run
side_effects = []
def tool_gateway(tenant, tool, args, idem_key, used):
    if tool not in POLICY[tenant]: return {"error": f"policy: {tool} not allowed for {tenant}"}
    if used >= BUDGET[tenant]: return {"error": "budget exhausted"}
    if idem_key not in [k for k, _ in side_effects]: side_effects.append((idem_key, tool))   # executed at most once
    return {"ok": f"{tool}({json.dumps(args)})"}
def workflow(tenant, history, crash_at=None):
    """Deterministic workflow code. Completed steps are read from history instead of re-executed."""
    plan = [("search_docs", {"q": "refund policy"}), ("create_ticket", {"title": "refund #991"})]
    for i, (tool, args) in enumerate(plan):
        if i < len(history): continue                        # replay: result already recorded
        if crash_at == i: raise RuntimeError("worker died")
        res = tool_gateway(tenant, tool, args, f"run1-step{i}", used=len(history))
        history.append({"step": i, "tool": tool, "result": res})
    return history
hist = []
try: workflow("acme", hist, crash_at=1)
except RuntimeError as e: print("crash:", e, "| history so far:", [h["tool"] for h in hist])
workflow("acme", hist)                                       # a new worker resumes from the persisted history
print("resumed; tool side effects executed:", side_effects)
print("globex tries create_ticket:", tool_gateway("globex", "create_ticket", {}, "g-1", 0))
