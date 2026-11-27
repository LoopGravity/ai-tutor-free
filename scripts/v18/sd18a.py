"""v18 System Design track, Level 6 (part 1): the request path, datastore families, availability math."""
from common18 import R, Q, T, SUBJ, C, L, PRIMER, WAF, DDIA
S = []
# ------------------------------------------------------------------ sd-edge
sid = "sd-edge"
S.append(SUBJ(sid, "The Request Path: DNS, Reverse Proxies, API Gateways and Service Discovery",
 "Every request crosses names, proxies and registries before it reaches your code. The System Design Primer covers these as separate building blocks; an AI platform adds one more layer, the model gateway, built from the same parts.",
 "A request first resolves a name (DNS), then reaches a public entry point (a reverse proxy or API gateway), which picks a healthy instance of a service it found through a registry (service discovery). Each layer answers a different question: where is the service, who may call it, and which copy should serve this call.\n\nDNS routes coarsely and caches by TTL, so it is a poor tool for fast failover. A reverse proxy terminates TLS, buffers slow clients, routes by path and balances load. An API gateway adds identity, quotas and versioning. Inside a cluster, service discovery replaces hard-coded addresses. An LLM gateway is a reverse proxy that routes by model and enforces token budgets.",
 "Draw the request path for an internal chat assistant: public DNS name, edge proxy, API gateway, chat service, embeddings service and two model backends. For each hop write what it knows, what it caches, how long a stale answer lives and what the client sees when it fails. Then add a second region and decide which hop does the failover.",
 [T(sid, "dns", "DNS: naming, TTLs and routing policies",
   "DNS maps names to addresses and is the first routing decision in most systems. Answers are cached by resolvers for the record's time to live (TTL), so a change propagates only as fast as caches expire, which makes DNS a slow failover tool. Managed DNS services add routing policies on top of plain answers. Amazon Route 53, for example, documents simple, failover, geolocation, geoproximity, latency, weighted, multivalue and other policies. Use weighted records for gradual migrations, latency or geolocation records to steer users to a nearby region, and health-checked failover for active-passive setups. Keep TTLs short on records you may need to move, and remember clients can ignore TTLs.",
   [("Caching and TTL", "A low TTL speeds up change but raises query volume; a high TTL is cheap and slow to fix. Pick per record, not per zone."),
    ("Routing policies", "Weighted, latency, geolocation and failover policies are all answers computed at query time; none of them sees an individual request."),
    ("DNS is not a load balancer", "Round-robin answers spread new connections roughly evenly but cannot drain a bad node or react to load; use a proxy for that.")]),
  T(sid, "proxy", "Reverse proxies and API gateways",
   "A reverse proxy sits in front of servers and forwards client requests to them. The NGINX documentation describes the core loop: send the request to a proxied server, fetch the response, return it to the client, with optional header rewriting and response buffering. Buffering protects application workers from slow clients; disabling it suits streaming responses such as token-by-token model output. The same component usually terminates TLS, compresses, caches static answers, and balances across a named group of servers. An API gateway is a reverse proxy with product features: authentication, per-key quotas, request transformation, versioning and analytics. Keep business logic out of both, because they sit on every request path.",
   [("What the proxy does", "Terminate TLS, route by host and path, rewrite headers, buffer or stream responses, balance across upstreams."),
    ("Buffering versus streaming", "Buffering shields workers from slow clients; streaming LLM tokens needs buffering off on that route or the user sees nothing until the end."),
    ("Gateway concerns", "Identity, rate limits, quotas, schema and version routing; these are policy, so keep them declarative and auditable.")]),
  T(sid, "discovery", "Service discovery and the model gateway",
   "Instances come and go, so callers need a way to find healthy ones. Client-side discovery has the caller query a registry and choose an instance; server-side discovery hides this behind a proxy or virtual address. Kubernetes publishes DNS names for Services (my-svc.my-namespace.svc.cluster-domain.example), and a headless Service resolves to the set of pod IPs rather than one virtual address. Registries stay accurate through heartbeats or health checks with a TTL, so dead instances age out. An LLM gateway applies the same pattern with extra keys: route by model alias, fall back to another deployment or region, and attach per-tenant policy. The alias gives you freedom to swap backends without touching clients.",
   [("Registration and expiry", "Heartbeat with a TTL, or health-check from the registry; remove after failures, add after consecutive passes."),
    ("Kubernetes DNS names", "Normal Services resolve to a cluster IP; headless Services resolve to pod IPs and leave selection to the client."),
    ("Model aliases", "Clients ask for 'smart' or 'fast'; the gateway maps that to a deployment and region and can change the mapping during an incident.")])],
 [Q("A DNS record has a 1-hour TTL and you need to fail over in under a minute. What is the best fix?", ["Put a health-checked proxy or low-TTL record in front and fail over there", "Wait for the TTL to expire", "Add more DNS servers", "Switch to UDP"], 0, "Resolvers cache answers for the TTL, so fast failover needs a layer that does not depend on cache expiry, or a short TTL chosen in advance."),
  Q("Which route should have proxy buffering turned off?", ["Streaming token output from a model", "Static images", "A JSON health endpoint", "A login page"], 0, "Buffering holds the response until it is complete, which defeats token streaming; the NGINX docs describe disabling it for fast interactive clients."),
  Q("In Kubernetes, what does a headless Service resolve to?", ["The set of IPs of the pods behind it", "A single cluster IP", "The node IP", "Nothing"], 0, "The Kubernetes DNS docs state that headless Services resolve to all selected pod IPs and clients choose among them."),
  Q("An instance stops heartbeating. What should the registry do?", ["Expire it after the TTL so it stops receiving traffic", "Keep routing to it", "Restart the cluster", "Double its weight"], 0, "TTL expiry is how a registry converts silence into a failure signal without a human in the loop.")],
 [R("NGINX documentation: Reverse Proxy", "https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/", "docs", "intro", "Primary documentation for proxy_pass, header handling and response buffering; shows exactly what a reverse proxy changes about a request."),
  R("Kubernetes: DNS for Services and Pods", "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/", "docs", "intermediate", "Explains Service DNS names, namespaces, headless Services and SRV records, the discovery mechanism most container platforms use."),
  R("Amazon Route 53: Choosing a routing policy", "https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html", "docs", "intro", "One-page catalogue of DNS routing policies (failover, latency, weighted, geolocation and more) that shows what DNS can and cannot decide."),
  R("Azure API Management: llm-token-limit policy", "https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy", "docs", "intermediate", "Shows an API gateway acting as an LLM gateway: per-key token rate limits and quotas, Retry-After headers and 429 or 403 responses."),
  PRIMER],
 L("Three layers answer three questions. DNS tells a client roughly where to go and is cached by TTL. A reverse proxy or gateway is the single front door that terminates TLS, applies policy and picks an instance. Service discovery keeps the list of healthy instances current. Confusing the layers, for example using DNS as a fast failover mechanism, is the classic way to build an outage into the design.",
   ["Resolve the public name with a deliberate TTL and, if needed, a routing policy for region choice.",
    "Terminate TLS at a reverse proxy and route by host and path; decide per route whether to buffer or stream.",
    "Put identity, quotas and versioning in the API gateway, not in each service.",
    "Register instances with heartbeats or health checks so the proxy only sees healthy ones.",
    "For model traffic, route by alias with ordered fallbacks and per-tenant token limits."],
   "A team runs two chat instances and one embeddings instance behind a proxy. When one chat instance stops heartbeating, the registry expires it after ten seconds and every request goes to the survivor; when every instance has expired the proxy returns 503, which is the signal to page someone. The same table drives model routing: the alias 'smart' prefers a European deployment and falls back to a US one while the first is marked down.",
   "s_edge.py",
   ["Using DNS round-robin as the only load balancing and failover mechanism.", "Leaving response buffering on for streaming model output so users wait for the whole answer.", "Hard-coding instance addresses in clients so scaling or replacement requires redeploys.", "Putting business rules into the gateway, which then becomes a deploy bottleneck on every request path."],
   "Illustrative scenario: an Azure-based AI platform puts Azure Front Door or Application Gateway at the edge, API Management as the policy layer with per-key token limits, and AKS Services for internal discovery. The architecture review should state, per hop, what is cached, for how long, and what the caller sees when that hop fails.",
   ["DNS is coarse routing with caching; it is not a fast failover tool.", "A reverse proxy is the one place for TLS, routing, buffering and balancing; keep it free of business logic.", "An LLM gateway is the same pattern with model aliases, fallbacks and token budgets.", "Service discovery turns silence into failure through heartbeats and TTLs."],
   """flowchart LR
  C["Client"] --> D["DNS: name to region, cached by TTL"]
  D --> E["Edge proxy: TLS, routing, buffering"]
  E --> G["API gateway: identity, quotas, versions"]
  G --> R[("Registry: healthy instances")]
  R --> S1["Chat instance 1"]
  R --> S2["Chat instance 2"]
  G --> M["Model gateway: alias to backend with fallback"]
  M --> B1["Deployment EU"]
  M --> B2["Deployment US"]""",
   "Flow from client through DNS, edge proxy and API gateway to a registry of service instances and a model gateway with two deployments.")))

