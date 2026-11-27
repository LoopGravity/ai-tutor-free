"""v18 System Design track, Level 6 (part 2): rate limits and quotas, low-level design, reading the primer."""
import csv, os
from common18 import R, Q, T, SUBJ, C, L, PRIMER, WAF, DDIA
S = []
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
def host(u):
    from urllib.parse import urlsplit
    h = (urlsplit(u).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h
def cls(r):
    st = r["status"]
    if st.startswith("2"): return "ok"
    if st in ("404", "410"): return "dead"
    if st == "000": return "https_unreachable"
    if st in ("401", "403", "406", "429", "999"): return "bot_blocked"
    if st == "400" and "login" in (r["final_url"] or ""): return "login_wall"
    return "other"
def lc():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "docs", "sdp_linkcheck.csv"))))
    for r in rows:
        r["cls"] = cls(r); r["moved"] = "1" if r["cls"] != "https_unreachable" and r["final_url"] and host(r["url"]) != host(r["final_url"]) else "0"
    st = {}
    for r in rows: st[r["status"]] = st.get(r["status"], 0) + 1
    c = {k: sum(r["cls"] == k for r in rows) for k in ("ok", "dead", "https_unreachable", "bot_blocked", "login_wall", "other")}
    return dict(n=len(rows), statuses=st, rows=rows, http=sum(r["scheme"] == "http" for r in rows), moved=sum(r["moved"] == "1" for r in rows), **c)
