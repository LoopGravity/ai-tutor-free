"""Idempotent batch pipelines: partition-scoped writes, upserts instead of inserts, and a data contract check before publishing.
stdlib sqlite3; the rules follow Airflow's best-practice page (no INSERT on re-run, read and write a specific partition) and dbt incremental models (unique_key)."""
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE raw_orders (day TEXT, order_id TEXT, amount REAL)")
db.executemany("INSERT INTO raw_orders VALUES (?,?,?)", [("2026-12-01", "o1", 10), ("2026-12-01", "o2", 5), ("2026-12-02", "o3", 7), ("2026-12-02", "o3", 7.5)])
db.execute("CREATE TABLE daily_bad (day TEXT, revenue REAL)")
db.execute("CREATE TABLE daily (day TEXT PRIMARY KEY, revenue REAL)")
db.execute("CREATE TABLE orders_dim (order_id TEXT PRIMARY KEY, amount REAL)")

def task_bad(day):                     # appends: a retry doubles the number
    db.execute("INSERT INTO daily_bad SELECT day, SUM(amount) FROM raw_orders WHERE day = ? GROUP BY day", (day,))
def task_good(day):                    # reads only its partition and upserts by key: re-runs give the same result
    db.execute("INSERT INTO daily SELECT day, SUM(amount) FROM raw_orders WHERE day = ? GROUP BY day "
               "ON CONFLICT(day) DO UPDATE SET revenue = excluded.revenue", (day,))
for _ in range(2):                     # the scheduler retries the same logical date
    task_bad("2026-12-01"); task_good("2026-12-01")
bad = db.execute("SELECT SUM(revenue) FROM daily_bad").fetchone()[0]; good = db.execute("SELECT revenue FROM daily WHERE day='2026-12-01'").fetchone()[0]
print(f"after a retry: append-only total {bad}, upsert total {good} (true 15.0)"); assert bad == 30 and good == 15

def incremental_dim():                 # dbt-style incremental model with unique_key=order_id: last write per key wins
    db.execute("INSERT INTO orders_dim SELECT order_id, amount FROM raw_orders WHERE true "
               "ON CONFLICT(order_id) DO UPDATE SET amount = excluded.amount")
incremental_dim(); incremental_dim()
print("orders_dim rows:", db.execute("SELECT * FROM orders_dim ORDER BY order_id").fetchall())
assert db.execute("SELECT COUNT(*) FROM orders_dim").fetchone()[0] == 3

CONTRACT = {"order_id": str, "amount": float}                        # what consumers were promised
def check_contract(rows):
    errs = []
    for i, r in enumerate(rows):
        if set(r) != set(CONTRACT): errs.append((i, "columns", sorted(r)))
        else: errs += [(i, k, type(r[k]).__name__) for k, ty in CONTRACT.items() if not isinstance(r[k], ty) or (ty is float and r[k] < 0)]
    return errs
batch = [{"order_id": "o9", "amount": 3.0}, {"order_id": "o10", "amount": "3,50"}, {"order_id": "o11", "amt": 1.0}]
errs = check_contract(batch); print("contract violations (batch quarantined, not published):", errs); assert len(errs) == 2
