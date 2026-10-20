# Leaderless replication with quorums: when do reads see the latest write?
import random
random.seed(1)
N = 3
def trial(R, W, p_lag=0.5):
    replicas = [0] * N                              # version stored on each replica
    acked = random.sample(range(N), W)              # the write is acknowledged by W replicas...
    for i in acked: replicas[i] = 1
    for i in set(range(N)) - set(acked):            # ...the rest may still be catching up
        if random.random() > p_lag: replicas[i] = 1
    read = random.sample(range(N), R)
    return max(replicas[i] for i in read) == 1      # client takes the newest version it sees
for R, W in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)]:
    ok = sum(trial(R, W) for _ in range(20_000)) / 20_000
    print(f"N={N} R={R} W={W}  R+W>N={R+W>N!s:5}  read sees latest write {ok:6.1%}")
# Leader-follower: replicas lag the leader; read-your-writes routes a user's reads to the leader for a window after they write
lag_s, window_s = 0.8, 2.0
for since_write in (0.1, 0.5, 1.5, 5.0):
    naive_stale = since_write < lag_s                           # always read from a follower
    ryw_target = "leader" if since_write < window_s else "follower"
    ryw_stale = ryw_target == "follower" and since_write < lag_s
    print(f"{since_write:3.1f}s after own write: follower-only stale={naive_stale!s:5}  read-your-writes -> {ryw_target:8s} stale={ryw_stale}")
