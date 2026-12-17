"""Multi-tenant isolation in a pooled database, plus per-tenant rate limits against noisy neighbours. stdlib sqlite3 only.
sqlite has no row-level security, so the 'policy' is enforced by a repository layer; PostgreSQL can enforce the same rule in the database with RLS."""
import sqlite3, time

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE docs (tenant_id TEXT NOT NULL, id INTEGER, body TEXT, PRIMARY KEY (tenant_id, id))")
db.executemany("INSERT INTO docs VALUES (?,?,?)", [("acme", 1, "acme roadmap"), ("acme", 2, "acme pricing"), ("globex", 1, "globex secrets")])

class TenantRepo:                                   # every query is forced through a tenant-scoped API
    def __init__(self, conn, tenant): self.c, self.t = conn, tenant
    def get(self, doc_id):
        return self.c.execute("SELECT body FROM docs WHERE tenant_id = ? AND id = ?", (self.t, doc_id)).fetchone()
    def search(self, word):
        return [r[0] for r in self.c.execute("SELECT body FROM docs WHERE tenant_id = ? AND body LIKE ?", (self.t, f"%{word}%"))]

def unsafe_get(conn, doc_id):                       # the classic bug: id alone is not unique across tenants
    return conn.execute("SELECT body FROM docs WHERE id = ?", (doc_id,)).fetchall()

acme = TenantRepo(db, "acme")
print("acme get(1):", acme.get(1), "| acme search('secrets'):", acme.search("secrets"))
print("unsafe get(1) returns:", unsafe_get(db, 1))
assert acme.get(1) == ("acme roadmap",) and acme.search("secrets") == [] and len(unsafe_get(db, 1)) == 2

# Equivalent rule in PostgreSQL (from the row security docs pattern; run in psql, not here):
PG_RLS = """ALTER TABLE docs ENABLE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation ON docs USING (tenant_id = current_setting('app.tenant_id'));"""

class TokenBucket:                                   # per-tenant limiter: one tenant's burst cannot starve the rest
    def __init__(self, rate, burst): self.rate, self.cap, self.tokens, self.t = rate, burst, burst, 0.0
    def allow(self, now):
        self.tokens = min(self.cap, self.tokens + (now - self.t) * self.rate); self.t = now
        if self.tokens >= 1: self.tokens -= 1; return True
        return False
def simulate(per_tenant):
    shared = TokenBucket(10, 10); buckets = {t: TokenBucket(5, 5) for t in ("acme", "globex")}
    served = {"acme": 0, "globex": 0}
    for tick in range(20):                            # 1 second in 50 ms ticks; each tick acme fires 9 requests before globex's 1
        now = tick * 0.05
        for tenant in ["acme"] * 9 + ["globex"]:
            ok = buckets[tenant].allow(now) if per_tenant else shared.allow(now)
            served[tenant] += ok
    return served
s_shared, s_tenant = simulate(False), simulate(True)
print("shared limiter served:", s_shared, "| per-tenant limiters served:", s_tenant)
assert s_shared["globex"] <= 1 and s_tenant["globex"] >= 9   # shared: the noisy neighbour drains the bucket first