# ------------------------------------------------------------------ sd-ratelimit
sid = "sd-ratelimit"
S.append(SUBJ(sid, "Rate Limiters, Load Shedding and Token Quotas for LLM APIs",
 "The primer mentions rate limiting in one line. Production APIs, and above all model APIs billed in tokens, need request limits, concurrency limits, token budgets, tenant fairness and load shedding working together.",
 "A rate limiter controls how fast one caller may use a service; a load shedder protects the whole service by dropping low-priority work when it is overloaded. Stripe runs four kinds in production: a request rate limiter, a concurrent requests limiter, a fleet usage load shedder and a worker utilization load shedder, and uses the token bucket algorithm.\n\nModel APIs add a twist: cost is measured in tokens, and the output length is unknown until the answer is generated. Providers publish requests-per-minute and tokens-per-minute limits, and Azure OpenAI assigns tokens-per-minute quota per subscription, region, model and deployment type. A good design reserves tokens at admission, settles with real usage, returns 429 with Retry-After, and keeps one tenant from starving the rest.",
 "Design the limiter layer for a multi-tenant internal LLM gateway with three tenants (interactive chat, a nightly batch job, an evaluation pipeline). Specify the keys you count on, the algorithm per limit, what is reserved at admission and settled after, what the client sees on rejection, how classes are shed in an incident, and the dashboards that tell you a limit is too tight or too loose.",
 [T(sid, "bucket", "Token bucket and the four limiter types",
   "The token bucket keeps a bucket that refills at a steady rate up to a maximum burst; each request removes tokens and an empty bucket rejects or delays. It allows short bursts while holding the long-run average, and the Anthropic documentation says its API uses this algorithm, so capacity replenishes continuously rather than resetting on fixed intervals. Stripe's four limiters complement each other: the request rate limiter caps requests per second per user, the concurrent limiter caps in-flight expensive calls, the fleet usage load shedder reserves a share of the fleet for critical traffic, and the worker utilization shedder is the last line of defence. Start with the request rate limiter and add the others as you scale.",
   [("Token bucket", "Refill rate sets the sustained limit, bucket size sets the burst; the time to the next token gives Retry-After."),
    ("Concurrency limit", "Caps simultaneous expensive calls; fits long-running model requests better than a per-second rate."),
    ("Load shedders", "Decide on global state, not on the caller: reserve capacity for critical traffic and shed test or batch traffic first.")]),
  T(sid, "tokens", "Token budgets: TPM, RPM, quotas and estimate-then-settle",
   "Model APIs limit more than request counts. Azure OpenAI assigns quota in tokens per minute to a subscription per region, per model and per deployment type, then splits it across deployments, with requests per minute set proportionally. Azure API Management's llm-token-limit policy limits tokens per minute and an optional quota per period, keyed by something like a subscription id, returning 429 when the rate is exceeded and 403 when the quota is. Because actual usage is known only after the response, the policy can estimate prompt tokens up front and reconcile later, and concurrent requests can briefly overshoot. A robust design reserves the worst case, then refunds the unused part.",
   [("Two kinds of limit", "A rate (tokens per minute) smooths load; a quota (tokens per day or month) caps spend. Return different errors so clients react correctly."),
    ("Estimate then settle", "Reserve prompt tokens plus max output at admission, refund the difference after the answer; streaming makes estimates unavoidable."),
    ("Per-region, per-model pools", "Capacity is carved by region, model and deployment type, so a gateway must know which pool a request spends from.")]),
  T(sid, "fairness", "Fairness, failing open and rolling limits out safely",
   "Limits fail in two ways: they block good traffic, or they break and take the API with them. Stripe's advice covers both: fail open if the limiter or its Redis store is down, return an actionable 429 or 503, build kill switches, and dark launch each limiter to see what it would block before enforcing. For multi-tenant model traffic add fairness: separate budgets per tenant or class so a nightly batch job cannot starve interactive users, and priority classes so batch is shed first. Clients should honour Retry-After with jittered exponential backoff, otherwise retries become a second wave of load. Track rejection rates per tenant and per limit to tune thresholds.",
   [("Fail open and kill switches", "A limiter bug or a store outage should not become your outage; keep a human escape valve."),
    ("Dark launch", "Log what the limiter would reject for a period, then enforce once the thresholds look right."),
    ("Per-tenant budgets and classes", "Isolate tenants with separate buckets and shed batch and evaluation traffic before interactive traffic.")])],
 [Q("What does a token bucket allow that a fixed per-second counter does not?", ["Short bursts while holding the long-run average", "Unlimited traffic", "Exact fairness across tenants", "No state"], 0, "The bucket accumulates unused capacity up to its size, so brief bursts pass while the refill rate caps the sustained rate."),
  Q("A model request's output length is unknown at admission. What is the most robust approach?", ["Reserve prompt plus max output tokens, then refund unused tokens after the response", "Ignore output tokens", "Reject all long prompts", "Count only requests"], 0, "Reserving the worst case prevents overshoot, and settling with real usage returns the unused part to the budget."),
  Q("Which response fits 'rate exceeded, retry soon' versus 'monthly quota exhausted' in Azure API Management's llm-token-limit policy?", ["429 for the rate, 403 for the quota", "500 for both", "200 for both", "404 and 410"], 0, "The policy documentation states 429 Too Many Requests when the token rate is exceeded and 403 Forbidden when the quota is exceeded."),
  Q("The limiter's Redis store goes down. What does Stripe recommend?", ["Fail open so requests continue", "Reject all requests", "Restart the fleet", "Raise limits to infinity forever"], 0, "Stripe's post says rate limiter bugs or Redis failures should not affect requests, so errors are caught and the limiter fails open.")],
 [R("Stripe: Scaling your API with rate limiters", "https://stripe.com/blog/rate-limiters", "blog", "intermediate", "Describes four limiter types in production, the token bucket on Redis, failing open, kill switches and dark launches; the best short read on operating limiters safely."),
  R("Anthropic API documentation: Rate limits", "https://platform.claude.com/docs/en/api/rate-limits", "docs", "intro", "States the token bucket algorithm, organization and workspace limits, spend limits and the rate-limit response headers a client should read before backing off."),
  R("Azure OpenAI quota management", "https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/quota", "docs", "intermediate", "Explains tokens-per-minute quota assigned per subscription, region, model and deployment type and the proportional requests-per-minute limit."),
  R("Azure API Management: llm-token-limit policy", "https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy", "docs", "intermediate", "Gateway policy for per-key token rate limits and quotas with estimation, Retry-After and remaining-token headers; shows the concurrency caveat of counting after the fact."),
  PRIMER],
 L("Rate limiting protects a service from one caller; load shedding protects it from everyone at once. For model APIs the unit is the token, so the limiter must reason about cost it cannot yet see. Reserve at admission, settle after the answer, and give every tenant its own budget so a batch job cannot take the chat service down with it.",
   ["Pick the key to count on: API key, tenant, user, model deployment or a combination.",
    "Start with a token bucket per key; set refill from the sustained limit and size from the burst you will allow.",
    "Add a concurrency limit for expensive, long-running calls.",
    "For token budgets reserve prompt plus max output, then refund after the response.",
    "Add priority classes and a fleet-level shedder; fail open, keep a kill switch and dark launch before enforcing."],
   "Two tenants share a gateway. The chat tenant sends small requests; the batch tenant sends large ones and has its own 30,000 tokens-per-minute slice, so after its slice is spent about two thirds of its requests are rejected while every chat request is admitted. When the fleet passes 90% load the shedder drops batch first and interactive next, and a rejected client waits the number of seconds in Retry-After instead of retrying immediately.",
   "s_ratelimit.py",
   ["Using one global limit so a single tenant can starve all others.", "Counting requests when cost is dominated by tokens or output length.", "Letting the limiter fail closed, so its own outage becomes an API outage.", "Clients that retry immediately on 429 and create a retry storm."],
   "Illustrative scenario: an enterprise gateway on Azure API Management applies llm-token-limit keyed by application subscription, with a monthly quota per business unit, in front of Azure OpenAI deployments that each hold a slice of the regional tokens-per-minute quota. Finance reads the consumed-token metrics for chargeback.",
   ["Token bucket gives bursts with a sustained cap; Retry-After comes from the refill time.", "Rate limits smooth load, quotas cap spend, shedders protect the fleet.", "Reserve then settle for token budgets.", "Isolate tenants, fail open, and dark launch."],
   """flowchart LR
  C["Client with tenant key"] --> B["Per-tenant token bucket"]
  B -->|"tokens available"| CC["Concurrency cap"]
  B -->|"empty"| R["429 with Retry-After"]
  CC --> SH{"Fleet load shedder"}
  SH -->|"low priority and high load"| X["503 shed batch first"]
  SH -->|"admit"| M["Model deployment"]
  M --> ST["Settle: refund unused tokens"]
  ST --> B""",
   "Request flow through a per-tenant token bucket, concurrency cap and fleet load shedder to a model deployment, then settling unused tokens."),
 case=C("Stripe", "Scaling your API with rate limiters", "https://stripe.com/blog/rate-limiters",
  "Stripe describes four limiters it runs in production: a request rate limiter, a concurrent requests limiter, a fleet usage load shedder and a worker utilization load shedder. It implements them with the token bucket algorithm on Redis. The post recommends starting with the request rate limiter and failing open if the limiter breaks. It also advises kill switches, clear 429 or 503 errors and dark launching each limiter before enforcing it.", "sd-ratelimit")))

