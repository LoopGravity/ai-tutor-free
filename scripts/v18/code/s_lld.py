# Low-level design drill: an LRU cache (O(1) get/put) and a parking lot with clear responsibilities. Includes self-checks.
class Node:
    __slots__ = ("k", "v", "prev", "next")
    def __init__(self, k=None, v=None): self.k, self.v, self.prev, self.next = k, v, None, None

class LRUCache:
    def __init__(self, capacity):
        assert capacity > 0
        self.cap, self.map = capacity, {}
        self.head, self.tail = Node(), Node()                     # sentinels remove edge cases
        self.head.next, self.tail.prev = self.tail, self.head
    def _unlink(self, n): n.prev.next, n.next.prev = n.next, n.prev
    def _push_front(self, n): n.next, n.prev = self.head.next, self.head; self.head.next.prev = n; self.head.next = n
    def get(self, k):
        n = self.map.get(k)
        if n is None: return None
        self._unlink(n); self._push_front(n); return n.v
    def put(self, k, v):
        if k in self.map: n = self.map[k]; n.v = v; self._unlink(n); self._push_front(n); return
        if len(self.map) == self.cap:
            lru = self.tail.prev; self._unlink(lru); del self.map[lru.k]
        n = Node(k, v); self.map[k] = n; self._push_front(n)

c = LRUCache(2); c.put("a", 1); c.put("b", 2); c.get("a"); c.put("c", 3)
assert c.get("b") is None and c.get("a") == 1 and c.get("c") == 3
print("LRU ok: evicted 'b', kept 'a' and 'c'")

from enum import Enum
class Size(Enum): MOTORCYCLE = 1; COMPACT = 2; LARGE = 3
class Vehicle:
    def __init__(self, plate, size): self.plate, self.size = plate, size
class Spot:
    def __init__(self, sid, size): self.sid, self.size, self.vehicle = sid, size, None
    def fits(self, v): return self.vehicle is None and self.size.value >= v.size.value
class ParkingLot:
    def __init__(self, spots): self.spots, self.by_plate = spots, {}
    def park(self, v):
        spot = min((s for s in self.spots if s.fits(v)), key=lambda s: (s.size.value, s.sid), default=None)   # smallest spot that fits
        if spot is None: return None
        spot.vehicle = v; self.by_plate[v.plate] = spot; return spot.sid
    def leave(self, plate): spot = self.by_plate.pop(plate); spot.vehicle = None; return spot.sid

lot = ParkingLot([Spot(1, Size.MOTORCYCLE), Spot(2, Size.COMPACT), Spot(3, Size.LARGE)])
assert lot.park(Vehicle("M-1", Size.MOTORCYCLE)) == 1
assert lot.park(Vehicle("C-1", Size.COMPACT)) == 2
assert lot.park(Vehicle("C-2", Size.COMPACT)) == 3          # compact car takes the large spot only when compact is full
assert lot.park(Vehicle("L-1", Size.LARGE)) is None
assert lot.leave("C-1") == 2 and lot.park(Vehicle("C-3", Size.COMPACT)) == 2
print("parking lot ok")
