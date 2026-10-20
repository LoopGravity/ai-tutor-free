# Kafka design in miniature: append-only segments, offsets, pull consumers, range assignment from the 2011 paper
class Partition:
    def __init__(self, seg_bytes=100): self.segments = [[]]; self.seg_bytes = seg_bytes; self.next_offset = 0; self.size = 0
    def append(self, msg):
        if self.size + len(msg) > self.seg_bytes: self.segments.append([]); self.size = 0
        self.segments[-1].append((self.next_offset, msg)); self.size += len(msg); self.next_offset += 1
        return self.next_offset - 1
    def read(self, offset, max_msgs=3):          # pull: the consumer says where to start; the broker keeps no per-consumer state
        out = [m for seg in self.segments for m in seg if m[0] >= offset]
        return out[:max_msgs]
topic = [Partition() for _ in range(6)]
for i in range(60): topic[i % 6].append(f"page_view user={i%17} ts={1000+i}".encode())
print("partition 0 segments:", len(topic[0].segments), "next offset:", topic[0].next_offset)
print("consumer pulls partition 0 from offset 4:", [o for o, _ in topic[0].read(4)])
def range_assign(partitions, consumers):         # paper: assign partitions j*N .. (j+1)*N-1 to consumer j, N = |P|/|C|
    n, extra = divmod(len(partitions), len(consumers)); out, start = {}, 0
    for j, c in enumerate(sorted(consumers)):
        k = n + (1 if j < extra else 0); out[c] = partitions[start:start + k]; start += k
    return out
print("3 consumers:", range_assign(list(range(6)), ["c1", "c2", "c3"]))
print("c3 leaves -> rebalance:", range_assign(list(range(6)), ["c1", "c2"]))
# throughput sanity check from the paper's producer test (200-byte messages, batch size 50: ~400k msg/s)
msgs_per_s, msg_bytes = 400_000, 200
print(f"{msgs_per_s*msg_bytes*8/1e6:.0f} Mbit/s of payload: close to the 1 Gb link the paper says was nearly saturated")
