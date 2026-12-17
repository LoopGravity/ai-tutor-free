"""Part 1: Baird's counterexample (Sutton and Barto, 2nd ed., section 11.2) - the deadly triad in 8 weights.
Part 2: the three pieces DQN adds to make Q-learning with a function approximator usable: replay, a frozen target network, epsilon-greedy.
Pure Python, deterministic."""
import random

# ---------------- Part 1: Baird's counterexample, exactly as specified in the book
# 7 states; states 1..6 have value 2*w_i + w_8, state 7 has value w_7 + 2*w_8. Reward 0 everywhere, gamma 0.99.
# Target policy: always the solid action -> state 7. Behaviour: dashed (6/7) -> uniform over states 1..6, solid (1/7) -> state 7.
GAMMA, ALPHA = 0.99, 0.01
X = [[2 if j == i else 0 for j in range(6)] + [0, 1] for i in range(6)] + [[0] * 6 + [1, 2]]
def v(w, s): return sum(a * b for a, b in zip(w, X[s]))

def semi_gradient_dp(states, sweeps=1000):          # expected update (11.9): no sampling noise at all
    w = [1, 1, 1, 1, 1, 1, 10, 1]
    for _ in range(sweeps):
        g = [0.0] * 8
        for s in states:
            delta = 0 + GAMMA * v(w, 6) - v(w, s)     # under the target policy every state moves to state 7 (index 6)
            for j in range(8): g[j] += delta * X[s][j]
        w = [wj + ALPHA / len(states) * gj for wj, gj in zip(w, g)]
    return w
w_uniform = semi_gradient_dp(range(7))               # off-policy: uniform distribution over states (what DP sweeps do)
w_onpol = semi_gradient_dp([6])                      # on-policy distribution: the target policy only ever visits state 7
norm = lambda w: max(abs(x) for x in w)
print(f"Baird, 1000 sweeps: uniform (off-policy) max|w| = {norm(w_uniform):.1f}; on-policy max|w| = {norm(w_onpol):.2f}")
assert norm(w_uniform) > 100 and norm(w_onpol) < 15   # book: weights diverge for any positive step size under the uniform distribution
values = [v(w_onpol, s) for s in range(7)]
print("on-policy run: value of state 7 =", round(values[6], 4), "(true value is 0)")
assert abs(values[6]) < 12          # started at w7 + 2*w8 = 12; shrinks toward the true value 0

# ---------------- Part 2: a minimal DQN on a 6-state chain (move right to reach the goal)
random.seed(0)
N, ACTIONS, G2, LR, EPS, BATCH = 6, (0, 1), 0.95, 0.1, 0.2, 16
class Q:
    def __init__(self): self.w = [[0.0] * N for _ in ACTIONS]
    def __call__(self, s, a): return self.w[a][s]
    def best(self, s): return max(ACTIONS, key=lambda a: (self(s, a), a))
online, target = Q(), Q()
def env(s, a):
    s2 = max(0, min(N - 1, s + (1 if a else -1))); return s2, float(s2 == N - 1), s2 == N - 1
buf, lengths = [], []
for ep in range(150):
    s, steps, done = 0, 0, False
    while not done and steps < 50:
        a = random.choice(ACTIONS) if random.random() < EPS else online.best(s)
        s2, r, done = env(s, a); buf = (buf + [(s, a, r, s2, done)])[-500:]; s, steps = s2, steps + 1
        if len(buf) >= BATCH:
            for ss, aa, rr, ss2, dd in random.sample(buf, BATCH):              # experience replay: break correlation
                y = rr if dd else rr + G2 * max(target(ss2, b) for b in ACTIONS)  # bootstrap from the frozen target net
                online.w[aa][ss] += LR * (y - online(ss, aa))
    if ep % 10 == 0: target.w = [row[:] for row in online.w]                   # periodic target sync
    lengths.append(steps)
first, last = sum(lengths[:20]) / 20, sum(lengths[-20:]) / 20
print(f"DQN chain: mean steps to goal, first 20 episodes {first:.1f}, last 20 {last:.1f} (optimal is {N-1})")
assert last < first and all(online.best(s) == 1 for s in range(N - 1))
