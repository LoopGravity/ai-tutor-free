# A price-time-priority limit order book with a deterministic, single-threaded matching engine and an event log
import heapq, itertools
class Book:
    def __init__(self): self.bids, self.asks, self.seq, self.trades = [], [], itertools.count(), []
    def submit(self, side, price, qty, oid):
        book, opp = (self.bids, self.asks) if side == "buy" else (self.asks, self.bids)
        crosses = (lambda p: p <= price) if side == "buy" else (lambda p: p >= price)
        while qty and opp:
            key, s, rq, roid = opp[0]; rp = key if side == "buy" else -key
            if not crosses(rp): break
            fill = min(qty, rq); self.trades.append((roid, oid, rp, fill)); qty -= fill
            if fill == rq: heapq.heappop(opp)
            else: opp[0] = (key, s, rq - fill, roid)
        if qty: heapq.heappush(book, (-price if side == "buy" else price, next(self.seq), qty, oid))
events = [("sell", 101, 5, "s1"), ("sell", 100, 3, "s2"), ("buy", 99, 4, "b1"), ("sell", 100, 2, "s3"), ("buy", 100, 4, "b2"), ("buy", 102, 5, "b3")]
book = Book()
for e in events: book.submit(*e)
print("trades (maker, taker, price, qty):", book.trades)
print("best bid:", -book.bids[0][0] if book.bids else None, " best ask:", book.asks[0][0] if book.asks else None)
replay = Book()                                   # same input log -> same output: the basis for hot standbys and audits
for e in events: replay.submit(*e)
print("replay identical:", replay.trades == book.trades)
