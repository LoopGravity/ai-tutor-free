# A network partition splits 5 replicas into {A,B,C} and {D,E}. Compare a CP (majority quorum) and an AP (accept locally, merge later) register.
MAJORITY = 3
sides = {"left": ["A", "B", "C"], "right": ["D", "E"]}
def cp_write(side, value, store):
    if len(sides[side]) >= MAJORITY:
        for r in sides[side]: store[r] = value
        return "ok"
    return "rejected: no majority (unavailable)"
store = {r: ("v0", 0) for r in "ABCDE"}
print("CP left :", cp_write("left", ("x=1", 1), store))
print("CP right:", cp_write("right", ("x=2", 2), store))
# AP: both sides accept writes; on heal, last-writer-wins by timestamp silently drops one of them
ap = {r: ("v0", 0) for r in "ABCDE"}
for r in sides["left"]: ap[r] = ("cart=[book]", 10)
for r in sides["right"]: ap[r] = ("cart=[pen]", 11)
winner = max(ap.values(), key=lambda v: v[1])
print("AP heal with LWW ->", winner[0], "(the 'book' add is lost)")
# a better AP merge for carts: union the sets (what Dynamo's shopping cart did with application-level merges)
merged = sorted({"book"} | {"pen"})
print("AP heal with set-union merge ->", merged)
# PACELC: even with no partition, stronger consistency costs latency (wait for a quorum in another zone)
rtt_ms = {"same-zone": 1, "cross-zone": 2, "cross-region": 70}
print("Else-branch (no partition): sync write to cross-region quorum adds ~", rtt_ms["cross-region"], "ms per write; async replication adds 0 ms but risks stale reads")
