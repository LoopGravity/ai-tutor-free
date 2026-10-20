# Inverted index with TF-IDF and BM25 scoring (k1=1.2, b=0.75: Elasticsearch's documented defaults)
import math, re, collections
docs = {1: "raft leader election uses randomized timeouts",
        2: "kafka partitions give ordering per key and consumer groups scale reads",
        3: "consistent hashing with virtual nodes spreads keys across nodes nodes nodes",
        4: "leader based replication sends the log from leader to followers"}
tok = lambda s: re.findall(r"[a-z]+", s.lower())
index = collections.defaultdict(dict)                 # term -> {doc_id: term frequency}  (the postings list)
lengths = {}
for d, text in docs.items():
    ts = tok(text); lengths[d] = len(ts)
    for t in ts: index[t][d] = index[t].get(d, 0) + 1
N = len(docs); avgdl = sum(lengths.values()) / N
print("postings for 'leader':", index["leader"], "  for 'nodes':", index["nodes"])
def tfidf(q):
    s = collections.Counter()
    for t in tok(q):
        for d, tf in index.get(t, {}).items(): s[d] += tf * math.log(N / len(index[t]))
    return s.most_common()
def bm25(q, k1=1.2, b=0.75):
    s = collections.Counter()
    for t in tok(q):
        post = index.get(t, {}); n = len(post)
        idf = math.log(1 + (N - n + 0.5) / (n + 0.5))
        for d, tf in post.items(): s[d] += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * lengths[d] / avgdl))
    return [(d, round(x, 3)) for d, x in s.most_common()]
print("TF-IDF 'leader nodes':", [(d, round(x, 3)) for d, x in tfidf("leader nodes")])
print("BM25   'leader nodes':", bm25("leader nodes"))
print("BM25 term-frequency saturation for one term (tf 1..5):", [round((tf * 2.2) / (tf + 1.2), 2) for tf in range(1, 6)])
