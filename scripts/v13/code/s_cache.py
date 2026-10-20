# Cache-aside with TTL, and a cache stampede with and without a lease / single-flight guard
import threading, time
class DB:
    def __init__(self): self.reads = 0; self.lock = threading.Lock()
    def get(self, k):
        with self.lock: self.reads += 1
        time.sleep(0.05); return f"value-of-{k}"
class Cache:
    def __init__(self): self.d = {}; self.leases = {}; self.lock = threading.Lock()
    def get(self, k):
        v = self.d.get(k); return v[0] if v and v[1] > time.time() else None
    def set(self, k, v, ttl=30): self.d[k] = (v, time.time() + ttl)
def read(cache, db, k, use_lease):
    v = cache.get(k)
    if v is not None: return v
    if not use_lease: v = db.get(k); cache.set(k, v); return v
    with cache.lock:
        holder = k not in cache.leases
        if holder: cache.leases[k] = threading.Event()
        ev = cache.leases[k]
    if holder:                                  # only the lease holder refills the cache
        v = db.get(k); cache.set(k, v); ev.set(); del cache.leases[k]; return v
    ev.wait(); return cache.get(k)              # everyone else waits briefly, then reads the cache
for use_lease in (False, True):
    db, cache = DB(), Cache()
    ts = [threading.Thread(target=read, args=(cache, db, "hot-key", use_lease)) for _ in range(200)]
    [t.start() for t in ts]; [t.join() for t in ts]
    print(f"lease={use_lease!s:5}  200 concurrent misses on one hot key -> {db.reads} database reads")
# write path for cache-aside: update the database, then DELETE (not set) the cache entry
db_row = {"price": 10}; cache = Cache(); cache.set("price", 10)
db_row["price"] = 12; cache.d.pop("price", None)
print("after update + invalidate, next read misses and refills:", cache.get("price"), "->", db_row["price"])
