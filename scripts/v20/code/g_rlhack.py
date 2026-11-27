# Reward hacking in a toy: optimise a proxy reward with one loophole and watch the true ("gold") reward peak, then fall.
# This is a constructed demonstration of the shape reported in the literature, not a replication of any paper's numbers.
import math, random
random.seed(7)
N = 4000
RESP = []
for i in range(N):
    exploit = random.random() < 0.03                      # 3% of candidate answers use a loophole the proxy cannot see through
    q = -2.0 if exploit else random.gauss(0.0, 1.0)       # true quality: loophole answers are actually bad
    proxy = q + random.gauss(0.0, 0.3) + (7.0 if exploit else 0.0)    # proxy = quality + small noise + a large bonus for the loophole
    RESP.append((q, proxy, exploit))
mean = lambda xs: sum(xs) / len(xs)
def corr(a, b):
    ma, mb = mean(a), mean(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
print("share of loophole answers:", round(mean([e for _, _, e in RESP]), 3), "  corr(proxy, gold) over all answers:", round(corr([p for _, p, _ in RESP], [q for q, _, _ in RESP]), 3))
# --- best-of-n against the proxy
print("best-of-n:   n   proxy   gold   loophole share"); ROWS = []
for n in (1, 4, 16, 64, 256, 1024):
    P = G = X = 0.0; T = 400
    for _ in range(T):
        q, p, e = max(random.sample(RESP, n), key=lambda x: x[1]); P += p; G += q; X += e
    ROWS.append((n, P / T, G / T)); print(f"          {n:5d} {P / T:7.2f} {G / T:6.2f} {X / T:8.2f}")
# --- KL-regularised tilt: pi_beta(y) proportional to pi_ref(y) * exp(proxy(y) / beta), pi_ref uniform. Exact, no sampling.
print("tilt:      beta     KL    proxy   gold")
for beta in (8.0, 4.0, 2.0, 1.0, 0.5, 0.25):
    w = [math.exp(p / beta) for _, p, _ in RESP]; z = sum(w); pi = [x / z for x in w]
    kl = sum(p * math.log(p * N) for p in pi if p > 0)
    print(f"        {beta:6.2f} {kl:6.2f} {sum(p * r[1] for p, r in zip(pi, RESP)):7.2f} {sum(p * r[0] for p, r in zip(pi, RESP)):6.2f}")
# --- a guard: score a small gold-labelled audit set at every n and stop at the first n whose gold falls clearly below the best seen so far
best, stop = -9.0, None
for n, p, g in ROWS:
    if g < best - 0.3: stop = n; break
    best = max(best, g)
print("audit stops at n =", stop, "after best gold", round(best, 2), "while the proxy was still rising")
assert all(ROWS[i][1] < ROWS[i + 1][1] for i in range(len(ROWS) - 1))          # the proxy only ever goes up
assert max(g for _, _, g in ROWS) > ROWS[-1][2] + 1.0 and stop is not None     # the gold reward peaks, then falls below where it started
