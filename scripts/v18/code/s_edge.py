# A tiny edge: service registry with heartbeat TTL, path-prefix routing, health-aware least-connections, and model fallback
import itertools

class Registry:
    """Service discovery: instances heartbeat; entries expire after ttl so dead instances stop receiving traffic."""
    def __init__(self, ttl): self.ttl, self.seen = ttl, {}
    def heartbeat(self, svc, addr, now): self.seen[(svc, addr)] = now
    def healthy(self, svc, now): return sorted(a for (s, a), t in self.seen.items() if s == svc and now - t <= self.ttl)

class Proxy:
    """Reverse proxy: one public entry point, routes by path prefix, balances across healthy instances."""
    def __init__(self, registry, routes): self.reg, self.routes, self.inflight = registry, routes, {}
    def handle(self, path, now):
        for prefix, svc in self.routes:                     # longest-prefix wins because routes are sorted by length
            if path.startswith(prefix):
                pool = self.reg.healthy(svc, now)
                if not pool: return 503, f"{svc}: no healthy instance"
                pick = min(pool, key=lambda a: (self.inflight.get(a, 0), a))   # least outstanding requests
                self.inflight[pick] = self.inflight.get(pick, 0) + 1
                return 200, f"{svc} -> {pick}"
        return 404, "no route"

reg = Registry(ttl=10)
for t in (0, 5):                                              # two chat instances and one embeddings instance heartbeat
    reg.heartbeat("chat", "10.0.0.1:8000", t); reg.heartbeat("chat", "10.0.0.2:8000", t); reg.heartbeat("embed", "10.0.1.1:8000", t)
proxy = Proxy(reg, sorted([("/v1/chat", "chat"), ("/v1/embeddings", "embed")], key=lambda r: -len(r[0])))
for i in range(4): print("t=6", proxy.handle("/v1/chat/completions", 6))
reg.heartbeat("chat", "10.0.0.1:8000", 14)                     # instance .2 stops heartbeating at t=5
print("t=16 healthy chat:", reg.healthy("chat", 16))
print("t=16", proxy.handle("/v1/chat/completions", 16), proxy.handle("/v1/unknown", 16))
print("t=40", proxy.handle("/v1/embeddings", 40))              # everything expired -> 503, the signal to alert and fail over

# LLM gateway = reverse proxy with a model-aware route table and ordered fallback
MODEL_ROUTES = {"fast": ["small-eu", "small-us"], "smart": ["large-eu", "large-us"]}
down = {"large-eu"}
def route_model(alias):
    for backend in MODEL_ROUTES[alias]:
        if backend not in down: return backend
    return None
print("smart ->", route_model("smart"), "| fast ->", route_model("fast"))
