# Real-time fan-out: channel servers own channels via consistent hashing; gateway servers hold client websockets
import bisect, hashlib, collections
def h(s): return int(hashlib.sha1(s.encode()).hexdigest(), 16)
class Ring:
    def __init__(self, nodes, v=64): self.r = sorted((h(f"{n}#{i}"), n) for n in nodes for i in range(v))
    def owner(self, k): return self.r[bisect.bisect(self.r, (h(k),)) % len(self.r)][1]
channel_servers = Ring([f"cs{i}" for i in range(4)])
gateways = {"gw-us": ["alice", "bob"], "gw-eu": ["chloe", "dan", "eve"]}
members = {"#launch": ["alice", "bob", "chloe", "dan"], "#random": ["eve", "alice"]}
subs = collections.defaultdict(set)                  # channel -> gateways with at least one online member
for gw, users in gateways.items():
    for ch, m in members.items():
        if set(users) & set(m): subs[ch].add(gw)
def send(ch, text):
    cs = channel_servers.owner(ch); hops = []
    for gw in sorted(subs[ch]):                      # channel server -> each subscribed gateway once
        for u in gateways[gw]:
            if u in members[ch]: hops.append(f"{gw}->{u}")
    return cs, hops
cs, hops = send("#launch", "ship it")
print(f"#launch owned by {cs}; {len(subs['#launch'])} gateway hops, {len(hops)} websocket pushes: {hops}")
# presence: a user is online while heartbeats keep arriving; TTL expiry marks them away
last_beat = {"alice": 100.0, "bob": 70.0}; TTL = 30
print({u: ("online" if 105 - t <= TTL else "away") for u, t in last_beat.items()})
# connection budgeting: concurrent connections / connections per gateway host
concurrent, per_host = 5_000_000, 250_000
print("gateway hosts needed (at 60% target utilisation):", -(-concurrent // int(per_host * 0.6)))
