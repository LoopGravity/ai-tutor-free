# ChatGPT-scale chat serving in miniature: prefix-cache-aware routing, a token-bucket limiter and Little's law sizing
import hashlib, random, collections
random.seed(4)
SYSTEM_PROMPTS = [f"sys-{i}" for i in range(6)]                # e.g., product surfaces / custom assistants
REPLICAS = 8
def requests(n=20_000):
    for _ in range(n):
        conv = random.randrange(3_000)
        yield conv, SYSTEM_PROMPTS[conv % len(SYSTEM_PROMPTS)]
def simulate(policy, cache_slots=400):
    caches = [collections.OrderedDict() for _ in range(REPLICAS)]; hits = total = 0; rr = 0
    for conv, sysp in requests():
        prefix = f"{sysp}|conv-{conv}"                        # the reusable KV prefix: system prompt + earlier turns
        if policy == "round_robin": r = rr % REPLICAS; rr += 1
        else: r = int(hashlib.md5(f"conv-{conv}".encode()).hexdigest(), 16) % REPLICAS   # sticky by conversation
        c = caches[r]; total += 1
        if prefix in c: hits += 1; c.move_to_end(prefix)
        else:
            c[prefix] = True
            if len(c) > cache_slots: c.popitem(last=False)   # evict least-recently-used prefix
    return hits / total
for p in ("round_robin", "prefix_affinity"): print(f"{p:16s} KV prefix-cache hit rate {simulate(p):.1%}")
class TokenBucket:
    def __init__(self, rate, burst): self.rate, self.cap, self.tokens, self.t = rate, burst, burst, 0.0
    def allow(self, now, cost):
        self.tokens = min(self.cap, self.tokens + (now - self.t) * self.rate); self.t = now
        if self.tokens >= cost: self.tokens -= cost; return True
        return False
tb = TokenBucket(rate=1_000, burst=4_000)                  # tokens per second per org (TPM-style limits)
print("org burst of 6 x 1,000-token requests:", [tb.allow(0.0, 1000) for _ in range(6)])
qps, mean_s = 2_000, 8.0                                     # streaming responses that last ~8 s
print(f"Little's law: {qps} req/s x {mean_s} s = {int(qps*mean_s):,} concurrent streams to hold open")
