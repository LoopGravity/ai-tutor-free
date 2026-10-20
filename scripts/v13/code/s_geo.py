# Geohash encoding and a proximity search: prefix buckets + neighbour cells vs brute force
import math, random
B32 = "0123456789bcdefghjkmnpqrstuvwxyz"
def geohash(lat, lon, precision=9):
    lat_r, lon_r, bits, even, out, ch = [-90.0, 90.0], [-180.0, 180.0], 0, True, "", 0
    while len(out) < precision:
        rng, v = (lon_r, lon) if even else (lat_r, lat)
        mid = (rng[0] + rng[1]) / 2
        if v >= mid: ch = ch * 2 + 1; rng[0] = mid
        else: ch = ch * 2; rng[1] = mid
        even = not even; bits += 1
        if bits == 5: out += B32[ch]; bits, ch = 0, 0
    return out
print("geohash(57.64911, 10.40744) =", geohash(57.64911, 10.40744, 11), "(Wikipedia example: u4pruydqqvj)")
def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    return 6371 * 2 * math.asin(math.sqrt(math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2))
random.seed(5)
drivers = [(37.70 + random.random() * 0.15, -122.52 + random.random() * 0.17) for _ in range(20_000)]
P = 6                                                     # 6-char cells are about 1.2 km x 0.61 km at the equator
buckets = {}
for d in drivers: buckets.setdefault(geohash(*d, P), []).append(d)
rider = (37.7749, -122.4194)
cell = geohash(*rider, P)
dlat, dlon = 180 / 2**15, 360 / 2**15                      # a 6-char cell spans 15 bits of latitude and 15 of longitude
cells = {geohash(rider[0] + dy * dlat, rider[1] + dx * dlon, P) for dy in (-1, 0, 1) for dx in (-1, 0, 1)}
cand = [d for c in cells for d in buckets.get(c, [])]
near = sorted(cand, key=lambda d: km(rider, d))[:5]
brute = sorted(drivers, key=lambda d: km(rider, d))[:5]
print(f"rider cell {cell}; scanned {len(cand)} of {len(drivers)} drivers; same top-5 as brute force: {near == brute}")
print("nearest driver %.3f km away" % km(rider, near[0]))
