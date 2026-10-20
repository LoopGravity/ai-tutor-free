# Consistent hashing with virtual nodes vs naive hash(key) % N
import bisect, hashlib, statistics
def h(s): return int(hashlib.md5(s.encode()).hexdigest(), 16)
class Ring:
    def __init__(self, nodes, vnodes):
        self.vnodes = vnodes; self.ring = []
        for n in nodes: self.add(n)
    def add(self, node):
        for i in range(self.vnodes): bisect.insort(self.ring, (h(f"{node}#{i}"), node))
    def lookup(self, key):
        i = bisect.bisect(self.ring, (h(key),)) % len(self.ring)
        return self.ring[i][1]
keys = [f"user:{i}" for i in range(100_000)]
nodes = [f"node{i}" for i in range(10)]
for v in (1, 10, 200):
    r = Ring(nodes, v); load = {n: 0 for n in nodes}
    for k in keys: load[r.lookup(k)] += 1
    print(f"vnodes={v:3d}  keys per node: min {min(load.values()):6d} max {max(load.values()):6d}  stdev {statistics.pstdev(load.values()):7.0f}")
r = Ring(nodes, 200); before = {k: r.lookup(k) for k in keys}; r.add("node10")
moved = sum(before[k] != r.lookup(k) for k in keys)
print(f"add 11th node, ring: {moved/len(keys):.1%} of keys move (ideal 1/11 = {1/11:.1%})")
moved_mod = sum(h(k) % 10 != h(k) % 11 for k in keys)
print(f"add 11th node, hash % N: {moved_mod/len(keys):.1%} of keys move")
