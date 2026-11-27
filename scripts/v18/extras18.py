"""v18 extras: System Design Primer review (donnemartin/system-design-primer), verified 26 Nov 2026."""
from common18 import R, PRIMER

SRC = ("User-sent link https://github.com/donnemartin/system-design-primer, reviewed 26 Nov 2026 (America/New_York) from a depth-50 clone "
       "(master ae9bbd7, 2026-03-19), GitHub repository metadata, and an outbound link check of the README. Lesson sources fetched the same day: "
       "Stripe, Anthropic, Microsoft Learn, NGINX, Kubernetes, AWS Route 53, Amazon Dynamo paper post, Azure reliable-web-app pattern.")
CHECKED_ON = "2026-11-26"
PRIMER_URL = "https://github.com/donnemartin/system-design-primer"

LEVEL = ("sd-l6", "L6 Primer Gaps and 2026 Extensions", ["sd-primer", "sd-edge", "sd-datastores", "sd-availability", "sd-ratelimit", "sd-lld"])
NEW_IDS = list(LEVEL[2])

RELATED = {
 "sd-primer": ["sd-interview", "sd-estimate", "sd-lb", "sd-cache", "sd-replication", "sd-partition", "sd-cap", "sd-edge", "sd-datastores", "sd-availability", "sd-ratelimit", "sd-lld", "a-gateway", "i-batch", "e-vector", "t-durable", "t-agentops", "a-cost"],
 "sd-edge": ["sd-lb", "sd-cache", "a-gateway", "b-apis", "sd-ai-chat", "sd-primer"],
 "sd-datastores": ["sd-replication", "sd-partition", "sd-cap", "b-postgres", "b-docstore", "e-vector", "sd-primer"],
 "sd-availability": ["sd-cap", "sd-replication", "b-resilience", "t-durable", "sd-ai-agents", "i-slo", "sd-primer"],
 "sd-ratelimit": ["b-resilience", "a-gateway", "sd-ai-chat", "i-batch", "a-cost", "sd-edge", "sd-primer"],
 "sd-lld": ["b-dsa", "sd-interview", "sd-cache", "sd-primer"],
}
# reverse links: existing lesson -> new lessons to add to its `related`
REVERSE = {}
for new, olds in RELATED.items():
    for o in olds:
        if o not in RELATED: REVERSE.setdefault(o, []).append(new)

def _p(why): return R(PRIMER["title"], PRIMER_URL, "guide", "intro", why)
PRIMER_ATTACH = {
 "sd-lb": _p("The primer's load balancer, reverse proxy and horizontal-scaling sections give a short, free overview of layer 4 versus layer 7 and balancing methods; read it before the deeper reading here."),
 "sd-cache": _p("The primer's cache section lists where to cache and the update strategies cache-aside, write-through and write-behind, with trade-offs; good revision alongside this lesson."),
 "sd-replication": _p("The primer's database section covers master-slave and master-master replication, federation and failover with plain diagrams; a quick refresher before the formal treatment."),
 "sd-partition": _p("The primer's sharding, federation and denormalization notes summarise the classic partitioning techniques and their drawbacks, such as joins across shards and rebalancing."),
 "sd-cap": _p("The primer's CAP, consistency-pattern and availability-pattern sections are a concise introduction, including weak, eventual and strong consistency and the nines table."),
 "sd-websearch": _p("The primer's web crawler solution walks through a crawl queue, link store and page-signature de-duplication; compare it with the larger search design in this lesson."),
 "b-async": _p("The primer's asynchronism section introduces message queues, task queues and back pressure in a page; a quick read before the Atlas lesson on background jobs."),
 "b-apis": _p("The primer's communication section covers HTTP, TCP, UDP, RPC and REST in one place, useful background for the REST, GraphQL and gRPC comparison here."),
 "b-postgres": _p("The primer's relational database section covers ACID, replication, federation, sharding, denormalization and SQL tuning; use it as a map before the PostgreSQL-specific detail."),
}
SRC_ATTACH = {
 "a-gateway": [
  R("Azure API Management: llm-token-limit policy", "https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy", "docs", "intermediate", "Gateway policy for per-key token rate limits and quotas with Retry-After and remaining-token headers; shows how a gateway counts tokens and where concurrency can overshoot."),
  R("Azure OpenAI quota management", "https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/quota", "docs", "intermediate", "Explains tokens-per-minute quota allocated per subscription, region, model and deployment type and the proportional requests-per-minute limit that gateways must respect.")],
 "b-resilience": [
  R("Anthropic API documentation: Rate limits", "https://platform.claude.com/docs/en/api/rate-limits", "docs", "intro", "Token bucket rate limiting for a model API, with organization and workspace limits and response headers a client should read before retrying.")],
 "sd-lb": [R("NGINX documentation: Reverse Proxy", "https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/", "docs", "intro", "Primary documentation for proxy_pass, header handling and buffering; shows exactly what a reverse proxy changes about a request.")],
}
LIB = dict(group="Repos", title="donnemartin/system-design-primer", by="Donne Martin", url=PRIMER_URL, kind="repo", cost="Free",
 note=("Free, widely read guide to system design interviews: topic index with trade-offs, a four-step interview method, back-of-the-envelope tables, eight system design solutions, six object-oriented designs and three Anki decks. "
       "Atlas v18 review (26 Nov 2026): not archived, but 2026 master commits are link and grammar fixes only; no mention of Kubernetes, gRPC, observability, vector search or LLMs; some outbound links are dead or blocked (see docs/sdp_linkcheck.csv). "
       "Great for fundamentals and interview structure, dated for cloud-native and AI systems; the track's L6 lessons fill the gaps."),
 lessons=["sd-primer", "sd-interview", "sd-estimate", "sd-cap"], postLabel="System Design Primer (link sent by the user)",
 labelNote="Review result: sound on fundamentals, dated on cloud-native and AI practice; verify outbound links before relying on them.", badge="")

