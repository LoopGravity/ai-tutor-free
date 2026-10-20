# URL shortener: the Bitly-style drill (100M new URLs/month, 10:1 read:write, 5 years) and base62 codes
writes_month = 100_000_000; read_ratio = 10; years = 5
SEC_MONTH = 30 * 24 * 3600
w_qps = writes_month / SEC_MONTH; r_qps = w_qps * read_ratio
total = writes_month * 12 * years
print(f"writes {w_qps:,.1f}/s  reads {r_qps:,.0f}/s  (peak x3: {r_qps*3:,.0f}/s)")
print(f"URLs stored after {years} years: {total/1e9:.0f} billion")
row_bytes = 500                                       # long URL + code + owner + timestamps + overhead
print(f"storage: {total*row_bytes/1e12:.1f} TB raw, {total*row_bytes*3/1e12:.1f} TB with 3 replicas")
print(f"read bandwidth: {r_qps*row_bytes/1e3:,.0f} KB/s; cache the hot 20% of daily reads -> {r_qps*86400*0.2*row_bytes/1e9:.1f} GB of cache")
ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
for n in (6, 7): print(f"base62 length {n}: {62**n/1e9:,.1f} billion codes")
def encode(i):
    s = ""
    while True:
        i, r = divmod(i, 62); s = ALPHABET[r] + s
        if i == 0: return s
def decode(s):
    n = 0
    for ch in s: n = n * 62 + ALPHABET.index(ch)
    return n
# ID allocation: each app server leases a block of 1,000 ids from a counter so there is no global lock per request
class Allocator:
    def __init__(self): self.next_block = 0
    def lease(self, size=1000): start = self.next_block; self.next_block += size; return iter(range(start, start + size))
alloc = Allocator(); server_a = alloc.lease(); server_b = alloc.lease()
ids = [next(server_a), next(server_b), next(server_a)]
print("ids:", ids, "codes:", [encode(i + 3_500_000_000) for i in ids], "round-trip ok:", decode(encode(123456789)) == 123456789)
