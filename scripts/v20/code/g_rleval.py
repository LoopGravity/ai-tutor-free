# Evaluating RL-trained policies: unbiased pass@k, the biased shortcut, bootstrap confidence intervals, seed variance, and held-out prompts.
import math, random
from itertools import combinations
random.seed(3)
def pass_at_k(n, c, k):
    """Unbiased estimator: 1 - C(n-c, k) / C(n, k), computed as a stable product (the numpy script in Chen et al. does the same)."""
    if n - c < k: return 1.0
    r = 1.0
    for i in range(n - c + 1, n + 1): r *= 1.0 - k / i
    return 1.0 - r
# 1. check the estimator against brute force on n=6 samples, c=2 correct, k=3: average over every possible subset of size k
n, c, k = 6, 2, 3
samples = [1] * c + [0] * (n - c); brute = sum(any(s) for s in map(lambda idx: [samples[i] for i in idx], combinations(range(n), k))) / math.comb(n, k)
print("pass@3 with 2 of 6 correct: formula", round(pass_at_k(n, c, k), 6), " brute force", round(brute, 6), " biased 1-(1-c/n)^k =", round(1 - (1 - c / n) ** k, 6))
assert abs(pass_at_k(n, c, k) - brute) < 1e-12
# 2. a benchmark of 60 prompts; policy skill per prompt p_i; a policy is evaluated by n=8 samples per prompt
P_ALL = [random.betavariate(0.7, 1.3) for _ in range(60)]
def evaluate(skills, n=8, rnd=random):
    cs = [sum(rnd.random() < p for _ in range(n)) for p in skills]; return cs
def mean_pass(cs, k, n=8): return sum(pass_at_k(n, c, k) for c in cs) / len(cs)
cs = evaluate(P_ALL)
print("pass@1", round(mean_pass(cs, 1), 3), " pass@4", round(mean_pass(cs, 4), 3), " pass@8", round(mean_pass(cs, 8), 3), "  true pass@4 =", round(sum(1 - (1 - p) ** 4 for p in P_ALL) / 60, 3))
# 3. bootstrap over PROMPTS (the unit of independence), not over samples
def boot_ci(cs, k, B=2000, rnd=random.Random(0)):
    vals = sorted(mean_pass([rnd.choice(cs) for _ in cs], k) for _ in range(B)); return vals[int(0.025 * B)], vals[int(0.975 * B)]
lo, hi = boot_ci(cs, 1); print(f"pass@1 95% bootstrap interval over prompts: [{lo:.3f}, {hi:.3f}]   (width {hi - lo:.3f})")
# 4. same recipe, different training seeds: report the seed spread too (here it is smaller than the prompt-sampling interval above)
runs = []
for seed in range(5):
    rnd = random.Random(100 + seed); skills = [min(0.98, max(0.01, p + rnd.gauss(0, 0.08))) for p in P_ALL]   # identical recipe, seed-to-seed jitter in what it learned
    runs.append(mean_pass(evaluate(skills, rnd=rnd), 1))
print("five seeds of ONE recipe, pass@1:", [round(x, 3) for x in runs], " range", round(max(runs) - min(runs), 3))
# 5. interquartile mean: robust to a few extreme prompts (the aggregate advocated for few-run RL evaluation)
def iqm(xs): xs = sorted(xs); q = len(xs) // 4; mid = xs[q:len(xs) - q]; return sum(mid) / len(mid)
per_prompt = [pass_at_k(8, c, 1) for c in cs]; print("mean", round(sum(per_prompt) / 60, 3), " IQM", round(iqm(per_prompt), 3))
# 6. train/held-out gap: a policy that memorised the first 30 prompts looks better there than on the unseen 30
trained = [min(0.99, p + 0.35) for p in P_ALL[:30]] + P_ALL[30:]; c2 = evaluate(trained)
print("pass@1 on training prompts", round(mean_pass(c2[:30], 1), 3), " on held-out prompts", round(mean_pass(c2[30:], 1), 3))