GLOSSARY = [
 ("Reverse proxy", "A server in front of application servers that forwards client requests to them, and can terminate TLS, buffer responses, route by path and balance load."),
 ("API gateway", "A reverse proxy with product features: authentication, per-key quotas, request transformation, versioning and analytics."),
 ("Service discovery", "The mechanism by which callers find healthy instances of a service, via a registry with heartbeats or a platform DNS name."),
 ("Load shedding", "Deliberately dropping low-priority requests during overload so critical traffic keeps working."),
 ("Composite SLA", "The availability of a workload computed from its parts: multiply for components in series, multiply unavailabilities for independent parallel paths."),
 ("Error budget", "The downtime or error allowance implied by an availability target, treated as a budget that releases and incidents spend."),
 ("Denormalization", "Storing redundant copies of data to avoid joins on read, at the cost of keeping the copies in sync."),
 ("Federation (database)", "Splitting a database by function, such as users, products and orders, so each has its own database."),
]
PATH = dict(id="sysdesign-primer", title="System Design Primer, 2026 edition", untimed=True, emoji="\u25a6",
 who=("Untimed path that follows the System Design Primer's building blocks in order, swaps in the Atlas lesson for each, adds the pieces the primer lacks (edge and discovery, datastore families, availability math, rate limits and quotas, low-level design) "
      "and finishes with the 2026 AI layer. Move on when you can explain each design's numbers and trade-offs."),
 steps=[("sd-primer", "Start: what the primer is, and what it is not"), ("sd-estimate", "Primer: back-of-the-envelope estimation"), ("sd-lb", "Primer: load balancer"),
        ("sd-edge", "Primer gap: DNS, reverse proxy, service discovery"), ("sd-cache", "Primer: cache and CDN"), ("sd-datastores", "Primer gap: SQL versus NoSQL families, federation, denormalization"),
        ("sd-replication", "Primer: replication"), ("sd-partition", "Primer: sharding"), ("sd-cap", "Primer: CAP and consistency"), ("sd-availability", "Primer gap: availability in numbers"),
        ("b-async", "Primer: asynchronism, queues and back pressure"), ("sd-ratelimit", "Primer gap: rate limits, shedding and token quotas"), ("sd-lld", "Primer: object-oriented design"),
        ("a-gateway", "2026: the model gateway"), ("e-vector", "2026: vector retrieval"), ("sd-ai-chat", "2026: LLM chat at scale"), ("sd-ai-agents", "2026: agent platforms"),
        ("t-durable", "2026: durable execution"), ("t-agentops", "2026: tracing and SLOs"), ("a-cost", "2026: cost modelling"), ("sd-interview", "Finish: the interview method")])

