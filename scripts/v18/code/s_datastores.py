# Five access patterns, five engines: key-value, relational join vs denormalised row, graph traversal, vector search
import sqlite3, math

# 1) Key-value: primary-key access only (sessions, carts). O(1), no ad-hoc queries.
kv = {"cart:42": ["sku-1", "sku-9"], "cart:43": []}
print("kv get:", kv["cart:42"])

# 2) Relational: normalised join vs denormalised read (the trade-off the primer calls denormalization)
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE posts(id INTEGER PRIMARY KEY, user_id INTEGER, body TEXT);
INSERT INTO users VALUES (1,'ana'),(2,'bo');
INSERT INTO posts VALUES (1,1,'hello'),(2,2,'hi'),(3,1,'again');
CREATE TABLE feed_denorm(post_id INTEGER, author TEXT, body TEXT);   -- copies the author name into every row
INSERT INTO feed_denorm SELECT p.id, u.name, p.body FROM posts p JOIN users u ON u.id = p.user_id;
""")
print("join   :", db.execute("SELECT p.id,u.name,p.body FROM posts p JOIN users u ON u.id=p.user_id ORDER BY p.id").fetchall())
print("denorm :", db.execute("SELECT * FROM feed_denorm ORDER BY post_id").fetchall())
db.execute("UPDATE users SET name='ana-renamed' WHERE id=1")           # the cost: the copy is now stale
print("stale denorm authors:", sorted({a for _, a, _ in db.execute("SELECT * FROM feed_denorm")}), "vs live join:",
      sorted({n for (n,) in db.execute("SELECT u.name FROM posts p JOIN users u ON u.id=p.user_id")}))

# 3) Graph: friends-of-friends is a traversal, not a join per hop
follows = {"ana": {"bo", "cy"}, "bo": {"di"}, "cy": {"di", "ed"}, "di": set(), "ed": {"ana"}}
def fof(u):
    direct = follows[u]; return sorted({f2 for f in direct for f2 in follows[f]} - direct - {u})
print("friends-of-friends(ana):", fof("ana"))

# 4) Vector: nearest neighbours by cosine similarity (brute force; production systems use ANN indexes such as HNSW)
docs = {"refund policy": (0.9, 0.1, 0.0), "gpu pricing": (0.1, 0.9, 0.1), "invoice dispute": (0.8, 0.2, 0.1)}
def cos(a, b): return sum(x*y for x, y in zip(a, b)) / (math.sqrt(sum(x*x for x in a)) * math.sqrt(sum(y*y for y in b)))
q = (0.85, 0.15, 0.05)
print("top-2 for query:", sorted(docs, key=lambda d: -cos(q, docs[d]))[:2])

# 5) A first-pass chooser: map workload facts to a store family (a conversation starter, not an oracle)
def choose(access, needs_joins, graph_hops, similarity):
    if similarity: return "vector index (or vector column in your main store)"
    if graph_hops > 2: return "graph database"
    if needs_joins: return "relational"
    return "key-value / document" if access == "by-key" else "wide-column (query-first partition keys)"
for case in [("by-key", False, 0, False), ("range", False, 0, False), ("ad-hoc", True, 1, False), ("ad-hoc", True, 4, False), ("n/a", False, 0, True)]:
    print(case, "->", choose(*case))
