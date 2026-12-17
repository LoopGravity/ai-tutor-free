"""Multi-armed bandits: explore or exploit. Greedy, epsilon-greedy and UCB1 at two horizons, 100 seeded runs each. Pure Python."""
import math, random
TRUE = [0.1, 0.5, 0.8, 0.4, 0.75]          # Bernoulli arms; arm 2 is best, arm 4 is a close second
K, RUNS = len(TRUE), 100

def run(policy, seed, T):
    rng = random.Random(seed); n = [0] * K; q = [0.0] * K; regret = 0.0
    for t in range(1, T + 1):
        a = policy(t, n, q, rng); r = 1.0 if rng.random() < TRUE[a] else 0.0
        n[a] += 1; q[a] += (r - q[a]) / n[a]                 # incremental sample mean
        regret += max(TRUE) - TRUE[a]                        # expected regret: what the best arm would have earned
    return regret, n[2] / T

def eps_greedy(eps):
    def p(t, n, q, rng):
        if t <= K: return t - 1                              # pull each arm once
        return rng.randrange(K) if rng.random() < eps else max(range(K), key=lambda a: q[a])
    return p
def ucb1(t, n, q, rng):                                      # Auer, Cesa-Bianchi and Fischer (2002): mean + sqrt(2 ln t / n_a)
    if t <= K: return t - 1
    return max(range(K), key=lambda a: q[a] + math.sqrt(2 * math.log(t) / n[a]))

res = {}
for T in (1000, 10000):
    for name, pol in (("greedy", eps_greedy(0.0)), ("eps=0.1", eps_greedy(0.1)), ("UCB1", ucb1)):
        out = [run(pol, s, T) for s in range(RUNS)]
        reg = sorted(r for r, _ in out); stuck = sum(f < 0.5 for _, f in out)
        res[T, name] = (sum(reg) / RUNS, reg[RUNS // 2], stuck)
        print(f"T={T:5} {name:8} mean regret {res[T, name][0]:6.1f}  median {res[T, name][1]:6.1f}  runs mostly on a wrong arm: {stuck}/{RUNS}")
# Horizon matters: at T=1000 UCB1 is still paying for exploration; at T=10000 its regret is the lowest of the three.
assert res[10000, "UCB1"][0] < res[10000, "eps=0.1"][0] < res[10000, "greedy"][0]
assert res[10000, "greedy"][2] == res[1000, "greedy"][2] > 0   # greedy runs that locked onto the wrong arm never recover
