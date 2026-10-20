# AT Protocol shape in miniature: each user's repo is a hash-linked, signed log; a relay verifies and merges; an App View indexes
import hashlib, hmac, json
KEYS = {"did:plc:alice": b"alice-key", "did:plc:bob": b"bob-key"}   # stand-in for real asymmetric signing keys
def commit(repo, did, record):
    prev = repo[-1]["cid"] if repo else None
    body = json.dumps({"did": did, "prev": prev, "record": record}, sort_keys=True).encode()
    cid = hashlib.sha256(body).hexdigest()[:16]                     # content id: hash of the commit
    sig = hmac.new(KEYS[did], cid.encode(), "sha256").hexdigest()[:16]
    repo.append({"cid": cid, "prev": prev, "record": record, "sig": sig, "did": did}); return cid
def verify(c):
    return hmac.compare_digest(c["sig"], hmac.new(KEYS[c["did"]], c["cid"].encode(), "sha256").hexdigest()[:16])
pds = {"did:plc:alice": [], "did:plc:bob": []}                      # two Personal Data Servers could host these
commit(pds["did:plc:bob"], "did:plc:bob", {"type": "app.bsky.graph.follow", "subject": "did:plc:alice"})
commit(pds["did:plc:alice"], "did:plc:alice", {"type": "app.bsky.feed.post", "text": "hello atproto"})
commit(pds["did:plc:alice"], "did:plc:alice", {"type": "app.bsky.feed.post", "text": "second post"})
firehose = [c for repo in pds.values() for c in repo if verify(c)]  # relay: crawl PDSes, check signatures, emit one stream
print("relay firehose events:", len(firehose))
follows, timeline = {}, {}
for c in firehose:                                                   # App View: index follows, build timelines
    r = c["record"]
    if r["type"] == "app.bsky.graph.follow": follows.setdefault(c["did"], []).append(r["subject"])
for c in firehose:
    if c["record"]["type"] == "app.bsky.feed.post":
        for user, subs in follows.items():
            if c["did"] in subs: timeline.setdefault(user, []).append(c["record"]["text"])
print("bob's timeline:", timeline["did:plc:bob"])
tampered = dict(pds["did:plc:alice"][0], sig="0" * 16)
print("relay rejects a tampered commit:", not verify(tampered))
