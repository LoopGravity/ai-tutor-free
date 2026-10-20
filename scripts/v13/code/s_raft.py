# Raft-style leader election: why randomised election timeouts avoid repeated split votes
import random
random.seed(3)
def election(n, timeout_ms):
    """Each follower times out after its timeout; the first to time out asks for votes.
    If another node times out before the first candidate's RequestVote reaches it (one-way delay ~5 ms), votes split."""
    t = sorted(timeout_ms() for _ in range(n))
    return t[1] - t[0] > 5            # clear winner if the earliest node beats the next by more than the message delay
def rounds_until_leader(n, timeout_ms, max_rounds=50):
    for r in range(1, max_rounds + 1):
        if election(n, timeout_ms): return r
    return max_rounds
fixed = lambda: 150 + random.gauss(0, 2)            # everyone uses ~150 ms (only clock jitter differs)
randomized = lambda: random.uniform(150, 300)       # Raft paper's example interval: 150-300 ms
for name, f in [("fixed 150ms", fixed), ("random 150-300ms", randomized)]:
    rs = [rounds_until_leader(5, f) for _ in range(2000)]
    first = sum(r == 1 for r in rs) / len(rs)
    print(f"{name:17s} leader in first round {first:6.1%}  mean rounds {sum(rs)/len(rs):5.2f} (capped at 50)")
# Commit rule: an entry is committed once a majority of the 5 servers have stored it
acks = {"S1": True, "S2": True, "S3": True, "S4": False, "S5": False}
print("entry committed:", sum(acks.values()) >= 3)
