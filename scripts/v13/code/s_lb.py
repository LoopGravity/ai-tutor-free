# Load-balancing policies under uneven request costs: random, round-robin, least-connections, power-of-two-choices
import random, heapq
random.seed(7)
SERVERS, REQS, RATE = 10, 50_000, 9.0         # arrival rate 9/unit time, 10 servers of speed 1 -> 90% utilisation
def run(policy):
    busy_until = [0.0] * SERVERS; q = [0] * SERVERS; t = 0.0; rr = 0; waits = []
    for _ in range(REQS):
        t += random.expovariate(RATE)
        cost = random.choice([0.2] * 9 + [8.0])   # 10% of requests are 40x heavier (e.g., long LLM generations)
        if policy == "random": s = random.randrange(SERVERS)
        elif policy == "round_robin": s = rr % SERVERS; rr += 1
        elif policy == "least_loaded": s = min(range(SERVERS), key=lambda i: busy_until[i])
        else: a, b = random.sample(range(SERVERS), 2); s = a if busy_until[a] <= busy_until[b] else b
        start = max(t, busy_until[s]); busy_until[s] = start + cost; waits.append(start - t)
    waits.sort(); return sum(waits) / len(waits), waits[int(len(waits) * 0.99)]
for p in ["random", "round_robin", "power_of_two", "least_loaded"]:
    m, p99 = run(p); print(f"{p:13s} mean wait {m:6.2f}  p99 wait {p99:6.2f}")
