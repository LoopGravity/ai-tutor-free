# Video platform sizing (illustrative assumptions) plus Vitess-style sharding by key range
import hashlib
uploads_per_day = 500_000; avg_minutes = 7
ladder_mbps = {"240p": 0.4, "480p": 1.0, "720p": 2.5, "1080p": 5.0}      # encoding bitrates per rendition
gb_per_min = {k: v * 60 / 8 / 1000 for k, v in ladder_mbps.items()}
daily_tb = uploads_per_day * avg_minutes * sum(gb_per_min.values()) / 1000
print(f"transcoded storage: {daily_tb:,.1f} TB/day for {len(ladder_mbps)} renditions")
concurrent_viewers = 2_000_000; mix = {"480p": 0.4, "720p": 0.4, "1080p": 0.2}
egress = concurrent_viewers * sum(ladder_mbps[k] * w for k, w in mix.items()) / 1000
print(f"peak egress: {egress:,.0f} Gbit/s -> CDN and edge caches serve the long tail of segments")
# Transcoding is a DAG of independent jobs: split into chunks, encode chunks in parallel per rendition
chunks = avg_minutes * 60 // 4                 # 4-second segments (HLS/DASH style)
print("encode jobs per upload:", chunks * len(ladder_mbps))
# Vitess-style keyspace: hash the sharding key into a 64-bit keyspace id; each shard owns a range
SHARDS = ["-40", "40-80", "80-c0", "c0-"]
def keyspace_id(video_id): return hashlib.md5(video_id.encode()).hexdigest()[:2]
def shard(video_id):
    k = int(keyspace_id(video_id), 16)
    return SHARDS[k // 64]
for v in ["v123", "v456", "v789"]: print(v, "->", keyspace_id(v), "-> shard", shard(v))
