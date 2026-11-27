# Policy gradient on a 3-armed bandit: the REINFORCE estimate is unbiased, a baseline cuts its variance, and a learned baseline is an actor-critic.
import math, random
random.seed(1)
MEANS = [0.2, 0.5, 0.8]; THETA = [0.0, 0.0, 0.0]                    # reward of arm i is Bernoulli(MEANS[i]); softmax policy over THETA
def softmax(th):
    m = max(th); e = [math.exp(t - m) for t in th]; z = sum(e); return [x / z for x in e]
def exact_grad(th):
    """d/dtheta_k of J = sum_i pi_i * mean_i, in closed form: pi_k * (mean_k - J)."""
    pi = softmax(th); J = sum(p * m for p, m in zip(pi, MEANS)); return [pi[k] * (MEANS[k] - J) for k in range(3)]
def sample_grad(th, baseline):
    pi = softmax(th); a = random.choices(range(3), pi)[0]; r = 1.0 if random.random() < MEANS[a] else 0.0
    return [(r - baseline) * ((1.0 if k == a else 0.0) - pi[k]) for k in range(3)]   # (r - b) * grad log pi(a)
th = [0.3, 0.0, -0.2]; pi = softmax(th); J = sum(p * m for p, m in zip(pi, MEANS)); N = 40000
print("exact gradient       ", [round(g, 4) for g in exact_grad(th)])
for name, b in (("no baseline", 0.0), ("baseline = J", J)):
    gs = [sample_grad(th, b) for _ in range(N)]; mean = [sum(g[k] for g in gs) / N for k in range(3)]
    var = sum(sum((g[k] - mean[k]) ** 2 for k in range(3)) for g in gs) / N
    print(f"{name:20s}", [round(x, 4) for x in mean], f"  total variance {var:.4f}")
# training with a learned baseline (the critic): V is a running average of the rewards actually seen
theta = [0.0, 0.0, 0.0]; V = 0.0
for t in range(4000):
    pi = softmax(theta); a = random.choices(range(3), pi)[0]; r = 1.0 if random.random() < MEANS[a] else 0.0
    adv = r - V                                                        # advantage = reward minus what we usually get
    theta = [x + 0.1 * adv * ((1.0 if k == a else 0.0) - pi[k]) for k, x in enumerate(theta)]; V += 0.05 * (r - V)
print("trained policy", [round(p, 3) for p in softmax(theta)], " best arm index:", max(range(3), key=lambda i: softmax(theta)[i]))
assert max(range(3), key=lambda i: softmax(theta)[i]) == 2
assert all(abs(a - b) < 0.01 for a, b in zip(exact_grad(th), mean)), "the baseline estimate should match the exact gradient"   # unbiased
