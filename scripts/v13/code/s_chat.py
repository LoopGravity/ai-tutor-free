# Chat at scale: WhatsApp-style connection sizing, Slack-style channel ownership, delivery receipts and offline queues
import collections, bisect, hashlib
concurrent_users = 100_000_000
per_box = 2_000_000                 # WhatsApp's blog (Jan 2012) reported over 2 million TCP connections on one server
print("connection servers at that density:", concurrent_users // per_box, "(plan for 2-3x headroom and failover)")
def h(s): return int(hashlib.sha1(s.encode()).hexdigest(), 16)
ring = sorted((h(f"cs{n}#{i}"), f"cs{n}") for n in range(8) for i in range(50))
owner = lambda ch: ring[bisect.bisect(ring, (h(ch),)) % len(ring)][1]
online = {"ana": "gw1", "ben": "gw2"}; offline_queue = collections.defaultdict(list); status = {}
def send(msg_id, sender, to):
    status[msg_id] = "sent"                                    # one tick: server accepted and persisted it
    for u in to:
        if u in online: status[msg_id] = "delivered"           # two ticks: pushed over the recipient's open connection
        else: offline_queue[u].append(msg_id)                  # stored until the device reconnects, then push-notified
def reconnect(user):
    online[user] = "gw1"; pending = offline_queue.pop(user, []); return pending
send("m1", "ana", ["ben"]); send("m2", "ana", ["cleo"])
print("chat-42 owned by", owner("chat-42"), "| status:", status, "| queued:", dict(offline_queue))
print("cleo reconnects and drains:", reconnect("cleo"))
# per-chat ordering: a monotonically increasing sequence number assigned by the channel's owner
seq = collections.Counter()
def next_seq(ch): seq[ch] += 1; return seq[ch]
print("sequence numbers for chat-42:", [next_seq("chat-42") for _ in range(3)])
