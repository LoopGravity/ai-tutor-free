"""Tree-of-thoughts style search vs a single greedy chain, then replanning when an observation breaks the plan. Pure Python, deterministic."""
from fractions import Fraction as F
from itertools import combinations
OPS = [("+", lambda a, b: a + b), ("-", lambda a, b: a - b), ("*", lambda a, b: a * b), ("/", lambda a, b: a / b if b else None)]

def propose(state):                       # a "thought" = combine two numbers with one operation
    nums, hist = state
    for i, j in combinations(range(len(nums)), 2):
        rest = [n for k, n in enumerate(nums) if k not in (i, j)]
        for a, b in ((nums[i], nums[j]), (nums[j], nums[i])):
            for sym, f in OPS:
                v = f(a, b)
                if v is not None: yield (tuple(sorted(rest + [v])), hist + [f"{a}{sym}{b}={v}"])

def value(state):                         # evaluator: how promising is this partial state? (lower is better)
    return min(abs(n - 24) for n in state[0])

def greedy(nums):                         # chain of thought: commit to the best-looking step, never back up
    s = (tuple(map(F, nums)), [])
    while len(s[0]) > 1: s = min(propose(s), key=value)
    return s if s[0][0] == 24 else None

def tot(nums, beam=5):                    # breadth-first search keeping the `beam` best states per level
    frontier = [(tuple(map(F, nums)), [])]
    while frontier and len(frontier[0][0]) > 1:
        kids = {c[0]: c for s in frontier for c in propose(s)}          # dedupe identical states
        frontier = sorted(kids.values(), key=value)[:beam]
    hits = [s for s in frontier if s[0][0] == 24]
    return hits[0] if hits else None

PUZZLES = [(4, 9, 10, 13), (1, 1, 4, 6), (3, 3, 8, 8), (1, 5, 5, 5), (2, 3, 5, 12), (1, 2, 3, 4), (5, 5, 5, 1), (6, 6, 6, 6)]
g = sum(greedy(p) is not None for p in PUZZLES); results = {b: sum(tot(p, b) is not None for p in PUZZLES) for b in (1, 5, 50, 10**6)}
print(f"greedy chain solved {g}/{len(PUZZLES)}; beam search solved", {("exhaustive" if b == 10**6 else f"beam={b}"): n for b, n in results.items()})
print("example (3,3,8,8):", tot((3, 3, 8, 8), 10**6)[1])
assert results[10**6] == len(PUZZLES)                       # every puzzle is solvable: misses are search failures, not impossible puzzles
assert results[50] >= results[5] >= results[1] and results[50] > g

# ---- replanning: execute a plan step by step; when an observation contradicts an assumption, replan from the current state
WORLD = {"warehouse_A_stock": 0, "warehouse_B_stock": 3}      # the plan assumed A had stock
def plan(goal, avoid=()):
    src = next(w for w in ("A", "B") if w not in avoid)
    return [("check_stock", src), ("reserve", src), ("ship", src)]
def execute(goal, max_replans=2):
    steps, avoid, log = plan(goal), set(), []
    while steps:
        act, w = steps.pop(0); log.append(f"{act}({w})")
        if act == "check_stock" and WORLD[f"warehouse_{w}_stock"] == 0:      # surprise: precondition failed
            if len(avoid) >= max_replans: return log + ["give up: escalate"]
            avoid.add(w); steps = plan(goal, avoid); log.append(f"replan: avoid {sorted(avoid)}")
    return log
trace = execute("ship 1 unit"); print(" -> ".join(trace))
assert trace[-1] == "ship(B)" and "replan: avoid ['A']" in trace