# ------------------------------------------------------------------ sd-datastores
sid = "sd-datastores"
S.append(SUBJ(sid, "Choosing a Datastore: Relational, Key-Value, Document, Wide-Column, Graph and Vector",
 "The primer explains the four classic NoSQL families and the SQL-versus-NoSQL choice. In 2026 you also choose where embeddings live. This lesson gives one decision frame for all of them, with a runnable comparison.",
 "Pick the store from the access pattern, not from fashion. Relational databases give joins, constraints and transactions. Key-value stores give primary-key lookups at scale. Document stores keep nested records that are read as a unit. Wide-column stores spread rows by partition key and favour queries you designed up front. Graph stores make multi-hop traversals cheap. Vector indexes answer 'what is most similar to this embedding'.\n\nTwo techniques cut across the families. Denormalization copies data to make reads cheap and makes updates harder. Federation splits databases by function, such as users, products and orders, which relieves write pressure but turns cross-database joins into application code.",
 "Take a support assistant that stores users, tickets, a knowledge base and conversation history. For each data set, write the dominant access pattern, whether you need joins or transactions, the growth rate and the consistency you can tolerate. Choose a store family for each, then justify keeping two of them in one engine if you can.",
 [T(sid, "families", "The five families and when each wins",
   "Match each family to its strength. Relational: structured data with joins, constraints and ACID transactions, scaled by replicas, federation and sharding. Key-value: lookups by key for sessions and carts at very high throughput. Document: self-contained records such as profiles or catalogue entries, queried by fields. Wide-column: massive write volumes partitioned by key, with tables designed around specific queries. Graph: relationships as first-class data, where friends-of-friends or fraud rings are traversals rather than repeated joins. Vector: nearest-neighbour search over embeddings for retrieval. Many platforms offer several in one service; Azure Cosmos DB lists NoSQL, MongoDB, Cassandra, Gremlin, Table and PostgreSQL APIs plus vector search.",
   [("Relational", "Joins, constraints and transactions; scale reads with replicas, writes with federation or sharding."),
    ("Key-value, document, wide-column", "Increasing structure: key only, nested record, query-first partitioned rows. All trade ad-hoc queries for scale."),
    ("Graph and vector", "Graph for multi-hop relationships; vector for similarity. Both can also live as a feature of a general-purpose engine.")]),
  T(sid, "tradeoffs", "Denormalization, federation and the cost of copies",
   "Denormalization stores redundant copies, for example the author name inside every post row, so reads avoid joins. It speeds read-heavy workloads and moves complexity into writes: every copy must be updated or tolerated as stale. Federation splits a database by function, so users, products and orders each get their own database. Writes and storage are spread out and each database stays small enough to cache, but joins across databases move into application code and some transactions become distributed. The lesson's code renames a user and shows the denormalized copy going stale while the join stays correct. Decide deliberately which fields may be stale and for how long.",
   [("Why denormalize", "Read paths dominate many products; one precomputed row beats a five-table join at peak."),
    ("The write tax", "Each copy needs an update path (trigger, event, rebuild job) or an accepted staleness window."),
    ("Federation", "Split by function to scale writes and shrink working sets, at the price of application-side joins and harder transactions.")]),
  T(sid, "dynamo", "Dynamo's lesson: availability, versions and application-level merging",
   "The Dynamo paper explains why Amazon built a primary-key store: services such as shopping carts, session management, sales rank and product catalogue did not need relational queries, and a relational database would limit scale and availability. Dynamo accepts writes even when some replicas are unreachable, using quorum settings (R, W, N) and a sloppy quorum with hinted handoff, and it keeps multiple versions of an object so the application can merge them. The cart example shows the principle: an add must never be lost, so conflicting carts are merged rather than rejected. Remember that the primer's table labels this paper as DynamoDB; the paper describes the internal Dynamo store.",
   [("Quorums", "R plus W greater than N gives quorum-like reads and writes; setting W to 1 maximises write availability at the cost of consistency."),
    ("Versions and merging", "Divergent versions are kept and merged by the application, as with shopping carts, instead of being rejected."),
    ("Mapping to your design", "If an operation must never fail, design the merge rule first; the storage choice follows from it.")])],
 [Q("A workload reads a user's cart by id at very high rates and never queries across carts. Which family fits best?", ["Key-value", "Graph", "Relational with five joins", "Vector"], 0, "Pure primary-key access is the key-value sweet spot; the Dynamo paper cites carts and sessions as exactly this pattern."),
  Q("What is the main cost of denormalization?", ["Every copy must be kept in sync or tolerated as stale", "Slower reads", "No indexes allowed", "Loss of SQL"], 0, "Reads get cheaper while writes must update or reconcile every copy, as the lesson's stale-author example shows."),
  Q("You need 'documents most similar to this question' for retrieval-augmented generation. Which capability is required?", ["Vector similarity search", "A graph traversal", "A foreign key", "A larger TTL"], 0, "Similarity over embeddings is what vector indexes provide, either in a dedicated store or as a feature of a general-purpose database."),
  Q("Which statement about the primer's DynamoDB row is accurate?", ["It links the Dynamo paper, which describes an internal key-value store", "It links the DynamoDB pricing page", "It describes a graph database", "It links a 2026 benchmark"], 0, "The linked paper is titled 'Dynamo: Amazon's Highly Available Key-value Store', and Werner Vogels' post says Dynamo is internal technology, not an external service.")],
 [R("Dynamo: Amazon's Highly Available Key-value Store (Werner Vogels' post with the full paper)", "https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html", "paper", "advanced", "The original paper: primary-key interface, quorums, sloppy quorum with hinted handoff, versioning and application-assisted conflict resolution, with the shopping cart as the running example."),
  R("Azure Cosmos DB documentation overview", "https://learn.microsoft.com/en-us/azure/cosmos-db/choose-api", "docs", "intermediate", "Shows one managed service exposing NoSQL, MongoDB, Cassandra, Gremlin, Table and PostgreSQL APIs plus vector search, a practical view of how the families blur."),
  DDIA, PRIMER],
 L("There is no best database, only a best fit for an access pattern. Ask five questions: how is the data read, do you need joins or transactions, how fast does it grow, what staleness is acceptable, and does a query mean similarity rather than equality. The answers point at a family, and the same engine can often serve two of them, which reduces operational surface.",
   ["List each data set with its dominant read and write pattern.",
    "Mark where joins, constraints or multi-row transactions are required; those favour relational.",
    "Mark primary-key-only paths; those can use key-value or document stores.",
    "Mark multi-hop relationships and similarity queries; consider graph and vector capabilities.",
    "Decide what you will denormalize or federate, and write down the staleness you accept."],
   "A support assistant keeps customers, tickets and billing in a relational database because it needs joins and transactions. Conversation state is read by id and expires, so it lives in a key-value store. The knowledge base needs semantic search, so its embeddings sit in a vector column or index next to the source text. The ticket list page copies the customer name into a denormalized view, and a rename event refreshes it within a minute.",
   "s_datastores.py",
   ["Choosing a store because it is popular rather than from the access pattern.", "Denormalizing without an update path, then discovering stale copies in production.", "Running a separate specialised store for each need and paying the operational cost of five systems for a small data set.", "Treating a vector index as exact search; approximate indexes trade recall for speed and need evaluation."],
   "Illustrative scenario: an Azure architect compares Azure SQL for transactional data, Cosmos DB for key-based and document access, and a vector index for retrieval. The decision record names the dominant access pattern per data set, the consistency level accepted and the cost driver, rather than a single 'standard database'.",
   ["Choose from access patterns, not from fashion.", "Denormalization trades write complexity for read speed; always pair it with an update path.", "Federation splits by function and moves joins into the application.", "Vector search is another access pattern, often a feature of an existing store."],
   """flowchart TD
  A["Dominant access pattern"] --> B{"Joins or transactions?"}
  B -->|yes| R["Relational"]
  B -->|no| C{"Similarity query?"}
  C -->|yes| V["Vector index"]
  C -->|no| D{"Multi-hop relationships?"}
  D -->|yes| G["Graph"]
  D -->|no| E{"By key only?"}
  E -->|yes| K["Key-value or document"]
  E -->|no| W["Wide-column with query-first keys"]""",
   "Decision tree from access pattern to relational, vector, graph, key-value or document, and wide-column stores."),
 case=C("Amazon", "Dynamo: Amazon's Highly Available Key-value Store (SOSP 2007)", "https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html",
  "Amazon built Dynamo because many services, such as shopping carts, session management and sales rank, needed only primary-key access and a relational database would limit their scale and availability. Dynamo keeps accepting writes during failures by using quorum settings with a sloppy quorum and hinted handoff. It stores multiple versions of an object and lets the application merge them, as the shopping cart does. The paper describes this as trading consistency for availability under certain failure scenarios.", "sd-datastores")))

