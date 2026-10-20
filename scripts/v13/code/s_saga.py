# Order saga with compensations, a transactional outbox and idempotency keys
import uuid
db = {"orders": {}, "outbox": [], "idem": {}}
def place_order(idem_key, item, amount):
    if idem_key in db["idem"]: return db["idem"][idem_key]            # retry of the same request: same answer, no new order
    oid = f"o-{len(db['orders'])+1}"
    db["orders"][oid] = {"item": item, "amount": amount, "state": "PENDING"}   # these three writes happen
    db["outbox"].append({"type": "OrderCreated", "order": oid})                 # in ONE local transaction
    db["idem"][idem_key] = oid
    return oid
def step_payment(o, fail):  return "fail" if fail else "ok"
def step_inventory(o, fail): return "fail" if fail else "ok"
def run_saga(oid, fail_inventory):
    log = []
    if step_payment(oid, False) == "ok": log.append("payment.authorized")
    if step_inventory(oid, fail_inventory) == "ok":
        log.append("inventory.reserved"); db["orders"][oid]["state"] = "CONFIRMED"
    else:
        log.append("inventory.failed -> compensate: payment.void")       # undo completed steps in reverse order
        db["orders"][oid]["state"] = "CANCELLED"
    return log
k = str(uuid.UUID(int=42))
o1 = place_order(k, "lamp", 40); o1_retry = place_order(k, "lamp", 40)
print("client retried with the same idempotency key ->", o1, o1_retry, "orders:", len(db["orders"]))
print(o1, run_saga(o1, fail_inventory=False), db["orders"][o1]["state"])
o2 = place_order(str(uuid.UUID(int=43)), "desk", 300)
print(o2, run_saga(o2, fail_inventory=True), db["orders"][o2]["state"])
relay = [e for e in db["outbox"]]; db["outbox"].clear()
print("outbox relay published:", relay)
