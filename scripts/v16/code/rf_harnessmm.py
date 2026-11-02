# Guarded decision reuse in MOCK mode: pure Python, no model, no network.
# Vocabulary from "HarnessMM": a decision node d = (action, args, predecessor, guard); it may run on the
# fast path only if eligible(d, state) = [pred completed] * [guard(state) is true] * [args closed].
# Every fast-path run writes a receipt (certificate); every skipped slow call is counted.
# TOKEN COSTS BELOW ARE TOY NUMBERS FOR THE EXERCISE, not figures from the paper.
# To go live, `slow_decide` would call your own Claude, Codex (OpenAI) or Grok client.
from dataclasses import dataclass, field
from typing import Callable, Optional

SLOW_TOKENS, FAST_TOKENS, AUTHOR_TOKENS = 900, 0, 1200   # toy per-decision costs

@dataclass
class Node:
    action: str
    args: dict
    pred: Optional[str]                   # id of the node that must have completed first
    guard: Callable[[dict], bool]         # reads state, no model call
    closed: bool = True                   # all arguments are literal (nothing left to decide)

@dataclass
class Harness:
    graph: dict = field(default_factory=dict)      # decision_id -> Node (the reusable "EDG")
    done: set = field(default_factory=set)
    receipts: list = field(default_factory=list)
    tokens: int = 0
    slow_calls: int = 0

    def eligible(self, did, state):
        n = self.graph.get(did)
        return bool(n and (n.pred is None or n.pred in self.done) and n.guard(state) and n.closed)

    def step(self, did, state, slow_decide):
        if self.eligible(did, state):
            n = self.graph[did]
            self.receipts.append({"decision_id": did, "predecessor": n.pred, "exact_args": n.args,
                                  "tool_receipt": f"ran:{n.action}", "bypassed_slow_call": True})
            self.tokens += FAST_TOKENS
        else:                                       # fall back to slow reasoning, author a reusable node
            node = slow_decide(did, state)
            self.slow_calls += 1; self.tokens += SLOW_TOKENS + AUTHOR_TOKENS
            self.graph[did] = node
        self.done.add(did)

def slow_decide(did, state):
    return Node("run_tests", {"path": "tests/"}, None if did == "t1" else "t1", lambda s: s.get("repo_clean", False))

def episode(h, state):
    for did in ("t1", "t2"):
        h.step(did, state, slow_decide)

h = Harness()
for _ in range(6): h.done.clear(); episode(h, {"repo_clean": True})
base = 6 * 2 * SLOW_TOKENS                                   # the same 6 episodes, always slow
print("tokens with reuse:", h.tokens, "vs always-slow:", base, "| receipts:", len(h.receipts))
assert h.tokens < base and len(h.receipts) == 10

# guard blocks reuse when the world changed (dirty repo): falls back to the slow path
h.done.clear(); before = h.slow_calls; episode(h, {"repo_clean": False})
assert h.slow_calls == before + 2

# break-even (paper Eq. 3 idea): substitution helps only if removed cost > introduced cost
removed, introduced = 10 * SLOW_TOKENS, 2 * AUTHOR_TOKENS + 2 * SLOW_TOKENS
print("removed", removed, "introduced", introduced, "-> beneficial:", removed > introduced)
amortised = lambda c_dev, n, e_ep: c_dev / n + e_ep      # C_dev/N + E[C_episode]
print("amortised cost per episode over 100 episodes:", amortised(5000, 100, h.tokens / 7))
print("ok")
