"""MapReduce in one file: map, combine, partition (shuffle), sort, reduce - with parallel map workers and a re-executed failed task.
Pure Python (multiprocessing optional). Mirrors the word-count example in Dean and Ghemawat (OSDI 2004)."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import zlib

DOCS = {"d1": "the cat sat on the mat", "d2": "the dog sat", "d3": "a cat and a dog", "d4": "the end"}
R = 3                                                    # number of reduce partitions

def map_fn(doc_id, text):                                # map: (k1, v1) -> list of (k2, v2)
    for w in text.split(): yield w, 1
def combine(pairs):                                      # combiner: local pre-aggregation before the shuffle
    acc = defaultdict(int)
    for k, v in pairs: acc[k] += v
    return list(acc.items())
def partition(key): return zlib.crc32(key.encode()) % R   # hash(key) mod R, stable across processes
def reduce_fn(key, values): return key, sum(values)

FAILED_ONCE = {"d3"}                                     # simulate a worker crash on its first attempt
def run_map_task(doc_id, attempt=0):
    if doc_id in FAILED_ONCE and attempt == 0: raise RuntimeError(f"worker died on {doc_id}")
    out = [[] for _ in range(R)]
    for k, v in combine(map_fn(doc_id, DOCS[doc_id])): out[partition(k)].append((k, v))
    return out                                           # R intermediate files, one per reducer

def mapreduce(use_combiner=True):
    intermediate, retries = [], 0
    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = {d: pool.submit(run_map_task, d) for d in DOCS}
        for d, f in futs.items():
            try: intermediate.append(f.result())
            except RuntimeError: retries += 1; intermediate.append(run_map_task(d, attempt=1))   # master re-executes the task
    out = {}
    for r in range(R):                                   # shuffle: reducer r pulls partition r from every map output
        groups = defaultdict(list)
        for part in intermediate:
            for k, v in part[r]: groups[k].append(v)
        for k in sorted(groups): out.update([reduce_fn(k, groups[k])])
    shuffled = sum(len(part[r]) for part in intermediate for r in range(R))
    return out, retries, shuffled

counts, retries, shuffled = mapreduce()
raw_pairs = sum(len(t.split()) for t in DOCS.values())
print("counts:", dict(sorted(counts.items())))
print(f"map tasks re-executed: {retries}; pairs shuffled with combiner: {shuffled} (without: {raw_pairs})")
assert counts["the"] == 4 and counts["cat"] == 2 and counts["a"] == 2 and retries == 1 and shuffled < raw_pairs
