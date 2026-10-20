# Payments: authorize -> capture -> settle, a double-entry ledger, and idempotency keys so retries never double charge
import collections
ledger = []                                         # (txn, account, debit, credit) rows; every txn must balance
def post(txn, entries):
    assert sum(d for _, d, _ in entries) == sum(c for _, _, c in entries), "unbalanced"
    ledger.extend((txn, a, d, c) for a, d, c in entries)
idem, psp_calls, state = {}, [], {}
def charge(key, amount):
    if key in idem: return idem[key]                # Pre-RPC check (Airbnb's Orpheus pattern): replay the stored result
    idem[key] = {"status": "in_progress"}           # recorded in the same DB transaction as the request
    psp_calls.append(("authorize", amount))         # the only network call (RPC phase)
    result = {"status": "authorized", "amount": amount}
    idem[key] = result; state[key] = "AUTHORIZED"   # Post-RPC: persist the outcome (an authorization is a hold, not money moved)
    return result
def capture(key):
    if state.get(key) != "AUTHORIZED": return "rejected: " + state.get(key, "unknown")
    a = idem[key]["amount"]; state[key] = "CAPTURED"
    post(key + ":capture", [("receivable_from_psp", a, 0), ("guest_funds_held", 0, a)]); return "captured"
def settle(key, fee):
    a = idem[key]["amount"]; state[key] = "SETTLED"
    post(key + ":settle", [("cash", a - fee, 0), ("processing_fees", fee, 0), ("receivable_from_psp", 0, a)]); return "settled"
charge("booking-77", 250_00); charge("booking-77", 250_00)   # network timeout, client retries with the same key
print("PSP authorize calls:", len(psp_calls))
print(capture("booking-77"), "|", capture("booking-77"), "|", settle("booking-77", 7_50))
bal = collections.Counter()
for _, a, d, c in ledger: bal[a] += d - c
print("ledger balances in cents (debit +, credit -):", {k: v for k, v in bal.items() if v})
print("debits == credits:", sum(d for *_, d, _ in ledger) == sum(c for *_, c in ledger))