# ------------------------------------------------------------------ sd-availability
sid = "sd-availability"
S.append(SUBJ(sid, "Availability in Numbers: Nines, Composite SLAs and the Agent-Chain Penalty",
 "The primer introduces availability in nines and series versus parallel components. Cloud architects need to turn that into a number for a whole workload, and AI agents make the series problem worse because one task chains many fallible calls.",
 "Availability is the fraction of time a system works. Nines are shorthand: 99.9% allows about 43 minutes of downtime in a 30-day month, 99.99% about four. Components in series, where all must work, multiply: two services at 99.95% and 99.99% give about 99.94%. Components in parallel, where either suffices, multiply their unavailabilities: a fallback path raises the combined figure sharply, if failures are independent.\n\nAn agent that must complete twenty tool and model calls in sequence is a series system. Even at 99.9% per call the chain succeeds about 98% of the time, so retries, fallbacks, checkpoints and durable execution matter more than another nine on any one component.",
 "Take an agent workflow with eight steps: gateway, retrieval, model call, tool call, second model call, database write, queue publish and notification. Assign each a success rate from your own telemetry, compute the chain probability, then add one retry or fallback to the three weakest steps and recompute. Note which assumptions (independence, shared regions) make the new number optimistic.",
 [T(sid, "nines", "Nines, error budgets and what they cost",
   "Convert any availability target into allowed downtime by multiplying the unavailability by the window length. 99.9% over a 30-day month is about 43 minutes, 99.95% about 22 minutes, 99.99% about 4.3 minutes and 99.999% about 26 seconds, which matches Microsoft's published table within rounding. An error budget is that allowance treated as spendable: deploys, experiments and incidents all draw from it. Distinguish an SLA, a contract with financial consequences, from an SLO, an internal target. The Azure guidance advises setting the workload objective from the business need, not just from the product of vendor SLAs, and measuring it with SLIs over a defined window.",
   [("From nines to minutes", "Downtime allowed equals (1 minus availability) times the window; a table in your head beats a calculator mid-incident."),
    ("SLA versus SLO versus SLI", "SLA is contractual, SLO is the internal target, SLI is the measurement; alert on SLIs that predict an SLO breach."),
    ("Error budgets", "Treat allowed downtime as budget; when it is spent, reliability work outranks features.")]),
  T(sid, "composite", "Series, parallel and composite availability",
   "For components that all must work, multiply their availabilities. Microsoft's example: App Service at 99.95% and SQL Database at 99.99% gives 99.94%. For redundant independent paths, multiply the unavailabilities and subtract from one: database or queue gives 1 minus 0.0001 times 0.001, which is 99.99999%, and the whole system is about 99.95%. Include only components on the customer-critical path, and include shared dependencies such as identity, DNS or the front door once, not per region. Redundancy inside one region or behind one provider is not independent, so the parallel formula overstates the benefit there. Recompute published example totals yourself; the lesson's code shows a figure that does not reproduce.",
   [("Series: multiply", "Every extra hard dependency lowers the ceiling; count only the ones that sit on the critical path."),
    ("Parallel: multiply the failures", "Independent fallbacks help enormously; shared infrastructure silently breaks the independence assumption."),
    ("Shared versus regional", "Compute shared services once and regional services per region, then combine as shared times parallel of regions.")]),
  T(sid, "agents", "The agent-chain penalty and how to beat it",
   "Agents turn availability into a long series: each model call, tool call and write must succeed. With independence assumed, n steps at success rate p succeed with probability p to the power n, so 20 steps at 99.9% succeed about 98.0% of the time and at 99% only about 81.8%. Retries lift per-step success, but only for transient errors, and they add latency and cost. Better levers are durable execution that resumes after the failed step rather than restarting, idempotency keys so retries do not repeat side effects, fallback models or providers, and shorter chains. Measure end-to-end task success as its own SLI, because per-call dashboards hide the multiplication.",
   [("Chain success", "p to the n: the longer the plan, the more each step's reliability matters."),
    ("Retries and their limit", "Retries fix transient faults, not provider outages, and retry storms can cause the next outage."),
    ("Resume, do not restart", "Checkpoint after each step so a failure costs one step, not the whole run; pair with idempotency keys.")])],
 [Q("Two hard dependencies have 99.95% and 99.99% availability. What is the approximate composite?", ["99.94%", "99.99%", "99.97%", "100%"], 0, "Series availability multiplies: 0.9995 times 0.9999 is about 0.9994."),
  Q("A fallback queue (99.9%) is added in parallel to a database (99.99%). The combined path is approximately:", ["99.99999%", "99.9%", "99.95%", "99.89%"], 0, "Parallel paths multiply unavailabilities: 1 minus (0.0001 times 0.001) is 99.99999%, provided failures are independent."),
  Q("An agent chains 20 calls at 99.9% each. Assuming independence, task success is about:", ["98.0%", "99.9%", "99.0%", "90%"], 0, "0.999 to the power 20 is about 0.980."),
  Q("Why can two deployments in the same region overstate the parallel formula?", ["Shared dependencies make failures correlated", "Parallel is always exact", "Regions do not exist in Azure", "Retries are free"], 0, "The formula assumes independence; shared regions, networks or pipelines correlate failures, as the Azure guidance warns.")],
 [WAF,
  R("Azure reliable-web-app pattern: SLA calculation", "https://github.com/Azure/reliable-web-app-pattern-dotnet/blob/main/assets/sla-calculation.md", "repo", "intermediate", "A worked composite SLA for a hot-path web app across one and two regions, with shared and regional services tabulated; a template for your own reliability review."),
  R("Microsoft Azure resiliency whitepaper (composite SLA section)", "https://azure.microsoft.com/mediahandler/files/resourcefiles/resilience-in-azure-whitepaper/resiliency-whitepaper-2022.pdf", "paper", "intermediate", "Contains the web app plus SQL Database example and the queue fallback that raises the composite, including the trade-offs of the added complexity."),
  PRIMER],
 L("Availability numbers compose. Hard dependencies multiply and push the total down; independent fallbacks multiply failures and push it up. The calculation is only as honest as its assumptions: which components are really on the critical path, and whether failures are really independent. Agents add the twist that one user task is a long series, so the per-step number matters more than it looks.",
   ["Define the critical user flow and list every service it needs.",
    "Multiply the availabilities of dependencies that must all work.",
    "For each independent fallback, replace the pair with 1 minus the product of their unavailabilities.",
    "Count shared services once, regional services per region, and note any correlation.",
    "For agent workflows compute p to the n, then add checkpoints, idempotent retries and fallbacks and recompute."],
   "A web app on App Service with SQL Database computes to about 99.94%. Adding a queue that buffers writes when the database is down lifts the pair to 99.99999%, so the total is bounded by the web tier at about 99.95%. The same team then models an eight-step agent flow at 99.9% per step, gets about 99.2%, and decides durable execution with a fallback model is worth more than upgrading any single component.",
   "s_availability.py",
   ["Multiplying every service in the architecture diagram, including ones off the critical path.", "Counting two instances behind the same dependency as independent.", "Quoting vendor SLAs as your own SLO without checking what each SLA actually covers.", "Adding retries without idempotency, which turns an availability fix into duplicated side effects."],
   "Illustrative scenario: an architecture review for an Azure AI workload tabulates Front Door, Entra ID, API Management, the model deployment and the database, computes the single-region composite, and shows that adding a second region only helps once the shared services are counted once and the model quota is available in both regions.",
   ["Series multiplies, parallel multiplies failures; independence is the hidden assumption.", "Set the workload SLO from the business need, then check it against the composite.", "Agents are long series; measure end-to-end task success.", "Durable execution, idempotency and fallbacks beat chasing another nine on one component."],
   """flowchart LR
  U["User request"] --> W["Web tier 99.95%"]
  W --> P{"Data path"}
  P --> D["Database 99.99%"]
  P --> Q["Queue fallback 99.9%"]
  D --> OK["Request served"]
  Q --> OK
  OK --> A["Agent step 1 .. n: each must succeed"]""",
   "Series web tier feeding a parallel database or queue path, followed by an agent chain of steps that must all succeed."),
 case=C("Microsoft", "Reliable web app pattern: composite SLA calculation", "https://github.com/Azure/reliable-web-app-pattern-dotnet/blob/main/assets/sla-calculation.md",
  "The pattern sets a requirement that the combined SLA of all components on the hot path exceeds 99.9%. It tabulates each Azure service's SLA, such as App Service, Redis, SQL, Storage, Key Vault and App Configuration, plus Private Link for each. Because the single-region result is below the target, it deploys to two regions, with shared services such as Front Door, Entra ID and Private DNS counted once. The document reports a combined two-region figure above the 99.9% target.", "sd-availability")))