# ---- review record (all rows carry the evidence used)
MAP = [  # (primer topic, atlas before v18, status, atlas lessons, v18 action)
 ("Back-of-the-envelope estimation, powers of two, latency numbers", "sd-estimate", "covered", ["sd-estimate"], "None. The primer's latency table is the classic set; hardware numbers have moved, treat as orders of magnitude."),
 ("Performance vs scalability, latency vs throughput", "sd-estimate, i-slo", "covered", ["sd-estimate", "i-slo"], "None."),
 ("CAP theorem and consistency patterns", "sd-cap, sd-replication", "covered", ["sd-cap", "sd-replication"], "None."),
 ("Availability patterns (nines, failover, series and parallel)", "scattered mentions", "filled in v18", ["sd-availability"], "New lesson sd-availability: nines table, composite SLA, agent-chain penalty."),
 ("DNS", "no dedicated lesson", "filled in v18", ["sd-edge"], "New lesson sd-edge."),
 ("Content delivery network", "sd-cache", "covered", ["sd-cache"], "None."),
 ("Load balancer", "sd-lb", "covered", ["sd-lb"], "None."),
 ("Reverse proxy", "0 mentions", "filled in v18", ["sd-edge"], "New lesson sd-edge, with the LLM gateway as a reverse proxy."),
 ("Application layer: microservices, service discovery", "b-apis, 1 mention of discovery", "filled in v18", ["sd-edge", "b-apis"], "sd-edge covers discovery with a runnable registry."),
 ("RDBMS: replication, sharding, SQL tuning", "sd-replication, sd-partition, b-postgres", "covered", ["sd-replication", "sd-partition", "b-postgres"], "None."),
 ("RDBMS: federation and denormalization", "1 unit each (thin)", "filled in v18", ["sd-datastores"], "New lesson sd-datastores with a runnable stale-copy demonstration."),
 ("NoSQL: key-value, document, wide-column, graph", "b-docstore for documents; others scattered", "filled in v18", ["sd-datastores", "b-docstore"], "sd-datastores adds one decision frame plus vector."),
 ("SQL or NoSQL decision guide", "0 mentions", "filled in v18", ["sd-datastores"], "Decision tree and the Dynamo case."),
 ("Cache: cache-aside, write-through, write-behind", "sd-cache (all three present)", "covered", ["sd-cache", "e-cache"], "None."),
 ("Cache: refresh-ahead", "0 mentions", "open", [], "Not filled in v18; minor."),
 ("Asynchronism: message queues, task queues, back pressure", "sd-kafka, b-async, t-durable", "covered", ["sd-kafka", "b-async", "t-durable"], "None."),
 ("Communication: HTTP, REST, RPC", "b-apis", "covered", ["b-apis"], "None."),
 ("Communication: TCP versus UDP", "thin (sd-chat, f-net)", "open", ["sd-chat", "f-net"], "Not filled in v18."),
 ("Security (primer says it could use updates)", "t-cloudsec, b-auth, sc-sec and others", "covered", ["t-cloudsec", "b-auth"], "None; the Atlas goes well beyond the primer here."),
 ("Solution: Design Pastebin.com / Bit.ly", "sd-shortener", "partial", ["sd-shortener"], "Not built as a separate design."),
 ("Solution: Twitter timeline and search", "sd-feeds", "covered", ["sd-feeds"], "None."),
 ("Solution: web crawler", "sd-websearch", "covered", ["sd-websearch"], "None."),
 ("Solution: Mint.com (transaction categorisation)", "none", "open", [], "Not built in v18."),
 ("Solution: social network data structures", "sd-bluesky (thin)", "partial", ["sd-bluesky"], "The friends-of-friends traversal appears in sd-datastores code only."),
 ("Solution: sales rank by category", "none", "partial", ["sd-primer"], "Top-K with a heap and a Misra-Gries sketch in the sd-primer code; no full lesson."),
 ("Solution: query cache for a search engine", "sd-cache", "covered", ["sd-cache"], "None."),
 ("Solution: scaling to millions of users on AWS", "a-scale", "covered", ["a-scale"], "None."),
 ("Object-oriented design (six exercises)", "none", "filled in v18", ["sd-lld"], "New lesson sd-lld covers LRU cache and parking lot; call centre, deck of cards, hash table and chat remain exercises."),
 ("Anki flashcards", "none", "filled in v18", ["sd-primer"], "docs/anki_system_design.csv exports every quiz question of the System Design track as flashcards."),
 ("Under development: MapReduce", "0 mentions", "open", [], "Not filled in v18."),
 ("Under development: consistent hashing and scatter-gather", "sd-partition, sd-lb", "covered", ["sd-partition", "sd-lb"], "None."),
]
EXTRAP = [  # what the primer lacks for 2026 AI engineering -> where the Atlas covers it
 ("LLM serving: KV cache, batching, prefill/decode, routing", "covered", ["i-batch", "i-pd", "i-mem", "sd-ai-chat"], "Existing lessons."),
 ("Model gateway, routing and fallbacks", "covered + extended", ["a-gateway", "sd-edge"], "sd-edge adds the gateway-as-reverse-proxy view."),
 ("Vector and hybrid retrieval infrastructure", "covered", ["e-vector", "sd-ai-rag", "sd-searchidx"], "Existing lessons; sd-datastores places vector among the families."),
 ("Agent platform: durable execution, queues, idempotency", "covered", ["t-durable", "sd-ai-agents", "b-resilience", "sd-txn"], "Existing lessons."),
 ("Rate limits and quotas for model APIs", "filled in v18", ["sd-ratelimit", "b-resilience"], "sd-ratelimit adds token budgets, quotas, fairness and shedding."),
 ("Availability of chained agent calls", "filled in v18", ["sd-availability"], "p to the n with illustrative numbers."),
 ("Multi-tenant isolation", "partial", ["sd-ai-agents", "a-gateway", "a-scale"], "Per-tenant budgets in sd-ratelimit; a full isolation lesson (data, compute, keys) is still open."),
 ("Observability and eval pipelines", "covered", ["t-agentops", "t-evalfound", "f-obs"], "Existing lessons."),
 ("Cost modelling", "covered", ["a-cost", "f-econ"], "Existing lessons."),
]
DATED_SOUND = [
 ("Sound", "Scalability, CAP, replication, sharding, caching and queue trade-offs", "These rest on physics and trade-offs, not products; the Atlas lessons teach the same ideas."),
 ("Sound", "Four-step interview method and estimation habit", "Structure is tool-independent and still how interviews run."),
 ("Dated", "No mention of Kubernetes, containers, serverless, gRPC, circuit breakers, observability, multi-tenancy, vector search or LLMs", "Counted in README text (docs/sdp_facts.json readme_term_mentions)."),
 ("Dated", "Company architecture table: 22 High Scalability posts dated 2009 to 2017", "Useful history, not current practice."),
 ("Dated", "Security section says 'This section could use some updates.'", "The primer's own statement."),
 ("Dated", "146 README links use plain http", "Counted from README; modern browsers upgrade or warn, and some targets have moved."),
 ("Mislabel", "The DynamoDB row links the Dynamo paper", "The paper is titled 'Dynamo: Amazon's Highly Available Key-value Store' and Werner Vogels' post says Dynamo is internal and not an external service."),
 ("Maintenance", "7 master commits in 2026, all link or grammar fixes; last 2026-03-19", "git log of the review clone; pushed_at metadata (2026-09-15) is later and unexplained."),
]
BEST5 = [
 ("How to approach a system design interview and Back-of-the-envelope", "A repeatable structure and estimate habit; map each step to an Azure design review (requirements, estimate, components, scale)."),
 ("CAP, consistency and availability patterns (including the nines)", "Gives the vocabulary behind Azure SLAs and Cosmos DB consistency choices; pair with sd-availability to compute composites."),
 ("Database: replication, federation, sharding, denormalization", "The decisions behind picking and partitioning Azure SQL, Cosmos DB or PostgreSQL; pair with sd-datastores."),
 ("Cache: where to cache and the update strategies", "Cache-aside, write-through and write-behind map directly onto Azure Cache for Redis designs and semantic caches for LLMs."),
 ("Asynchronism: queues, task queues and back pressure", "The seed of durable agent workflows and Service Bus style buffering; pair with t-durable and sd-ratelimit."),
]
AUDIT = [
 ("Primer: reverse proxy", r"reverse proxy"), ("Primer: DNS and routing policies", r"routing polic"), ("Primer: service discovery", r"service discovery"),
 ("Primer: SQL vs NoSQL decision", r"sql versus nosql|access pattern"), ("Primer: federation", r"federation"), ("Primer: denormalization", r"denormaliz"),
 ("Primer: wide-column and graph stores", r"wide-column"), ("Primer: availability nines", r"downtime"), ("Primer: series and parallel availability", r"composite"),
 ("Primer: rate limiter design", r"token bucket"), ("Primer: object-oriented design interview", r"low-level design"), ("Primer: LRU cache", r"LRU"),
 ("Primer: top-K sales rank", r"sales rank|top-K"), ("Primer: Anki flashcards", r"Anki"), ("2026: model API quotas (TPM and RPM)", r"tokens-per-minute|tokens per minute"),
 ("2026: Retry-After and 429 handling", r"Retry-After"), ("2026: load shedding", r"load shedder"), ("2026: agent-chain availability", r"agent-chain|chain success"),
 ("2026: LLM gateway as reverse proxy", r"model gateway|LLM gateway"), ("2026: vector as a datastore family", r"vector (index|search)"),
 ("Primer review: maintenance state", r"link or grammar|maintenance state|not archived"), ("Primer review: dated content", r"dated|Kubernetes, containers|no mention of Kubernetes"),
 ("Primer review: dead and bot-blocked links", r"bot-blocked|link check|dead"), ("Primer review: DynamoDB label", r"DynamoDB row"),
]

