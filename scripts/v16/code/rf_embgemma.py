# STUDY ONLY. This exercise runs NO embedding model and NO Google model: it uses synthetic vectors made by a seeded
# random generator, to teach two ideas the EmbeddingGemma 2 report relies on: Matryoshka-style truncation (keep the first
# d dimensions, re-normalise) and low-bit quantisation (here: symmetric 4-bit, per block of 32 values).
# Nothing here reproduces the paper's numbers; it only lets you measure the trade-off on toy data.
import math, random

D, N, Q = 256, 300, 30
rng = random.Random(0)

def unit(v):
    n = math.sqrt(sum(x * x for x in v)) or 1.0
    return [x / n for x in v]

# 12 'topics'; each doc = topic centre + noise; coarse structure lives in the FIRST dims (like a Matryoshka-trained model)
centres = [[rng.gauss(0, 1) * (1.0 if i < 64 else 0.35) for i in range(D)] for _ in range(12)]
docs = [unit([c + rng.gauss(0, 0.9) for c in centres[i % 12]]) for i in range(N)]
queries = [(unit([c + rng.gauss(0, 0.9) for c in centres[j % 12]]), j % 12) for j in range(Q)]

def truncate(v, d): return unit(v[:d])
def quant4(v, block=32):
    out = []
    for i in range(0, len(v), block):
        blk = v[i:i + block]; s = (max(abs(x) for x in blk) / 7) or 1.0     # int4 symmetric: -7..7
        out += [round(x / s) * s for x in blk]
    return out
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

def topk(q, ds, k=10): return sorted(range(len(ds)), key=lambda i: -dot(q, ds[i]))[:k]
def recall_vs_full(d, quant=False):
    td = [truncate(x, d) for x in docs]
    if quant: td = [unit(quant4(x)) for x in td]
    hit = tot = 0
    for q, _ in queries:
        gold = set(topk(truncate(q, D), docs)); got = set(topk(truncate(q, d), td))
        hit += len(gold & got); tot += len(gold)
    return hit / tot

for d in (256, 128, 64, 32):
    bytes_f32 = d * 4 * N; bytes_i4 = d // 2 * N
    print(f"dim {d:3}: overlap with full-dim top-10 = {recall_vs_full(d):.2f} | int4 + truncation = {recall_vs_full(d, True):.2f} | index {bytes_f32/1e3:.0f} KB f32 -> {bytes_i4/1e3:.0f} KB int4")
assert recall_vs_full(256) == 1.0 and recall_vs_full(32) <= recall_vs_full(128) + 1e-9
assert recall_vs_full(256, True) > 0.5
print("ok")
