# PPO clipping, group-relative advantages, and a measured check of three KL estimators used as a regulariser.
import math
def softmax(th):
    m = max(th); e = [math.exp(t - m) for t in th]; z = sum(e); return [x / z for x in e]
# --- 1. Group-relative advantage (GRPO) and leave-one-out advantage (RLOO) for a group of G sampled answers
def grpo_adv(r, eps=1e-8):
    mu = sum(r) / len(r); sd = (sum((x - mu) ** 2 for x in r) / len(r)) ** 0.5; return [(x - mu) / (sd + eps) for x in r]
def rloo_adv(r): G = len(r); return [x - (sum(r) - x) / (G - 1) for x in r]
for group in ([1, 0, 0, 0, 1, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [0] * 8):
    print("rewards", group, "-> GRPO adv", [round(a, 2) for a in grpo_adv(group)][:4], "... RLOO adv", [round(a, 2) for a in rloo_adv(group)][:4], "...")
# a group where every answer is right (or wrong) gives zero advantage: no learning signal. This is why pass-rate calibration matters.
# --- 2. PPO clipped surrogate for one sample: min(rho*A, clip(rho,1-e,1+e)*A), rho = pi_new/pi_old
def ppo_term(rho, A, eps=0.2): return min(rho * A, max(1 - eps, min(1 + eps, rho)) * A)
for rho in (0.7, 1.0, 1.3):
    print(f"rho={rho}: A=+1 -> {ppo_term(rho, 1):+.2f}   A=-1 -> {ppo_term(rho, -1):+.2f}")   # once rho leaves [0.8,1.2] in the helpful direction the gradient is zero
# --- 3. Which KL estimator, used as a per-sample loss term, actually pulls pi towards pi_ref?
# Exact enumeration on a 3-outcome categorical. For a per-sample term f(y; theta) on samples y ~ pi_theta (samples held fixed),
# the expected gradient is sum_y pi(y) * grad_theta f(y; theta); compare it with finite-difference gradients of the true KLs.
TH = [0.4, -0.2, 0.9]; REF = softmax([0.0, 0.5, -0.5]); H = 1e-6
k1 = lambda th, y: math.log(softmax(th)[y] / REF[y])                                    # log pi - log pi_ref
k3 = lambda th, y: REF[y] / softmax(th)[y] - math.log(REF[y] / softmax(th)[y]) - 1.0   # r - log r - 1, r = pi_ref/pi
def grad(f, th):
    out = []
    for k in range(3):
        a = th[:]; b = th[:]; a[k] += H; b[k] -= H; out.append((f(a) - f(b)) / (2 * H))
    return out
def expected_grad(term):
    pi = softmax(TH); g = [0.0] * 3
    for y in range(3):
        gy = grad(lambda th: term(th, y), TH)
        for k in range(3): g[k] += pi[y] * gy[k]
    return g
kl_pi_ref = lambda th: sum(p * math.log(p / q) for p, q in zip(softmax(th), REF))     # KL(pi || pi_ref)
kl_ref_pi = lambda th: sum(q * math.log(q / p) for p, q in zip(softmax(th), REF))     # KL(pi_ref || pi)
show = lambda v: [round(x, 5) for x in v]
print("true grad KL(pi||ref)          ", show(grad(kl_pi_ref, TH)))
print("true grad KL(ref||pi)          ", show(grad(kl_ref_pi, TH)))
print("E[grad k1 term]                ", show(expected_grad(k1)), " <- zero: it does not depend on pi_ref and pulls nowhere in expectation")
print("E[grad k3 term]                ", show(expected_grad(k3)), " <- equals the gradient of KL(ref||pi)")
assert all(abs(x) < 1e-6 for x in expected_grad(k1))
assert all(abs(a - b) < 1e-5 for a, b in zip(expected_grad(k3), grad(kl_ref_pi, TH)))
