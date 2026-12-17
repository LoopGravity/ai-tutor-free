"""An open table format in miniature (the Iceberg/Delta idea): immutable data files, snapshots that list them,
and a single metadata pointer swapped atomically with optimistic concurrency. Time travel and a lost-update check. Pure Python."""
import threading

class Table:
    def __init__(self):
        self.files = {}                          # immutable "Parquet" files: name -> rows
        self.snapshots = {0: []}                 # snapshot id -> list of file names
        self.current = 0                         # the metadata pointer (in Iceberg: the catalog's pointer to a metadata file)
        self._lock = threading.Lock()            # stands in for the catalog's atomic compare-and-swap
    def scan(self, snapshot=None): return [r for f in self.snapshots[self.current if snapshot is None else snapshot] for r in self.files[f]]
    def commit(self, base, add=(), remove=()):   # optimistic: build the new snapshot from `base`, then CAS the pointer
        with self._lock:
            if self.current != base: return False                       # someone committed first: caller must retry on the new base
            new_id = max(self.snapshots) + 1
            self.snapshots[new_id] = [f for f in self.snapshots[base] if f not in remove] + list(add)
            self.current = new_id; return True
    def write(self, name, rows): self.files[name] = list(rows); return name

t = Table()
t.commit(0, add=[t.write("f1", [("o1", 10), ("o2", 20)])])
t.commit(1, add=[t.write("f2", [("o3", 30)])])
print("current rows:", t.scan(), "| as of snapshot 1:", t.scan(1))
assert t.scan(1) == [("o1", 10), ("o2", 20)] and len(t.scan()) == 3          # time travel reads an old snapshot

# Two writers start from the same base. The second must notice and retry, otherwise its commit would drop the first's rows.
base = t.current
a_ok = t.commit(base, add=[t.write("fa", [("o4", 40)])])
b_ok = t.commit(base, add=[t.write("fb", [("o5", 50)])])                   # stale base -> rejected
if not b_ok: b_ok = t.commit(t.current, add=["fb"])                          # retry on the new current snapshot
print("writer A ok:", a_ok, "| writer B ok after retry:", b_ok, "| rows:", sorted(r[0] for r in t.scan()))
assert {"o4", "o5"} <= {r[0] for r in t.scan()}

# Upsert = rewrite affected files and swap them in one commit (copy-on-write). Readers never see a half-written state.
old = "f1"; t.commit(t.current, add=[t.write("f1b", [("o1", 11), ("o2", 20)])], remove=[old])
assert ("o1", 11) in t.scan() and ("o1", 10) not in t.scan() and ("o1", 10) in t.scan(1)
print("after copy-on-write update, snapshots kept:", len(t.snapshots), "(expire old ones to reclaim storage)")
