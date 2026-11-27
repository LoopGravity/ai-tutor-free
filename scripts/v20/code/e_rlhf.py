# RLHF in five numbers: a Bradley-Terry reward model, the KL-regularised optimum pi* ~ pi_ref * exp(r/beta), and DPO reaching the same policy.
import math, random
random.seed(0)
sig = lambda x: 1.0 / (1.0 + math.exp(-x))
def softmax(th):
    m = max(th); e = [math.exp(t - m) for t in th]; z = sum(e); return [x / z for x in e]
# --- 1. Reward model from pairwise labels. Hidden true reward per response; a human prefers i over j with prob sigmoid(r_i - r_j) (Bradley-Terry).
TRUE_R = [0.0, 0.5, 1.0, 1.5, 2.0]; N = len(TRUE_R)
pairs = []
for _ in range(3000):
    i, j = random.sample(range(N), 2); win, lose = (i, j) if random.random() < sig(TRUE_R[i] - TRUE_R[j]) else (j, i); pairs.append((win, lose))
rm = [0.0] * N
for epoch in range(30):
    for w, l in pairs:
        g = 1.0 - sig(rm[w] - rm[l])                  # gradient of -log sigmoid(r_w - r_l) is -(1 - sigmoid(.)) on r_w, + on r_l
        rm[w] += 0.02 * g; rm[l] -= 0.02 * g
rm = [x - rm[0] for x in rm]                        # reward models are only defined up to a constant; pin the first to 0
print("true reward", TRUE_R); print("learned RM ", [round(x, 2) for x in rm])
# --- 2. KL-regularised objective: maximise E_pi[r] - beta*KL(pi || pi_ref). Closed form: pi*(y) = pi_ref(y) exp(r(y)/beta) / Z.
PI_REF = [0.4, 0.3, 0.15, 0.1, 0.05]; BETA = 1.0
def objective(pi, r=TRUE_R): return sum(p * x for p, x in zip(pi, r)) - BETA * sum(p * math.log(p / q) for p, q in zip(pi, PI_REF))
Z = sum(q * math.exp(x / BETA) for q, x in zip(PI_REF, TRUE_R)); PI_STAR = [q * math.exp(x / BETA) / Z for q, x in zip(PI_REF, TRUE_R)]
th = [math.log(q) for q in PI_REF]                  # gradient ascent on the logits, no closed form used
for _ in range(20000):
    base = objective(softmax(th)); g = []
    for k in range(N):
        t2 = th[:]; t2[k] += 1e-6; g.append((objective(softmax(t2)) - base) / 1e-6)
    th = [x + 0.05 * gk for x, gk in zip(th, g)]
num = softmax(th)
print("closed form pi*", [round(p, 4) for p in PI_STAR]); print("gradient ascent", [round(p, 4) for p in num])
assert max(abs(a - b) for a, b in zip(PI_STAR, num)) < 1e-3
# --- 3. DPO: skip the reward model. Loss on a pair is -log sigmoid(beta*[(log pi_w/pi_ref_w) - (log pi_l/pi_ref_l)]).
# Train on the exact expected loss under Bradley-Terry preferences (every pair, weighted by how often each wins).
def dpo_loss(th):
    lp = [math.log(p) for p in softmax(th)]; tot = 0.0
    for i in range(N):
        for j in range(N):
            if i == j: continue
            w = sig(TRUE_R[i] - TRUE_R[j]) / (N * (N - 1))   # probability that i beats j, per ordered pair
            tot += -w * math.log(sig(BETA * ((lp[i] - math.log(PI_REF[i])) - (lp[j] - math.log(PI_REF[j])))))
    return tot
d = [math.log(q) for q in PI_REF]
for _ in range(6000):
    base = dpo_loss(d); g = []
    for k in range(N):
        t2 = d[:]; t2[k] += 1e-6; g.append((dpo_loss(t2) - base) / 1e-6)
    d = [x - 2.0 * gk for x, gk in zip(d, g)]
dpo = softmax(d); print("DPO policy     ", [round(p, 4) for p in dpo])
print("max |DPO - pi*| =", round(max(abs(a - b) for a, b in zip(dpo, PI_STAR)), 4), "   E[true r]: ref", round(sum(p * x for p, x in zip(PI_REF, TRUE_R)), 3), "-> pi*", round(sum(p * x for p, x in zip(PI_STAR, TRUE_R)), 3))
assert max(abs(a - b) for a, b in zip(dpo, PI_STAR)) < 0.01
# implicit reward: beta*log(pi*/pi_ref) equals r up to the log-partition constant
imp = [BETA * math.log(p / q) for p, q in zip(PI_STAR, PI_REF)]
print("implicit reward minus true reward (should be one constant):", [round(a - b, 4) for a, b in zip(imp, TRUE_R)])
