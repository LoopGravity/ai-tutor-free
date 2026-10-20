# CRDTs: a G-counter, a PN-counter and an LWW register; merges are commutative, associative and idempotent
import itertools
def g_merge(a, b): return {k: max(a.get(k, 0), b.get(k, 0)) for k in a.keys() | b.keys()}
A = {"A": 3}; B = {"B": 2}; C = {"C": 5, "A": 1}
orders = [g_merge(g_merge(x, y), z) for x, y, z in itertools.permutations([A, B, C])]
print("G-counter value under every merge order:", {sum(o.values()) for o in orders})
print("idempotent (merge with itself):", g_merge(A, A) == A)
def pn_value(p, n): return sum(p.values()) - sum(n.values())
print("PN-counter likes: +5 on A, +2 on B, -1 on B ->", pn_value({"A": 5, "B": 2}, {"B": 1}))
def lww_merge(x, y): return max(x, y)        # (timestamp, replica_id, value): replica id breaks timestamp ties
r1 = (1700000005, "A", "title=Draft"); r2 = (1700000007, "B", "title=Final")
print("LWW register:", lww_merge(r1, r2)[2], "== ", lww_merge(r2, r1)[2])
# RGA-lite: each character gets a unique id (counter, replica); inserts reference the id they follow
def rga(ops):
    seq = []
    for cid, after, ch in sorted(ops, key=lambda o: o[0]):
        i = 0 if after is None else next(j for j, (c, _) in enumerate(seq) if c == after) + 1
        while i < len(seq) and seq[i][0] > cid: i += 1        # concurrent inserts at the same spot: higher id first
        seq.insert(i, (cid, ch))
    return "".join(ch for _, ch in seq)
base = [((1, "A"), None, "H"), ((2, "A"), (1, "A"), "i")]
alice = [((3, "A"), (2, "A"), "!")]; bob = [((3, "B"), (2, "A"), "?")]
print("RGA alice-then-bob:", rga(base + alice + bob), " bob-then-alice:", rga(base + bob + alice))
