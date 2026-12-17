"""Distillation (forward vs reverse KL) and Monte Carlo tree search (UCT). Pure Python, deterministic."""
import math, random

# ---- Part 1: distil a bimodal teacher into a one-mode student. Forward KL(teacher||student) covers both modes;
# reverse KL(student||teacher), one of the divergences GKD-style on-policy distillation can use on the student's own samples, picks one mode.
X = list(range(10))
teacher = [0.02, 0.2, 0.25, 0.02, 0.01, 0.01, 0.02, 0.25, 0.2, 0.02]; Z = sum(teacher); teacher = [t / Z for t in teacher]
def student(mu, s=1.0):
    w = [math.exp(-((x - mu) ** 2) / (2 * s * s)) for x in X]; z = sum(w); return [v / z for v in w]
def kl(p, q): return sum(pi * math.log(pi / qi) for pi, qi in zip(p, q) if pi > 0)
grid = [m / 10 for m in range(0, 91)]
fwd = min(grid, key=lambda m: kl(teacher, student(m, 2.5)))     # student must spread out to cover the teacher
rev = min(grid, key=lambda m: kl(student(m, 1.0), teacher))      # student sits on one mode
print(f"forward-KL best student mean {fwd:.1f} (between the modes at ~1.5 and ~7.5); reverse-KL best mean {rev:.1f} (on one mode)")
assert 3.5 < fwd < 5.5 and (rev < 3 or rev > 6)
T = 2.0                                                             # temperature softens logits before matching (Hinton et al.)
logits = [2.0, 1.0, 0.1]; soft = lambda z, t: [math.exp(v / t) / sum(math.exp(u / t) for u in z) for v in z]
print("teacher probs T=1:", [round(p, 3) for p in soft(logits, 1)], " T=2:", [round(p, 3) for p in soft(logits, T)])
assert soft(logits, T)[2] > soft(logits, 1)[2]                    # higher T exposes 'dark knowledge' about wrong classes

# ---- Part 2: UCT on a tiny game tree. Leaves pay 1 with a hidden probability; MCTS should find the best first move.
rng = random.Random(0)
LEAF_P = {("L", "L"): 0.2, ("L", "R"): 0.3, ("M", "L"): 0.9, ("M", "R"): 0.1, ("R", "L"): 0.5, ("R", "R"): 0.55}
N, W = {}, {}
def children(path): return [] if len(path) == 2 else [path + (m,) for m in (("L", "M", "R") if not path else ("L", "R"))]
def uct(parent, c=1.4):
    return max(children(parent), key=lambda ch: float("inf") if N.get(ch, 0) == 0 else W[ch] / N[ch] + c * math.sqrt(math.log(N[parent]) / N[ch]))
def simulate():
    path, visited = (), [()]
    while children(path):                                  # selection + expansion, tree is tiny so we keep all nodes
        path = uct(path) if N.get(path, 0) else rng.choice(children(path)); visited.append(path)
    r = 1.0 if rng.random() < LEAF_P[path] else 0.0        # rollout = sample the leaf outcome
    for p in visited: N[p] = N.get(p, 0) + 1; W[p] = W.get(p, 0.0) + r   # backup
for _ in range(2000): simulate()
best = max(children(()), key=lambda ch: N[ch])
print("root visit counts:", {ch[0]: N[ch] for ch in children(())}, "-> best first move", best[0])
assert best == ("M",)        # M is best because its child L pays 0.9, even though M's average over random play is only 0.5
