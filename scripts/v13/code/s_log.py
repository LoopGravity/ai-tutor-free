# A partitioned log with consumer groups, at-least-once delivery and an idempotent consumer
import zlib
P = 4
log = [[] for _ in range(P)]
def produce(key, value): p = zlib.crc32(key.encode()) % P; log[p].append((key, value)); return p
for i in range(12): produce(f"order-{i%3}", f"event-{i}")
for p in range(P): print(f"partition {p}: {[v for _, v in log[p]]}")
# each key lands in exactly one partition, so per-key order is preserved
def assign(consumers):   # range assignment: each partition goes to exactly one consumer in the group
    return {c: [p for p in range(P) if p % len(consumers) == i] for i, c in enumerate(consumers)}
print("group 'billing' with 2 consumers:", assign(["c1", "c2"]))
print("group 'billing' with 5 consumers:", assign(["c1", "c2", "c3", "c4", "c5"]), "<- c5 idle: parallelism is capped by partitions")
# at-least-once: consumer processes then commits the offset; a crash between the two causes redelivery
processed, seen, committed, deliveries = [], set(), 0, 0
part = log[[p for p in range(P) if log[p]][0]]
for attempt in range(2):
    for off in range(committed, len(part)):
        key, val = part[off]; deliveries += 1
        if val not in seen: processed.append(val); seen.add(val)    # idempotent: dedupe by event id
        if attempt == 0 and off == 1: break                           # crash before committing offsets 0..1
    else: committed = len(part); continue
    print("crashed after processing offsets 0-1 without committing; restarting from offset", committed)
print(f"{deliveries} deliveries for {len(part)} events; side effects applied once each:", processed)
