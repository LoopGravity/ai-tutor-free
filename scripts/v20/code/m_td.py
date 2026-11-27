# Monte Carlo vs temporal-difference on the 5-state random walk, plus the first-visit bug and SARSA vs Q-learning on a tiny cliff.
import random
random.seed(0)
# --- 1. First-visit Monte Carlo: which visit's return do you keep?
def returns_from(rewards, gamma=1.0):
    G, out = 0.0, [0.0] * len(rewards)
    for t in range(len(rewards) - 1, -1, -1): G = rewards[t] + gamma * G; out[t] = G
    return out
states, rewards = ["A"] * 10, [1.0] * 10          # the same state visited 10 times, reward 1 each time
G = returns_from(rewards)
first_forward = G[states.index("A")]               # correct: return from the FIRST visit
every_visit = sum(G) / len(G)
last_visit = None
for t in range(len(states) - 1, -1, -1):           # backward loop with a 'seen' set keeps the LAST visit
    if last_visit is None: last_visit = G[t]
print("first-visit (correct) =", first_forward, " every-visit =", every_visit, " backward 'seen' loop =", last_visit)
assert (first_forward, every_visit, last_visit) == (10.0, 5.5, 1.0)

# --- 2. Random walk A..E, start C, +1 on the right end, 0 on the left end. Exact values are k/6.
TRUE = [k / 6 for k in range(1, 6)]
def episode():
    s, path = 2, [2]
    while 0 <= s <= 4:
        s += random.choice((-1, 1)); path.append(s)
    return path, (1.0 if s == 5 else 0.0)
def rms(V): return (sum((v - t) ** 2 for v, t in zip(V, TRUE)) / 5) ** 0.5
def mc(n, alpha=0.05):
    V = [0.5] * 5
    for _ in range(n):
        path, ret = episode()
        for s in set(path[:-1]): V[s] += alpha * (ret - V[s])        # first visit; undiscounted, so the return is the final reward
    return V
def td(n, alpha=0.05):
    V = [0.5] * 5
    for _ in range(n):
        path, ret = episode()
        for s, s2 in zip(path, path[1:]):
            target = 0.0 if s2 == -1 else 1.0 if s2 == 5 else V[s2]      # bootstrap from the next state's estimate
            V[s] += alpha * (target - V[s])
    return V
for n in (10, 100, 1000):
    e_mc = sum(rms(mc(n)) for _ in range(20)) / 20; e_td = sum(rms(td(n)) for _ in range(20)) / 20
    print(f"{n:5d} episodes  mean RMS error over 20 runs: MC {e_mc:.3f}   TD(0) {e_td:.3f}")

# --- 3. Cliff: 3 rows x 6 columns, start bottom-left, goal bottom-right, the bottom row between them is a cliff (-100, back to start).
H, W = 3, 6; START, GOAL = (2, 0), (2, 5); ACT = [(-1, 0), (1, 0), (0, -1), (0, 1)]
def step(s, a):
    r, c = min(H - 1, max(0, s[0] + a[0])), min(W - 1, max(0, s[1] + a[1]))
    if r == 2 and 0 < c < 5: return START, -100.0, False
    return (r, c), -1.0, (r, c) == GOAL
def learn(kind, episodes=3000, alpha=0.5, eps=0.1):
    Q = {(r, c): [0.0] * 4 for r in range(H) for c in range(W)}
    pick = lambda s: random.randrange(4) if random.random() < eps else max(range(4), key=lambda i: Q[s][i])
    for _ in range(episodes):
        s, a, done, n = START, None, False, 0
        a = pick(s)
        while not done and n < 200:
            s2, r, done = step(s, ACT[a]); a2 = pick(s2)
            nxt = max(Q[s2]) if kind == "q" else Q[s2][a2]            # off-policy max vs the action actually taken next
            Q[s][a] += alpha * (r + (0 if done else nxt) - Q[s][a]); s, a, n = s2, a2, n + 1
    return Q
def greedy_path(Q):
    s, path = START, [START]
    for _ in range(30):
        s, _, done = step(s, ACT[max(range(4), key=lambda i: Q[s][i])]); path.append(s)
        if done or s == START: break
    return path
for kind in ("q", "sarsa"):
    p = greedy_path(learn(kind)); print(kind, "greedy path rows:", [r for r, _ in p], "ends at goal:", p[-1] == GOAL)
