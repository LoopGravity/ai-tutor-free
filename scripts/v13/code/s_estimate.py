# Back-of-the-envelope estimation for a photo-sharing feed (illustrative assumptions, stated up front)
DAU = 50_000_000            # daily active users
reads_per_user = 30         # feed loads per day
writes_per_user = 0.2       # uploads per day
photo_kb = 300              # average stored size after compression
SEC_PER_DAY = 86_400
PEAK = 3                    # peak-to-average ratio, a common planning assumption

read_qps = DAU * reads_per_user / SEC_PER_DAY
write_qps = DAU * writes_per_user / SEC_PER_DAY
print(f"reads : avg {read_qps:,.0f}/s  peak {read_qps*PEAK:,.0f}/s")
print(f"writes: avg {write_qps:,.0f}/s  peak {write_qps*PEAK:,.0f}/s")

storage_per_day_gb = DAU * writes_per_user * photo_kb / 1e6
print(f"new storage: {storage_per_day_gb:,.0f} GB/day, {storage_per_day_gb*365*5/1e6:,.1f} PB over 5 years (x3 replicas = {storage_per_day_gb*365*5*3/1e6:,.1f} PB)")

feed_kb = 20 * 30           # 20 thumbnails of ~30 KB per feed load
egress_gbps = read_qps * PEAK * feed_kb * 8 / 1e6
print(f"peak egress: {egress_gbps:,.0f} Gbit/s -> serve from a CDN, not the origin")

# Latency budget using Peter Norvig's published table (norvig.com/21-days.html)
NS = dict(l1=0.5, mem=100, net_2k_1gbps=20_000, mem_1mb=250_000, seek=8_000_000, disk_1mb=20_000_000, us_eu_rtt=150_000_000)
print("1 MB from memory vs disk:", NS["disk_1mb"] / NS["mem_1mb"], "x slower")
print("one US-Europe round trip =", NS["us_eu_rtt"] / NS["seek"], "disk seeks")
budget_ms = 200
print(f"a {budget_ms} ms page budget fits {budget_ms*1e6//NS['us_eu_rtt']:.0f} transatlantic round trip(s): keep chatty calls inside one region")