# ------------------------------------------------------------------ sd-lld
sid = "sd-lld"
S.append(SUBJ(sid, "Low-Level Design Interviews: LRU Cache and Parking Lot",
 "The primer ships object-oriented design exercises (LRU cache, parking lot, call center, deck of cards, hash table, chat). System design interviews often include one. This lesson teaches the method with runnable, self-checking code.",
 "Low-level design asks you to turn a vague problem into classes with clear responsibilities and a few operations that are correct at the edges. The method is the same each time: clarify requirements, list the nouns as candidate classes and the verbs as methods, decide who owns each piece of state, write the core operation, then test the edge cases.\n\nAn LRU cache shows why data-structure choice is design: a hash map gives O(1) lookup and a doubly linked list gives O(1) reordering and eviction. A parking lot shows modelling: vehicles, spots and sizes, and an allocation rule that you can state and test.",
 "Pick one of the primer's other OO exercises (call center, deck of cards or online chat). Write requirements and non-goals, list classes and responsibilities, implement the core operation in about 60 lines of stdlib Python, and add five assert-based tests covering one failure case, one boundary and one concurrency question you would raise with the interviewer.",
 [T(sid, "method", "A repeatable method for low-level design",
   "Start by clarifying: what operations, which constraints, what scale, and what is out of scope. Extract nouns as candidate classes and verbs as methods, then ask who owns each piece of state; the owner is where invariants are enforced. Prefer small classes with one reason to change. Write the core operation first and the simplest allocation or eviction rule you can defend, then test edge cases: empty, full, duplicates, repeated release, capacity of one. Mention extensions without building them: thread safety, persistence, pricing rules. Interviewers grade the reasoning and the correctness of the core path more than the number of classes.",
   [("Clarify and bound", "Write operations, limits and non-goals before any code; it prevents over-design."),
    ("Nouns, verbs, ownership", "Classes from nouns, methods from verbs, invariants enforced by the class that owns the state."),
    ("Test the edges", "Empty, full, duplicate, repeat-release and capacity-one cases catch most bugs.")]),
  T(sid, "lru", "LRU cache: hash map plus doubly linked list",
   "A least-recently-used cache evicts the entry that has gone unused the longest when it is full. Both get and put must run in constant time. A hash map from key to node gives constant-time lookup; a doubly linked list ordered by recency gives constant-time move-to-front on access and constant-time removal of the tail on eviction. Sentinel head and tail nodes remove the special cases for empty and single-element lists. Updating an existing key must also refresh its recency. Python's OrderedDict offers this behaviour built in, which is fine in production, but implementing it by hand shows the invariant: the map and the list always contain exactly the same keys.",
   [("Why two structures", "The map finds a node fast; the list reorders and evicts fast; neither alone does both."),
    ("Sentinels", "Dummy head and tail nodes mean unlink and push-front never check for null."),
    ("Invariant", "Map keys equal list nodes at all times; every operation must preserve this, including update and eviction.")]),
  T(sid, "lot", "Parking lot: modelling and allocation rules",
   "The parking lot problem is about modelling choices. Vehicles have a size, spots have a size, and a vehicle fits a spot that is at least as large and currently empty. The allocation rule is a design decision you must state: best fit takes the smallest spot that fits, which preserves large spots for large vehicles. Keep a plate-to-spot index so leaving is constant time rather than a scan. Separate concerns: spots know whether they fit, the lot decides allocation, and pricing is a separate policy object added later. Edge cases to test include a full lot, a compact car taking a large spot only when compact spots are full, and releasing a plate twice.",
   [("Entities", "Vehicle with size, Spot with size and occupancy, Lot with allocation and an index by plate."),
    ("Allocation as a policy", "Best fit by smallest sufficient size keeps scarce large spots available; say so explicitly."),
    ("Extensions", "Pricing, multiple levels, reservations and concurrency are separate responsibilities to add, not to hide inside the lot.")])],
 [Q("Why does an LRU cache use both a hash map and a doubly linked list?", ["Map for O(1) lookup, list for O(1) reorder and eviction", "To save memory", "Because Python requires it", "To sort keys"], 0, "Each structure covers one of the two operations that must be constant time."),
  Q("What must happen when put() is called with a key that already exists?", ["Update the value and mark it most recently used", "Raise an error", "Evict the oldest entry", "Ignore the call"], 0, "An update is an access, so the node moves to the front, and capacity is unchanged."),
  Q("In the parking lot, which allocation rule preserves large spots?", ["Pick the smallest free spot that fits", "Pick the first free spot", "Pick a random spot", "Pick the largest spot"], 0, "Best fit keeps large spots free for vehicles that need them."),
  Q("What do interviewers grade most in a low-level design round?", ["Reasoning, clear responsibilities and a correct core path", "The number of classes", "Use of design-pattern names", "Typing speed"], 0, "Clear ownership of state and correct handling of edge cases show design skill; extra classes do not.")],
 [R("System Design Primer: object-oriented design solutions", "https://github.com/donnemartin/system-design-primer/tree/master/solutions/object_oriented_design", "repo", "intro", "The primer's six OO exercises (call center, deck of cards, hash table, LRU cache, online chat, parking lot) with Python code and notebooks to compare with your own solution."),
  R("Python documentation: collections.OrderedDict", "https://docs.python.org/3/library/collections.html#collections.OrderedDict", "docs", "intro", "Documents move_to_end and popitem, the built-in tools for an LRU cache, and explains order semantics; compare with the hand-written list version."),
  R("Python documentation: enum", "https://docs.python.org/3/library/enum.html", "docs", "intro", "Reference for Enum, used here to model vehicle and spot sizes as a closed set of values instead of loose strings."),
  PRIMER],
 L("Low-level design is system design at class scale. You decide who owns state, which operation must be fast, and what rule resolves a choice. The LRU cache and the parking lot are small enough to finish in an interview and rich enough to show whether you reason about invariants, edge cases and extension points.",
   ["Clarify operations, constraints and non-goals.",
    "List nouns as classes and verbs as methods; assign each piece of state an owner.",
    "Choose data structures from the required complexity (hash map plus linked list for LRU).",
    "Write the core operation, then state the allocation or eviction rule out loud.",
    "Test empty, full, duplicate, repeat-release and capacity-one cases, then discuss extensions."],
   "In the lesson code the LRU cache is created with capacity two, holds a and b, reads a, then adds c; b is evicted because it is the least recently used. The parking lot places a motorcycle in spot 1, a compact car in spot 2, a second compact car in the large spot 3 once compact spots are full, rejects a large vehicle when nothing fits, and reuses spot 2 after the first compact car leaves.",
   "s_lld.py",
   ["Starting to code before clarifying operations and limits.", "Creating many classes with no clear owner for state.", "Forgetting that updating an existing key counts as an access in an LRU cache.", "Hiding pricing or concurrency inside the core class instead of noting it as an extension."],
   "Illustrative scenario: a platform team builds an in-process cache for model tokenizer results and a slot allocator for GPU workers. Both are the same patterns as the interview exercises, and the team reviews them for the invariant, the eviction or allocation rule and the edge cases before adding locks.",
   ["Method beats memorisation: clarify, model, own state, test edges.", "LRU is a hash map plus a doubly linked list with sentinels.", "State your allocation rule; best fit is a defensible default.", "Mention extensions without building them."],
   """flowchart LR
  G["get(k)"] --> M{"In map?"}
  M -->|"no"| N["return None"]
  M -->|"yes"| F["move node to front"]
  P["put(k,v)"] --> E{"Key exists?"}
  E -->|"yes"| U["update value, move to front"]
  E -->|"no"| CAP{"At capacity?"}
  CAP -->|"yes"| EV["evict tail, delete from map"]
  CAP -->|"no"| A["add node at front"]
  EV --> A""",
   "Flow of LRU get and put operations: lookup, move to front, update, evict the tail at capacity, and add a node at the front.")))