SPOT_CHECKS = [  # second-network checks (WebFetch tool, different egress than the review box), 26 Nov 2026
 dict(url="http://ksat.me/a-plain-english-introduction-to-cap-theorem", box="000 (https upgrade: certificate hostname mismatch)", second_network="loaded over http", verdict="alive; site has no valid https"),
 dict(url="http://buildnewgames.com/real-time-multiplayer/", box="000 (TLS error on https upgrade)", second_network="loaded over http (article dated Jul 2012)", verdict="alive; https upgrade fails"),
 dict(url="https://web.archive.org/web/20220530193911/https://www.lecloud.net/post/7295452622/scalability-for-dummies-part-1-clones", box="000 (TLS error)", second_network="loaded (Scalability for Dummies, part 1)", verdict="alive; box proxy failure, not rot"),
 dict(url="https://web.archive.org/web/20210505130322/https://www.palantir.com/2011/10/how-to-rock-a-systems-design-interview/", box="000 (TLS error)", second_network="loaded", verdict="alive; box proxy failure, not rot"),
 dict(url="http://qnimate.com/overview-of-redis-architecture/", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="http://restcookbook.com/Basics/hateoas/", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="http://stackoverflow.com/questions/5970383/difference-between-tcp-and-udp", box="403", second_network="loaded", verdict="alive; 403 was bot blocking"),
 dict(url="https://www.nginx.com/resources/glossary/layer-4-load-balancing/", box="403", second_network="returned the generic F5 NGINX Enterprise landing page, not a glossary article", verdict="rotted: the glossary content is gone or moved"),
 dict(url="http://techblog.netflix.com/", box="403 (final URL https://netflixtechblog.com/)", second_network="404", verdict="moved: the old host no longer serves the blog; the new home is netflixtechblog.com"),
 dict(url="http://aiddroid.com/10-tips-optimizing-mysql-queries-dont-suck/", box="500", second_network="403", verdict="unverified (blocked on both networks)"),
 dict(url="https://infolab.stanford.edu/~backrub/google.html", box="000 (TLS error)", second_network="500", verdict="unverified (failed on both networks)"),
]
