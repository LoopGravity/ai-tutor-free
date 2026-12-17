"""Generalized Advantage Estimation (Schulman et al., ICLR 2016, eqs. 16-18): A_t = sum_l (gamma*lambda)^l * delta_{t+l},
delta_t = r_t + gamma*V(s_{t+1}) - V(s_t). Check the two special cases, the backward recursion, and measure bias/variance. Pure Python."""
import random, statistics

def gae(rewards, values, gamma, lam, last_value=0.0, dones=None):
    """Backward recursion used in practice: A_t = delta_t + gamma*lam*(1-done_t)*A_{t+1}."""
    T = len(rewards); adv = [0.0] * T; nxt_adv = 0.0
    dones = dones or [False] * T
    for t in reversed(range(T)):
        nxt_v = last_value if t == T - 1 else values[t + 1]
        nonterm = 0.0 if dones[t] else 1.0
        delta = rewards[t] + gamma * nxt_v * nonterm - values[t]
        nxt_adv = delta + gamma * lam * nonterm * nxt_adv
        adv[t] = nxt_adv
    return adv

r = [0.0, 1.0, 0.0, 2.0]; V = [0.5, 0.4, 0.9, 1.1]; g = 0.9
a0, a1 = gae(r, V, g, 0.0), gae(r, V, g, 1.0)
deltas = [r[t] + g * (V[t + 1] if t < 3 else 0.0) - V[t] for t in range(4)]
mc = [sum(g ** k * r[t + k] for k in range(4 - t)) - V[t] for t in range(4)]
assert all(abs(x - y) < 1e-12 for x, y in zip(a0, deltas)), "lambda=0 must equal the one-step TD residual (eq. 17)"
assert all(abs(x - y) < 1e-12 for x, y in zip(a1, mc)), "lambda=1 must equal discounted return minus V (eq. 18)"
direct = [sum((g * 0.95) ** l * deltas[t + l] for l in range(4 - t)) for t in range(4)]
assert all(abs(x - y) < 1e-12 for x, y in zip(gae(r, V, g, 0.95), direct)), "recursion must match the sum in eq. 16"
print("lambda=0 :", [round(x, 3) for x in a0]); print("lambda=1 :", [round(x, 3) for x in a1])

# Episode boundary: never bootstrap across 'done'.
A = gae([1.0, 1.0], [0.0, 0.0], 0.9, 0.95, last_value=100.0, dones=[False, True])
assert A == [1.0 + 0.9 * 0.95 * 1.0, 1.0], A; print("done mask stops bootstrapping from the next episode:", [round(x, 3) for x in A])

# Bias/variance: rewards are fair coin flips (mean 0.5). V is right at t=0 but the critic is half-trained elsewhere
# (it predicts half the true value), so any estimator that bootstraps from V(s_1), V(s_2)... inherits that error.
rng = random.Random(0); gamma, T = 0.95, 30
true_v = lambda t: sum(gamma ** k * 0.5 for k in range(T - t))          # expected discounted future reward from step t
res = {}
for lam in (0.0, 0.5, 0.95, 1.0):
    ests = []
    for _ in range(2000):
        rew = [rng.choice((0.0, 1.0)) for _ in range(T)]
        vals = [true_v(0)] + [0.5 * true_v(t) for t in range(1, T)]
        ests.append(gae(rew, vals, gamma, lam)[0])
    res[lam] = (statistics.mean(ests), statistics.pstdev(ests))
    print(f"lambda={lam:4}: mean A_0 {res[lam][0]:+.3f} (true advantage is 0), std {res[lam][1]:.3f}")
assert abs(res[1.0][0]) < 0.1 < abs(res[0.0][0])          # lambda=1 ignores V(s_{t+1}...) so the critic's error does not bias it
assert res[1.0][1] > res[0.0][1]                          # ...but it pays in variance: the paper's bias-variance knob
