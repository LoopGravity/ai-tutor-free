"""Does the book's GRPO KL term hold the policy near pi_ref? Same toy as the book (code/ch11 + ch12), beta swept, KL measured by sampling.
Compares the listing's loss (sample mean of log-ratio) with a k3 loss (r - 1 - log r, r = pi_ref/pi, as in DeepSeekMath eq. 4 but sequence-level).
argv[1]=clone dir, argv[2]=out json. Run with /workspace/atlas-ml-venv/bin/python (CPU torch)."""
import json, os, random, sys, importlib.util, copy
import numpy as np, torch
CL, OUT = sys.argv[1], sys.argv[2]
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(CL, path)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
ns = load("code/ch11/rlhf_rloo.py", "rloo")
g0 = dict(vars(ns)); exec(open(os.path.join(CL, "code/ch12/grpo.py"), encoding="utf-8").read(), g0)
def grpo(pi_start, beta, kl_kind, G=4, alpha=0.05, iters=600, E=4, eps=0.2, delta=1e-8):
    h = copy.deepcopy(pi_start); ref = copy.deepcopy(h); opt = torch.optim.SGD(h.parameters(), lr=alpha)
    for _ in range(iters):
        x = random.choice(ns.PROMPTS); ys = [ns.sample_response(h, x) for _ in range(G)]
        with torch.no_grad():
            lo = [ns.log_pi(h, x, y) for y in ys]; lr_ = [ns.log_pi(ref, x, y) for y in ys]
            r = [g0["r_rule"](y) for y in ys]; mu = sum(r) / G; sd = (sum((v - mu) ** 2 for v in r) / G) ** 0.5; A = [(v - mu) / (sd + delta) for v in r]
        for _ in range(E):
            lp = [ns.log_pi(h, x, y) for y in ys]; rho = [torch.exp(a - b) for a, b in zip(lp, lo)]
            clip = -sum(torch.min(rho[i] * A[i], torch.clamp(rho[i], 1 - eps, 1 + eps) * A[i]) for i in range(G)) / G
            if kl_kind == "book_k1": kl = sum(a - b for a, b in zip(lp, lr_)) / G
            else: kl = sum(torch.exp(b - a) - 1.0 - (b - a) for a, b in zip(lp, lr_)) / G   # k3 on sequence log-probs
            loss = clip + beta * kl; opt.zero_grad(); loss.backward(); opt.step()
    return h, ref
def est_kl(h, ref, n=300):   # KL(pi_theta || pi_ref) by sampling from pi_theta, mean over the two prompts
    t = []
    with torch.no_grad():
        for x in ns.PROMPTS:
            t.append(np.mean([(ns.log_pi(h, x, y) - ns.log_pi(ref, x, y)).item() for y in (ns.sample_response(h, x) for _ in range(n))]))
    return float(np.mean(t))
def mean_rule(h, n=200): return float(np.mean([g0["r_rule"](ns.sample_response(h, x)) for x in ns.PROMPTS for _ in range(n)]))
R = {}
for name, beta, kind in (("beta0", 0.0, "book_k1"), ("book_k1_beta0.1", 0.1, "book_k1"), ("book_k1_beta10", 10.0, "book_k1"), ("k3_beta10", 10.0, "k3")):
    rows = []
    for seed in range(3):
        random.seed(seed); torch.manual_seed(seed); base = ns.make_h(); h, ref = grpo(base, beta, kind)
        rows.append((round(est_kl(h, ref), 3), round(mean_rule(h), 3)))
    R[name] = dict(per_seed_final_KL_and_rule_reward=rows, mean_KL=round(float(np.mean([a for a, _ in rows])), 3), mean_rule_reward=round(float(np.mean([b for _, b in rows])), 3))
R["note"] = "3 seeds, 600 outer iterations (the listing uses 1000), G=4, E=4, SGD 0.05. KL(pi_theta||pi_ref) estimated by 300 samples per prompt. Rule reward max is 2."
json.dump(R, open(OUT, "w"), indent=1); print(json.dumps(R, indent=1))
