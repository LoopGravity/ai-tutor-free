# Sales-rank style top-K per category (one of the primer's worked designs), exact version plus a streaming heavy-hitter sketch
import heapq, random
from collections import Counter, defaultdict
random.seed(11)
cats = ["books", "toys", "tools"]
orders = [(random.choice(cats), f"sku-{int(random.paretovariate(1.2))}") for _ in range(20_000)]   # skewed: few hot items

# exact: count per (category, item), then keep K best per category with a heap
counts = defaultdict(Counter)
for cat, item in orders: counts[cat][item] += 1
def topk(cat, k=3): return heapq.nlargest(k, counts[cat].items(), key=lambda kv: (kv[1], kv[0]))
for cat in cats: print(cat, topk(cat))

# streaming approximation with bounded memory: Misra-Gries keeps at most m-1 counters and never misses an item above n/m
def misra_gries(stream, m):
    c = {}
    for x in stream:
        if x in c: c[x] += 1
        elif len(c) < m - 1: c[x] = 1
        else:
            for y in list(c):
                c[y] -= 1
                if c[y] == 0: del c[y]
    return c
approx = misra_gries([i for cat, i in orders if cat == "books"], m=6)
exact_books = counts["books"]
n = sum(exact_books.values())
print("candidates:", sorted(approx))
assert all(exact_books[i] <= n / 6 or i in approx for i in exact_books), "an item above n/m was missed"
print("guarantee holds: every item above n/6 is among the", len(approx), "candidates")

# what the primer's rank design needs at scale: MapReduce-style per-day partials merged into a rolling window
days = [Counter({"sku-1": 90, "sku-2": 40}), Counter({"sku-1": 10, "sku-3": 70}), Counter({"sku-2": 55, "sku-3": 20})]
window = sum(days[-2:], Counter())                       # rolling 2-day window = merge the last two partials
print("2-day window:", window.most_common(2))
