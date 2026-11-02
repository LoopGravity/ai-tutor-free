# One weighted likelihood loss for every data source, in pure Python (no model, no network).
# Idea from "Training Foundation Models with a Single Algorithm": pretraining, midtraining, SFT and a
# MaxRL-style update can all be written as  L = -(1/T) * sum_tokens w * log p(token | prefix),
# where w = 1 on corpus tokens, 1 on SFT answer tokens (0 on prompt tokens), and for RL a correct completion
# gets w = 1/p_hat (p_hat = pass rate over the N samples) and an incorrect one gets 0.
# Token log-probs here are made-up numbers standing in for a model's outputs; no real training happens.
import math, random

def weighted_nll(batch):
    """batch: list of (logps, weights, is_prompt_mask). Token mean over NON-prompt tokens only."""
    num = sum(-w * lp for lps, ws, pm in batch for lp, w, m in zip(lps, ws, pm) if not m)
    t = sum(1 for _, _, pm in batch for m in pm if not m)
    return num / t

def example(kind, logps, n_prompt=0, A=1.0):
    mask = [i < n_prompt for i in range(len(logps))]
    if kind in ("pretrain", "midtrain"): w = [1.0] * len(logps)
    elif kind == "sft": w = [1.0] * len(logps)
    elif kind == "rl": w = [A] * len(logps)                     # response weight A, prompt masked
    return (logps, w, mask)

def maxrl_weight(rewards):
    p_hat = sum(rewards) / len(rewards)
    return [(1 / p_hat if r else 0.0) for r in rewards]          # zero update if nothing was correct

print("MaxRL weights, 1 of 4 correct:", maxrl_weight([0, 0, 1, 0]), "| 2 of 4:", maxrl_weight([1, 0, 1, 0]), "| 0 of 4:", maxrl_weight([0, 0, 0, 0]))
assert maxrl_weight([0, 0, 1, 0]) == [0, 0, 4.0, 0] and sum(maxrl_weight([0, 0, 0, 0])) == 0

SOURCES = {"pretrain": [-2.0, -1.5, -2.2], "midtrain": [-1.0, -1.2, -0.9], "sft": [-1.1, -0.8, -0.7, -0.6], "rl": [-0.9, -0.5, -0.4]}
def make(kind): return example(kind, SOURCES[kind], n_prompt=1 if kind in ("sft", "rl") else 0, A=maxrl_weight([0, 0, 1, 0])[2] if kind == "rl" else 1.0)

def schedule(step, total, kind):                                 # mixture weights lambda_s,t, sum to 1
    if kind == "staged":   return {"pretrain": 1.0} if step < total // 3 else ({"midtrain": 1.0} if step < 2 * total // 3 else {"rl": 1.0})
    if kind == "unified":  # toy schedule (not the paper's): midtraining stays in the mix during RL, decaying linearly
        mid = 0.3 * (1 - step / total); return {"rl": 1 - mid, "midtrain": mid}
for kind in ("staged", "unified"):
    for step in (0, 50, 99):
        lam = schedule(step, 100, kind); assert abs(sum(lam.values()) - 1) < 1e-9
        rng = random.Random(step); srcs = rng.choices(list(lam), weights=list(lam.values()), k=8)
        loss = weighted_nll([make(s) for s in srcs])
        print(f"{kind:8} step {step:2} mixture {lam} loss {loss:.3f}")
# staged training is the special case where all weight sits on ONE source at a time
assert set(schedule(0, 100, "staged")) == {"pretrain"} and len(schedule(50, 100, "unified")) == 2
print("ok")
