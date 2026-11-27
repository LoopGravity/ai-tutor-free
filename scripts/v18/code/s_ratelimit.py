# Token bucket + token-budget (TPM) limiter with estimate-then-reconcile + concurrency cap + priority load shedding. Pure stdlib, injected clock.
class Bucket:
    def __init__(self, rate_per_s, burst): self.rate, self.cap, self.tokens, self.t = rate_per_s, burst, burst, 0.0
    def _fill(self, now): self.tokens = min(self.cap, self.tokens + (now - self.t) * self.rate); self.t = now
    def take(self, n, now):
        self._fill(now)
        if self.tokens >= n: self.tokens -= n; return True, 0.0
        return False, (n - self.tokens) / self.rate          # seconds to put in a Retry-After header
    def refund(self, n, now): self._fill(now); self.tokens = min(self.cap, self.tokens + n)

class TokenBudget:
    """Admission by estimated tokens; settle with the real usage after the model answers."""
    def __init__(self, tpm): self.b = Bucket(tpm / 60, tpm)
    def admit(self, est_in, max_out, now): return self.b.take(est_in + max_out, now)     # reserve the worst case
    def settle(self, est_in, max_out, actual_in, actual_out, now): self.b.refund(est_in + max_out - actual_in - actual_out, now)

class Concurrency:
    def __init__(self, n): self.n, self.cur = n, 0
    def enter(self):
        if self.cur >= self.n: return False
        self.cur += 1; return True
    def leave(self): self.cur -= 1

def shed(priority, load):
    """Fleet-level shedding: drop low classes first as load rises (load in 0..1)."""
    limits = {"critical": 1.00, "interactive": 0.90, "batch": 0.70}
    return load <= limits[priority]

# two tenants share a 60k tokens-per-minute pool: a noisy batch tenant vs a small interactive tenant
tenants = {"batch": TokenBudget(30_000), "chat": TokenBudget(30_000)}   # per-tenant slices keep the noisy one from starving the other
log = {"batch": [0, 0], "chat": [0, 0]}
for sec in range(60):
    for name, est, mx in (("batch", 2000, 2000), ("chat", 300, 200)):
        ok, wait = tenants[name].admit(est, mx, float(sec))
        log[name][0 if ok else 1] += 1
        if ok: tenants[name].settle(est, mx, est, int(mx * 0.4), float(sec))     # answers were shorter than max_tokens
print("admitted/rejected in 60 s ->", log)
small = TokenBudget(6000)                                               # 100 tokens/s, burst 6000
print("first big request :", small.admit(2000, 2000, 0.0))
print("second big request:", small.admit(2000, 2000, 0.0), "<- (False, seconds to wait): put this in Retry-After")
c = Concurrency(2); print("concurrency:", [c.enter() for _ in range(3)])
print("shed at 0.8 load:", {p: shed(p, 0.8) for p in ("critical", "interactive", "batch")}, "| at 0.95:", {p: shed(p, 0.95) for p in ("critical", "interactive", "batch")})
