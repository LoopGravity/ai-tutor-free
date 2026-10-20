# Home timelines: fan-out on write (push), fan-out on read (pull) and the hybrid used for high-follower accounts
import random, collections
random.seed(11)
USERS = 20_000
followers = collections.defaultdict(list)
celebs = set(range(10))                                   # 10 accounts with huge followings
for u in range(USERS):
    for c in random.sample(sorted(celebs), 3): followers[c].append(u)
    for f in random.sample(range(10, USERS), 20): followers[f].append(u)
posts = [random.choice(range(USERS)) if random.random() > 0.05 else random.choice(sorted(celebs)) for _ in range(5_000)]
def cost(strategy, timeline_reads=50_000):
    writes = reads = 0
    for author in posts:
        if strategy == "push" or (strategy == "hybrid" and author not in celebs): writes += len(followers[author])
    following_celebs = 3; following_total = 23
    for _ in range(timeline_reads):
        if strategy == "pull": reads += following_total          # merge every followed account's recent posts
        elif strategy == "push": reads += 1                      # one precomputed timeline list
        else: reads += 1 + following_celebs                      # precomputed list + merge in celebrity posts at read time
    return writes, reads
for s in ["push", "pull", "hybrid"]:
    w, r = cost(s); print(f"{s:6s} timeline-list writes {w:9,d}   read-time fetches {r:9,d}")
biggest = max(len(followers[c]) for c in celebs)
print(f"one celebrity post under pure push = {biggest:,} list inserts in a burst")
