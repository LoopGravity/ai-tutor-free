# Ranking quality vs calibration, in pure Python (no model, no network, no data download).
# "System One Models Are Not Better Rerankers" separates two questions: (1) does the model ORDER passages well
# (nDCG), and (2) are its probabilities CALIBRATED (ECE), which matters when you cut off a list at p >= 0.5.
# The scores below are synthetic. They show why the two can disagree; they are not results from the paper.
import math

# (probability of 'yes', is_relevant) for 12 passages of one query; model A is over-confident, model B is calibrated
A = [(.99,1),(.98,1),(.97,0),(.96,1),(.95,0),(.94,0),(.93,1),(.92,0),(.91,0),(.90,0),(.88,0),(.85,0)]
B = [(.90,1),(.85,1),(.62,0),(.58,1),(.40,0),(.33,0),(.30,1),(.22,0),(.15,0),(.10,0),(.07,0),(.04,0)]

def ece(pairs, bins=5):
    n, total = len(pairs), 0.0
    for b in range(bins):
        lo, hi = b / bins, (b + 1) / bins
        cell = [(p, y) for p, y in pairs if lo <= p < hi or (b == bins - 1 and p == 1.0)]
        if cell:
            conf = sum(p for p, _ in cell) / len(cell); acc = sum(y for _, y in cell) / len(cell)
            total += len(cell) / n * abs(conf - acc)
    return total

def ndcg_at(pairs, k=10):
    order = sorted(pairs, key=lambda t: -t[0])
    dcg = lambda ys: sum(y / math.log2(i + 2) for i, y in enumerate(ys[:k]))
    ideal = sorted((y for _, y in pairs), reverse=True)
    return dcg([y for _, y in order]) / dcg(ideal)

def f1_at(pairs, thr=0.5):
    tp = sum(1 for p, y in pairs if p >= thr and y); fp = sum(1 for p, y in pairs if p >= thr and not y); fn = sum(1 for p, y in pairs if p < thr and y)
    return 2 * tp / (2 * tp + fp + fn) if tp else 0.0

def temperature(pairs, t):                      # rescale logits, a monotone map: ranking cannot change
    sig = lambda z: 1 / (1 + math.exp(-z)); lg = lambda p: math.log(p / (1 - p))
    return [(sig(lg(min(max(p, 1e-6), 1 - 1e-6)) / t), y) for p, y in pairs]

for name, d in (("A over-confident", A), ("B calibrated   ", B)):
    print(f"{name} nDCG@10={ndcg_at(d):.3f} ECE={ece(d):.3f} F1@0.5={f1_at(d):.2f} kept@0.5={sum(p>=.5 for p,_ in d)}")
best_t = min((t / 2 for t in range(2, 41)), key=lambda t: ece(temperature(A, t)))
A2 = temperature(A, best_t)
print(f"A after temperature scaling (T={best_t}): ECE {ece(A):.3f} -> {ece(A2):.3f}, nDCG {ndcg_at(A):.3f} -> {ndcg_at(A2):.3f}")
assert abs(ndcg_at(A) - ndcg_at(A2)) < 1e-9          # rescaling does not touch ranking quality
assert ece(A2) < ece(A) and ece(B) < ece(A)
assert f1_at(A) != f1_at(B) or sum(p >= .5 for p, _ in A) != sum(p >= .5 for p, _ in B)   # cutoff behaviour differs
print("ok")