# ------------------------------------------------------------------ sd-primer
sid = "sd-primer"
_c = lc(); import json as _j; _F = _j.load(open(os.path.join(ROOT, "docs", "sdp_facts.json")))
S.append(SUBJ(sid, "Reading the System Design Primer in 2026: What Holds Up, What Is Dated, What Is Missing",
 "The System Design Primer is the most starred system design guide on GitHub. It is excellent for fundamentals and interview structure, but its content stopped at the pre-cloud-native era. This lesson is the Atlas review: verified facts, a sound-versus-dated table and a map to the lessons that fill the gaps.",
 "The primer (donnemartin/system-design-primer, CC BY 4.0) teaches system design through an index of building blocks, a four-step interview method, back-of-the-envelope tables, eight system design solutions and six object-oriented ones, plus three Anki decks. It is not archived. At review time the repository had 379,381 stars and 646 open issues and pull requests, and its 2026 commits on master were all link or grammar fixes.\n\nUse it for fundamentals: scalability, CAP, replication, sharding, caching and queues. Do not use it for current practice. Its text has no mention of Kubernetes, containers, serverless, gRPC, observability, circuit breakers, multi-tenancy, vector search or LLMs, which the rest of this track and the Atlas cover.",
 "Read the primer's scalability and database sections, then open the matching Atlas lessons (sd-replication, sd-partition, sd-datastores). For each primer claim, write whether it still holds, what changed, and one 2026 consideration it omits. Finish by turning one of your findings into a flashcard using the Atlas Anki CSV in docs/anki_system_design.csv.",
 [T(sid, "great", "What the primer is great for",
   "The primer's strengths are structure and breadth. It gives a four-step interview method (use cases and constraints, high-level design, core components, scale), a back-of-the-envelope section, and a topic index that covers scalability, CAP, consistency and availability patterns, DNS, CDNs, load balancers, databases, caches, queues and communication. It includes eight worked system design solutions (Pastebin, Twitter timeline, web crawler, Mint, social graph, query cache, sales rank and scaling on AWS) and six object-oriented solutions with code. Three Anki decks are included: the review counted 42 notes in the System Design deck, 8 in the exercises deck and 6 in the OO deck. Each topic lists trade-offs and further reading, which makes it a good map before deeper sources.",
   [("Interview method and estimation", "A four-step method plus powers-of-two and latency tables give a repeatable structure for the first ten minutes."),
    ("Worked solutions", "Eight system designs and six OO designs show requirements, estimates, a design and scaling steps; use them to compare with your own."),
    ("Anki decks", "Three decks (42, 8 and 6 notes counted from the .apkg files) support spaced repetition of definitions and exercises.")]),
  T(sid, "dated", "What is dated, with evidence",
   f"Maintenance: the repository is not archived, but 2026 master commits (seven, 8 to 19 March) are link and grammar fixes only, and the latest master commit in the review clone is 19 March 2026. Content: no mention of Kubernetes, containers, serverless, gRPC, circuit breakers, observability, multi-tenancy, vector search or LLMs; the company architecture table links 22 High Scalability posts dated 2009 to 2017; its security section says it could use some updates. Links: in the link check of {_c['n']} unique external links, {_c['ok']} returned a 2xx, {_c['dead']} returned 404, {_c['bot_blocked']} were bot-blocked (not verified), {_c['login_wall']} sit behind a login wall and {_c['https_unreachable']} could not be reached over https from the review box (spot checks found some alive, so not counted as dead). {_F['readme_http_links']} README links use plain http. The DynamoDB row links the Dynamo paper, which describes an internal key-value store.",
   [("Maintenance state", "Not archived; recent commits repair links; 291 open issues and 354 open pull requests were counted by search at review time."),
    ("Missing topics", "Zero mentions of Kubernetes, gRPC, circuit breakers, observability, multi-tenancy, vector search or LLMs in the README text."),
    ("Rot and mislabels", "Old architecture posts (2009 to 2017), http links and a DynamoDB row that links the Dynamo paper; verify any link before relying on it.")]),
  T(sid, "map", "Gap map: from the primer to the Atlas to 2026 AI engineering",
   "Map each primer block to a lesson. Estimation: sd-estimate. Load balancers: sd-lb. Reverse proxy, DNS and service discovery were thin in the Atlas, so v18 adds sd-edge. Caching: sd-cache and e-cache. Replication, sharding and CAP: sd-replication, sd-partition and sd-cap. SQL versus NoSQL families, federation and denormalization: new sd-datastores. Availability patterns: new sd-availability. Queues and back pressure: sd-kafka, b-async and t-durable. Rate limiting: b-resilience plus new sd-ratelimit. Object-oriented designs: new sd-lld. For 2026 the primer lacks LLM serving (i-batch, i-pd, concept kv-cache), model gateways (a-gateway), vector retrieval (e-vector, sd-ai-rag), agent platforms (sd-ai-agents, t-durable), observability and evals (t-agentops, t-evalfound), and cost (a-cost).",
   [("Covered already", "Estimation, load balancing, caching, replication, partitioning, CAP, queues and the Twitter, crawler and URL-shortener style designs."),
    ("Filled in v18", "Edge and discovery, datastore families, availability math, rate limits and quotas, low-level design, plus this review lesson."),
    ("2026 extensions elsewhere", "LLM serving, gateways, vector retrieval, agent durability, observability, evals and cost live in the inference, architect, trust and agentic tracks.")])],
 [Q("Which statement about the primer's maintenance state is supported by the review's evidence?", ["Not archived, and its 2026 master commits were link or grammar fixes", "Archived in 2025", "Rewritten for Kubernetes in 2026", "Added an LLM chapter in 2026"], 0, "The review read the commit log: seven commits in March 2026, all link or grammar fixes, and the repository metadata shows archived false."),
  Q("Which topic does the primer's README text not mention at all?", ["Kubernetes", "Load balancers", "Caching", "CAP theorem"], 0, "A text search of the README found zero mentions of Kubernetes, containers, serverless, gRPC, vector search and LLMs."),
  Q("A reader needs rate limits for an LLM gateway. Where should they go after the primer?", ["sd-ratelimit and the vendor quota docs", "The primer's Pastebin solution", "The primer's DNS section", "Nothing is needed"], 0, "The primer has one line on rate limiting; the lesson and the Stripe, Anthropic and Azure sources cover limiters, token budgets and shedding."),
  Q("How many notes does the primer's main System Design Anki deck contain, according to the review?", ["42", "4", "420", "4,200"], 0, "The review opened the .apkg file and counted 42 notes; the exercises deck has 8 and the OO deck 6.")],
 [PRIMER,
  R("System Design Primer: solutions folder", "https://github.com/donnemartin/system-design-primer/tree/master/solutions", "repo", "intro", "Contains the eight system design solutions (Pastebin, Twitter, web crawler, Mint, social graph, query cache, sales rank, scaling on AWS) and six OO designs, with code where provided."),
  R("Dynamo: Amazon's Highly Available Key-value Store", "https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html", "paper", "advanced", "The paper the primer links on its DynamoDB row; reading it shows the row describes the internal Dynamo key-value store, which is a good example of why to verify references."),
  DDIA],
 L("Treat the primer as a map of the fundamentals and an interview structure, not as a current reference. It is sound where physics and trade-offs do not change: CAP, replication, sharding, caching, queues. It is dated where practice moved: containers, managed cloud services, observability, and everything about AI systems. Read it first, verify its links, then go to the Atlas lessons and primary sources for the 2026 layer.",
   ["Read the primer's topic you need and its trade-offs; skim the solution for structure.",
    "Open the matching Atlas lesson (the gap map names it) and compare.",
    "Verify every outbound link before relying on it; expect some rot.",
    "Add the 2026 layer: operability, quotas, tenancy, cost and evaluation.",
    "Turn what you learned into flashcards and one design you can defend."],
   "A reader preparing for an architect interview in 2026 works through the primer's database and cache sections, builds the lesson's sales-rank sketch with a heap and a streaming heavy-hitter counter, then uses sd-datastores and sd-availability to explain Azure service choices. In the interview the candidate can state both the classic trade-off and what a modern managed service changes about it.",
   "s_primer.py",
   ["Treating a 379,000-star repository as proof every section is current.", "Memorising the solutions instead of the method and trade-offs.", "Following company architecture links from 2009 to 2017 as current practice.", "Stopping at the primer and skipping operability, quotas and cost, which are absent from it."],
   "Illustrative scenario: an Azure AI architect uses the primer to rehearse the fundamentals, then writes a design review that adds what the primer omits: regional model quota, token-based rate limits, an agent-chain availability estimate, tenant isolation and an eval pipeline gate.",
   ["Great for fundamentals, structure and spaced repetition.", "Dated in cloud-native practice and silent on AI systems.", "Verify links; not every reference is what its label says.", "Use the gap map to move from the primer to the Atlas and primary sources."],
   """flowchart LR
  P["Primer: fundamentals and interview method"] --> A["Atlas building blocks: sd-estimate, sd-lb, sd-cache, sd-replication, sd-partition, sd-cap"]
  P --> N["v18 additions: sd-edge, sd-datastores, sd-availability, sd-ratelimit, sd-lld"]
  N --> X["2026 AI layer: i-batch, a-gateway, e-vector, t-durable, t-agentops, a-cost"]
  A --> X
  X --> D["Defensible design review"]""",
   "Flow from the primer's fundamentals through Atlas building blocks and v18 additions to the 2026 AI layer and a defensible design review."),
 ))
