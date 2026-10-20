# Sizing RAG over 100M documents, then a sharded top-k search with a merge step (toy vectors)
import math, random, heapq
docs = 100_000_000; chunks_per_doc = 8; dim = 1024
vecs = docs * chunks_per_doc
fp32_tb = vecs * dim * 4 / 1e12
pq_tb = vecs * 64 / 1e12                                     # product quantisation: 64 bytes per vector
print(f"{vecs/1e9:.1f}B chunks: float32 {fp32_tb:,.1f} TB, PQ(64B) {pq_tb:.2f} TB (+ raw text and metadata)")
hnsw_tb = fp32_tb * 1.3                                      # in-memory graph index: vectors plus ~30% graph links (assumption)
shards = math.ceil(hnsw_tb * 1e12 / 200e9)                  # ~200 GB of index per shard host (assumption)
qps, per_shard_qps = 3_000, 1_000                            # every query fans out to every shard
print(f"in-memory HNSW ~{hnsw_tb:.1f} TB -> {shards} shards x {math.ceil(qps/per_shard_qps)} replicas for {qps} QPS")
print(f"PQ-compressed or SSD-resident (DiskANN-style) index: ~{math.ceil(pq_tb*1e12/200e9)} host(s) of RAM, more SSD")
random.seed(0); D = 16
def rnd(): v = [random.gauss(0, 1) for _ in range(D)]; n = math.sqrt(sum(x * x for x in v)); return [x / n for x in v]
corpus = [(f"doc{i}", rnd(), {"tenant": "acme" if i % 3 else "globex"}) for i in range(6_000)]
SH = 6; shard_data = [corpus[i::SH] for i in range(SH)]
q = rnd(); dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def search_shard(s, k, tenant):                             # filter by tenant BEFORE ranking: permission-aware retrieval
    return heapq.nlargest(k, ((dot(q, v), d) for d, v, m in shard_data[s] if m["tenant"] == tenant))
partial = [search_shard(s, 5, "acme") for s in range(SH)]   # scatter to every shard in parallel
top = heapq.nlargest(5, (x for p in partial for x in p))    # gather and merge
exact = heapq.nlargest(5, ((dot(q, v), d) for d, v, m in corpus if m["tenant"] == "acme"))
print("merged top-5 == exact top-5:", [d for _, d in top] == [d for _, d in exact])
