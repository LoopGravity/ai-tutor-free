# A tiny agent loop with named stop reasons, budgets, a stuck-loop watchdog and a no-tools wrap-up call.
# The "model" is scripted so every run is deterministic, free and offline.
from collections import Counter

import ast, operator
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

def arith(expr):
    """Evaluate + - * / on numbers by walking the syntax tree; no eval, so nothing else can run."""
    def go(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](go(n.left), go(n.right))
        raise ValueError("unsupported")
    try: return str(round(go(ast.parse(expr, mode="eval").body), 3))
    except (ValueError, SyntaxError, ZeroDivisionError): return "error: expr must be plain arithmetic"

TOOLS = {"lookup": lambda a: {"k2": "8611 m", "everest": "8849 m"}.get(a["topic"], "no entry"), "calc": lambda a: arith(a["expr"])}

def scripted(actions):
    """Return a model that replays a fixed list of actions; with tools=None it must wrap up."""
    it = iter(actions)
    def model(history, tools_offered=True):
        if not tools_offered:
            seen = [h[2] for h in history if h[0] == "obs" and not h[2].startswith(("error", "no entry"))]
            return "best answer from " + (", ".join(seen) or "nothing verified") + " (partial)"
        return next(it, ("final", "done"))
    return model

def run(model, max_steps=5, max_cost=50, error_streak=3, repeat=3):
    hist, cost, errs, last = [], 0, 0, []
    for step in range(1, max_steps + 1):
        act = model(hist)
        if act[0] == "final": return dict(stop="final_answer", step=step, answer=act[1], partial=False)
        name, args = act[1], act[2]; cost += 10
        obs = TOOLS[name](args) if name in TOOLS else "error: unknown tool " + name
        hist.append(("call", name, str(args))); hist.append(("obs", name, obs))
        errs = errs + 1 if obs.startswith("error") else 0
        last.append((name, str(args), obs))
        reason = None
        if errs >= error_streak: reason = "error_streak"
        elif len(last) >= repeat and len({x[:2] for x in last[-repeat:]}) == 1: reason = "repeated_call"
        elif len(last) >= 4 and last[-1][:2] == last[-3][:2] and last[-2][:2] == last[-4][:2] and last[-1][:2] != last[-2][:2]: reason = "oscillation"
        elif cost >= max_cost: reason = "cost_budget"
        if reason: return dict(stop=reason, step=step, answer=model(hist, tools_offered=False), partial=True)
    return dict(stop="max_steps", step=max_steps, answer=model(hist, tools_offered=False), partial=True)

C = lambda n, a: ("call", n, a)
CASES = {
 "normal":       [C("lookup", {"topic": "k2"}), ("final", "K2 is 8611 m")],
 "same call x3": [C("lookup", {"topic": "annapurna"})] * 5,
 "bad calc x3":  [C("calc", {"expr": "square root of 2"})] * 2 + [C("calc", {"expr": "two plus two"})] * 2,
 "oscillation":  [C("calc", {"expr": "1.5"}), C("calc", {"expr": "round(1.5)"}), C("calc", {"expr": "1.5"}), C("calc", {"expr": "round(1.5)"})],
 "budget":       [C("lookup", {"topic": "k2"}), C("calc", {"expr": "8611*3.28"}), C("lookup", {"topic": "everest"}), C("calc", {"expr": "1+1"}), C("lookup", {"topic": "k2"})],
}
for name, acts in CASES.items():
    r = run(scripted(acts), max_steps=5, max_cost=40)
    print(f"{name:13} stop={r['stop']:14} step={r['step']} partial={r['partial']!s:5} answer={r['answer']!r}")
print("stop reasons are distinct:", Counter(run(scripted(a), max_cost=40)["stop"] for a in CASES.values()))
