"""v21 System Design L7 (tenancy, MapReduce, transport) and Data L6 (lakehouse tables, idempotent pipelines)."""
from common21 import R, Q, T, SUBJ, C, L, ARX
S = []
MR_PDF = "https://static.googleusercontent.com/media/research.google.com/en//archive/mapreduce-osdi04.pdf"
# ------------------------------------------------------------------ sd-tenancy
sid = "sd-tenancy"
S.append(SUBJ(sid, "Multi-Tenant Isolation: Silo, Pool, Row-Level Security and Noisy Neighbours",
 "Almost every AI product is a multi-tenant SaaS: many customers share the same services, databases and model capacity. Two failures dominate: one tenant seeing another's data, and one tenant's load starving everyone else. Both are design decisions you make early, and both get worse once agents query data on a user's behalf.",
 "AWS's SaaS Lens names three models. Silo gives each tenant dedicated resources, such as its own database; pool shares resources among tenants; bridge mixes the two per service. In a pooled store every row carries a tenant id and every query must filter on it. Enforce that in one place, a repository layer or the database itself: PostgreSQL row-level security attaches a policy to the table so queries only see permitted rows. Azure's architecture guide calls the load problem the noisy-neighbour antipattern and treats it as resource governance: quotas, throttling and rate limits per tenant.\n\nCommon mistake: relying on every developer to remember the WHERE tenant_id clause.",
 "Drill: add an 'admin' path to the code that lists rows for all tenants, and make it require an explicit flag that is logged. Then add a third tenant and a weighted limiter that gives a premium tenant twice the share; print what each tenant is served.",
 [T(sid, "models", "Silo, pool and bridge",
   "In the silo model tenants get dedicated resources, for example a separate database or a whole stack each, which simplifies isolation and per-tenant cost tracking but costs more to run and operate. In the pool model tenants share scalable infrastructure, the classic multi-tenancy that gives economies of scale. The SaaS Lens adds the bridge model to acknowledge that most systems mix both: some services pooled, others siloed, decided per service by the regulatory profile of the data and noisy-neighbour risk.",
   [("Choose per service", "A pooled API tier can front siloed databases for regulated customers."),
    ("Tiers", "Premium tenants are often siloed; free tiers pooled.")]),
  T(sid, "rls", "Enforcing data isolation",
   "In a pooled database, isolation is a rule that must hold on every query. The code keeps it in a repository object that binds the tenant id once and adds it to every query, and shows the unsafe direct query returning another tenant's 'secrets' row. PostgreSQL can enforce the rule in the database: enable row level security on the table and CREATE POLICY using a session setting for the current tenant. The docs warn that superusers and roles with BYPASSRLS skip policies, and table owners do too unless you FORCE ROW LEVEL SECURITY.",
   [("Default deny", "With RLS enabled and no policy, normal users see no rows."),
    ("Agents", "Give an agent's database tool a role bound to the user's tenant, never an owner or superuser.")]),
  T(sid, "noisy", "Noisy neighbours and fairness",
   "Azure's guide describes the noisy-neighbour antipattern: because tenants share resources, one tenant's activity can hurt others. Its recommendations are governance controls such as quotas, throttling and rate limiting, plus monitoring per tenant. The code runs two tenants through a shared token-bucket limiter while acme bursts first: acme is served 18 requests and globex 1. With a limiter per tenant, each is served 9. The same idea applies to model capacity: per-tenant token budgets keep one customer's batch job from slowing everyone's chat.",
   [("Per-tenant metrics", "You cannot fix what you only measure in aggregate."),
    ("Tell clients", "The guide advises being transparent about throttling and quotas so clients handle them.")])],
 [Q("In AWS's SaaS Lens, what does the bridge model mean?", ["Mixing silo and pool across parts of the system", "A network bridge between tenants", "Copying data between tenants", "A single shared database"], 0, "Bridge acknowledges systems are rarely exclusively silo or pool."),
  Q("Which PostgreSQL roles bypass row-level security policies?", ["Superusers and roles with BYPASSRLS, and table owners unless RLS is forced", "Only read-only roles", "No roles", "Any role with SELECT"], 0, "From the PostgreSQL row security documentation."),
  Q("In the code, why does globex get only 1 request with a shared limiter?", ["Acme's burst uses the shared tokens first", "Globex is rate-limited by design", "The limiter is broken", "Globex sends fewer requests"], 0, "A shared bucket is first-come; per-tenant buckets give 9 each."),
  Q("Where should a pooled system's tenant filter be enforced?", ["In one place, such as a repository layer or database policy", "In every query by convention", "Only in the user interface", "In the model prompt"], 0, "A single enforcement point avoids one forgotten WHERE clause leaking data.")],
 [R("AWS Well-Architected SaaS Lens: Silo, Pool, and Bridge Models", "https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html", "docs", "intro", "Defines the silo, pool and bridge models used in this lesson and explains why most SaaS systems mix them per service based on data regulation and noisy-neighbour concerns."),
  R("AWS whitepaper: SaaS Tenant Isolation Strategies", "https://docs.aws.amazon.com/whitepapers/latest/saas-tenant-isolation-strategies/saas-tenant-isolation-strategies.html", "docs", "advanced", "A deeper treatment of isolation at the compute, storage and identity layers, with patterns for enforcing tenant context so isolation does not depend on each developer remembering it."),
  R("PostgreSQL documentation: Row Security Policies", "https://www.postgresql.org/docs/current/ddl-rowsecurity.html", "docs", "intermediate", "How to enable row-level security, write CREATE POLICY rules, and which roles bypass them; read the warnings about owners, superusers and BYPASSRLS before relying on RLS for tenant isolation."),
  R("Azure Architecture Center: Noisy Neighbor antipattern", "https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor", "docs", "intermediate", "Describes how one tenant's load degrades others in shared systems and how to detect and mitigate it with quotas, throttling, rate limiting and per-tenant monitoring.")],
 L("An apartment building is a pooled system: shared walls, plumbing and lifts. Good buildings give each flat its own lock (data isolation) and limit how much hot water one flat can draw at once (rate limits). A detached house is a silo: more expensive, but nothing your neighbour does reaches you. Most SaaS products are a street with both.",
   ["Decide silo, pool or bridge per service, based on data sensitivity, cost and noisy-neighbour risk.",
    "Carry tenant id in every pooled row and in the authenticated request context.",
    "Enforce the tenant filter in one place: a repository layer or database row-level security.",
    "Give each tenant quotas and rate limits for requests, storage and model tokens.",
    "Monitor per tenant and test isolation with a cross-tenant read that must fail."],
   "The code stores rows for acme and globex in one SQLite table. A tenant-bound repository returns only acme's roadmap for acme, and acme's search for 'secrets' returns nothing; the unsafe direct query returns both tenants' rows. In the load test, acme bursts first: a shared limiter serves acme 18 and globex 1, while per-tenant limiters serve 9 each. The file also shows the equivalent PostgreSQL policy.",
   "sd_tenancy.py",
   ["Leaving tenant filtering to each query author.",
    "Connecting as a table owner or superuser, which bypasses row-level security.",
    "Rate limiting globally instead of per tenant.",
    "Letting an agent's database tool run with credentials broader than the user's tenant."],
   "Illustrative scenario: a document-chat SaaS stores all customers' embeddings in one vector index. They add a mandatory tenant filter in the retrieval service, a cross-tenant test in CI, and per-tenant token budgets after one customer's bulk import slowed every other customer's chat.",
   ["Silo, pool and bridge are choices per service, not per company.",
    "Enforce tenant isolation in exactly one place, ideally the database.",
    "Noisy neighbours are a governance problem: per-tenant quotas and metrics."],
   """flowchart TD
  Q["Request with tenant id"] --> A["Auth sets tenant context"]
  A --> L{"Per-tenant rate limit OK?"}
  L -- no --> X["429 with retry hint"]
  L -- yes --> M{"Service model"}
  M -- "pool" --> P["Shared DB, RLS policy on tenant_id"]
  M -- "silo" --> S["Tenant's own database"]
  P --> R["Rows for this tenant only"]
  S --> R""",
   "Flowchart: a request carrying a tenant id sets tenant context, passes a per-tenant rate limit or gets a 429, then goes to either a pooled database with a row-level security policy or the tenant's own siloed database, returning only that tenant's rows.")))
# ------------------------------------------------------------------ sd-mapreduce
sid = "sd-mapreduce"
S.append(SUBJ(sid, "MapReduce: Batch Processing, Shuffles and Fault Tolerance by Re-execution",
 "MapReduce is the pattern behind large batch jobs, from building search indexes to preparing training data. Even if you use Spark, Beam or a warehouse, the ideas carry over: split work into independent tasks, shuffle by key, and survive machine failures by re-running tasks instead of saving state.",
 "Dean and Ghemawat's 2004 paper describes a programming model where users write a map function that turns input records into intermediate key-value pairs and a reduce function that merges all values for a key. The library partitions input, runs map tasks across machines, shuffles intermediate pairs so each key reaches one reducer, and runs reduce tasks. Re-execution is the primary fault-tolerance mechanism: if a worker fails, its tasks run again elsewhere, which only works because map and reduce are deterministic. An optional combiner does partial merging on the map side to cut network traffic.\n\nCommon mistake: writing map functions with side effects, so a re-run doubles them.",
 "Drill: in the code, make one reducer fail on its first attempt and re-execute it. Show the final counts are unchanged. Then add a skewed key that appears 1,000 times and measure how many pairs reach the busiest reducer with and without the combiner.",
 [T(sid, "model", "Map, shuffle, reduce",
   "Map reads one input split and emits pairs, such as (word, 1). The shuffle groups pairs by key, using a partition function such as hash(key) mod R to choose one of R reducers, and sorts them so each reducer sees a key with all its values. Reduce combines those values, such as summing counts. The paper's examples include word count, distributed grep, inverted indexes and distributed sort. Because the user code is only two functions, the library can handle parallelism, distribution and failures in one place.",
   [("Partitioning", "hash(key) mod R sends every occurrence of a key to the same reducer."),
    ("Locality", "The scheduler tries to run map tasks on machines that already store the input.")]),
  T(sid, "faults", "Failures, re-execution and stragglers",
   "At the scale of thousands of machines, failures are routine. The master pings workers; when one fails, its map tasks are re-run because their output was on the failed machine's local disk, and its in-progress reduce tasks are re-run too. Near the end of a job the master also launches backup copies of the remaining in-progress tasks, because a few slow machines can delay the whole job; the paper reports its sort program takes 44% longer with backup tasks disabled. All of this depends on deterministic map and reduce functions.",
   [("Idempotent tasks", "Re-running a task must produce the same output and no extra side effects."),
    ("Atomic commit", "Task outputs are written to temporary files and renamed when complete.")]),
  T(sid, "today", "Combiners, skew and modern descendants",
   "A combiner runs the reduce logic locally on each map task's output before the shuffle, which is valid when the operation is associative and commutative, such as sums. The code shuffles 14 pairs with a combiner instead of 16. Skew, where one key is far more frequent than others, still overloads one reducer. Hadoop implements the same model as open source, and later engines such as Spark keep the map, shuffle and reduce stages while holding data in memory between them. For AI work this shows up in dataset deduplication, tokenisation and evaluation at scale.",
   [("Combiner rule", "Only for associative, commutative reductions; averages need (sum, count) pairs."),
    ("Skew fixes", "Salt hot keys, pre-aggregate, or handle them separately.")])],
 [Q("What is MapReduce's primary mechanism for fault tolerance, according to the paper?", ["Re-executing failed tasks", "Replicating every task's memory", "Checkpointing every second", "Asking users to retry"], 0, "The paper names re-execution as the primary mechanism for fault tolerance."),
  Q("Why must map and reduce functions be deterministic?", ["So re-executed or backup tasks produce the same output", "So they run faster", "So the combiner can be skipped", "So keys are sorted"], 0, "Re-execution and backup tasks only give correct results with deterministic functions."),
  Q("When is a combiner valid?", ["When the reduction is associative and commutative, such as a sum", "Always", "Only for sorting", "Only when there is one reducer"], 0, "Partial merging must not change the final result."),
  Q("How much longer did the paper's sort take with backup tasks disabled?", ["44% longer", "10% longer", "Twice as long", "No difference"], 0, "Reported in the paper's discussion of backup tasks.")],
 [R("Dean and Ghemawat: MapReduce: Simplified Data Processing on Large Clusters (OSDI 2004) (Google; study only)", MR_PDF, "paper", "intermediate", "Study only: the original paper. Read sections 2 and 3 for the programming model, execution, fault tolerance by re-execution, backup tasks and the combiner; the numbers in this lesson are quoted from it."),
  R("Apache Hadoop MapReduce Tutorial", "https://hadoop.apache.org/docs/stable/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html", "docs", "intermediate", "The open-source implementation's word-count walkthrough with Mapper, Combiner and Reducer classes, job configuration and the shuffle and sort phases; useful to see the model as real code."),
  R("Designing Data-Intensive Applications (Martin Kleppmann, O'Reilly)", "https://dataintensive.net/", "book", "advanced", "The batch-processing chapter explains MapReduce, joins in batch jobs, and how later dataflow engines improved on materialising every intermediate result.")],
 L("Counting every word in a library is easy with enough helpers. Give each helper a shelf (map), have them write tallies on cards and sort the cards into boxes by first letter (shuffle), then give each box to one person to add up (reduce). If a helper goes home sick, give their shelf to someone else; that only works because counting the same shelf twice gives the same tally.",
   ["Split input into independent chunks and write a deterministic map function that emits key-value pairs.",
    "Optionally add a combiner for associative, commutative reductions.",
    "Partition intermediate keys to R reducers with hash(key) mod R; sort by key.",
    "Write a deterministic reduce function that merges all values for a key.",
    "On worker failure, re-run its tasks; near the end, run backup copies of stragglers."],
   "The code counts words in three documents with three map tasks and two reducers. One map task fails on its first attempt and is re-executed; the final counts are unchanged, with 'the' 4 times and 'cat' 2 times. With a combiner, 14 intermediate pairs cross the shuffle instead of 16.",
   "sd_mapreduce.py",
   ["Writing map or reduce functions with side effects, so re-execution duplicates them.",
    "Using a combiner for a non-associative operation such as an average of averages.",
    "Ignoring key skew, so one reducer runs far longer than the rest.",
    "Assuming retries are free when task outputs were written to external systems."],
   "Illustrative scenario: a team deduplicating a web-scale training corpus hashes each document in a map step, groups by hash in the shuffle, and keeps one document per group in reduce. Failed workers are simply re-run because hashing is deterministic.",
   ["Two user functions, map and reduce; the system handles distribution and failures.",
    "Re-execution works because tasks are deterministic.",
    "Combiners cut shuffle traffic; skew is the usual bottleneck."],
   """flowchart TD
  I["Input splits"] --> M1["Map task 1"]
  I --> M2["Map task 2"]
  I --> M3["Map task 3, failed then re-executed"]
  M1 --> C["Combiner: local partial sums"]
  M2 --> C
  M3 --> C
  C --> S["Shuffle: hash key mod R"]
  S --> R1["Reduce 1"]
  S --> R2["Reduce 2"]
  R1 --> O["Output files"]
  R2 --> O""",
   "Flowchart: input splits go to three map tasks, one of which fails and is re-executed; a combiner computes local partial sums; the shuffle partitions keys by hash to two reducers, which write output files."),
 case=C("Google (study only)", "MapReduce: Simplified Data Processing on Large Clusters", MR_PDF,
   "Google engineers built MapReduce so programmers could write a map and a reduce function and let a library handle parallelism, distribution and failures. The paper reports that upwards of one thousand MapReduce jobs were executed on Google's clusters every day. It names re-execution as the primary fault-tolerance mechanism. Study only.", sid)))
# ------------------------------------------------------------------ sd-tcpudp
sid = "sd-tcpudp"
S.append(SUBJ(sid, "TCP vs UDP (and QUIC): Streams, Datagrams and Message Framing",
 "Every API call, model stream and voice session runs over a transport. TCP gives a reliable ordered byte stream; UDP gives individual datagrams with almost no guarantees. Knowing the difference explains why you need message framing, why voice and video prefer UDP, and why HTTP/3 runs on QUIC.",
 "TCP, specified in RFC 9293, provides a reliable, ordered, connection-oriented byte stream with flow and congestion control. It does not preserve message boundaries: two sends can arrive as one read. UDP, RFC 768, sends self-contained datagrams with ports and a checksum and leaves ordering, reliability and congestion control to the application; Grigorik's High Performance Browser Networking calls it a null protocol. QUIC, RFC 9000, builds reliable multiplexed streams with TLS on top of UDP so a lost packet blocks only its own stream.\n\nCommon mistake: assuming one TCP send equals one receive.",
 "Drill: in the code, switch the TCP framing from a 4-byte length prefix to newline-delimited JSON and send a message that contains a newline inside a string. Show what breaks and how JSON escaping fixes it. Then drop two UDP datagrams and print the resend request.",
 [T(sid, "tcp", "TCP: a reliable byte stream",
   "TCP sets up a connection with a handshake, numbers every byte, retransmits what is lost and delivers bytes to the application in order. Flow control stops a fast sender overwhelming a slow receiver and congestion control shares the network. The cost is latency: the handshake adds a round trip, and a lost packet holds back everything after it until it is retransmitted, which HPBN calls head-of-line blocking. Because TCP is a stream, the application must frame its own messages, which the code shows: 'hello' and 'world' arrive as one 'helloworld' read.",
   [("Framing", "Length-prefix each message or use a delimiter the payload cannot contain."),
    ("RFC 9293", "Consolidates the TCP specification and obsoletes RFC 793.")]),
  T(sid, "udp", "UDP: datagrams and do-it-yourself reliability",
   "UDP adds little beyond IP: source and destination ports, a length and a checksum. Each datagram is delivered whole or not at all, with no ordering, no retransmission and no congestion control. That suits traffic where late data is useless, such as real-time voice, video and game state, and protocols that build their own reliability. The code numbers datagrams, detects that sequence number 2 is missing and asks for a resend, which is the start of every reliability layer built on UDP.",
   [("Message boundaries", "Preserved: one send is one datagram."),
    ("Responsibility", "The application must handle loss, reordering and pacing.")]),
  T(sid, "quic", "QUIC and HTTP/3",
   "QUIC moves reliability, streams and encryption into a protocol that runs over UDP. RFC 9000 describes it as a UDP-based multiplexed and secure transport. Each stream is ordered independently, so a lost packet delays only its stream, and connection setup combines the transport and TLS handshakes. HTTP/3 runs over QUIC. For AI systems this matters for streaming responses and real-time voice agents on lossy mobile networks, where TCP's head-of-line blocking shows up as stutter.",
   [("Streams", "Independent ordered streams inside one connection."),
    ("Choosing", "Use HTTP over TCP or QUIC for APIs; use WebRTC or QUIC-based media for real-time audio and video.")])],
 [Q("Two TCP sends of 'hello' and 'world' arrive as one read. Why?", ["TCP is a byte stream and does not preserve message boundaries", "A bug in the kernel", "UDP was used by mistake", "The receiver buffer was full"], 0, "Applications must frame messages on top of TCP."),
  Q("Which RFC specifies UDP?", ["RFC 768", "RFC 9293", "RFC 9000", "RFC 2616"], 0, "RFC 768 is the User Datagram Protocol."),
  Q("Why does QUIC reduce head-of-line blocking compared with TCP?", ["Its streams are ordered independently, so a loss delays only its stream", "It never loses packets", "It uses larger packets", "It disables encryption"], 0, "QUIC multiplexes independent streams over UDP."),
  Q("For real-time voice where late audio is useless, which property of UDP helps?", ["No retransmission delays, so new data is not held back", "Guaranteed ordering", "Built-in encryption", "Automatic congestion control"], 0, "UDP does not wait for lost data, which suits real-time media.")],
 [R("RFC 9293: Transmission Control Protocol (TCP)", "https://www.rfc-editor.org/rfc/rfc9293", "spec", "advanced", "The current TCP specification, Internet Standard 7, which consolidates decades of updates and obsoletes RFC 793. Skim the overview and connection state sections first."),
  R("RFC 768: User Datagram Protocol", "https://www.rfc-editor.org/rfc/rfc768", "spec", "intro", "The whole UDP specification fits on about three pages: ports, length, checksum and the statement that delivery and duplicate protection are not guaranteed."),
  R("RFC 9000: QUIC: A UDP-Based Multiplexed and Secure Transport", "https://www.rfc-editor.org/rfc/rfc9000", "spec", "advanced", "The QUIC transport specification: streams, connection IDs, flow control and loss handling over UDP; the basis of HTTP/3."),
  R("Grigorik: High Performance Browser Networking, Building Blocks of UDP (free online)", "https://hpbn.co/building-blocks-of-udp/", "book", "intermediate", "A readable chapter on what UDP omits, why it is called a null protocol, and NAT traversal; pair it with the TCP chapter on head-of-line blocking at hpbn.co/building-blocks-of-tcp.")],
 L("TCP is a phone call: you connect first, everything you say arrives in order, and if a word is lost the line pauses until it is repeated. UDP is a stack of postcards: each one arrives whole or not at all, possibly out of order, and nobody resends them unless you ask. QUIC is a courier service that sends many numbered parcels in separate vans, so one lost van does not hold up the others.",
   ["Pick TCP (or QUIC) when every byte matters and order matters; pick UDP when late data is useless.",
    "On TCP, frame messages: length prefix, or a delimiter the payload cannot contain.",
    "On UDP, add sequence numbers and decide what to do about loss: ignore, resend or interpolate.",
    "For APIs and model streaming, use HTTP; prefer HTTP/3 over QUIC on lossy mobile networks if your stack supports it.",
    "Measure latency and loss on real networks, not only on localhost."],
   "The code opens a real TCP connection on localhost and sends 'hello' then 'world' without framing; the receiver reads one chunk, b'helloworld'. With a 4-byte length prefix it reads two messages. It then sends numbered UDP datagrams, receives sequence numbers 0 and 1, and when number 2 is withheld it detects the gap and requests a resend of [2].",
   "sd_tcpudp.py",
   ["Assuming one TCP send equals one receive.",
    "Using a newline delimiter when payloads can contain newlines.",
    "Building reliable delivery on UDP without congestion control.",
    "Testing only on localhost, where loss and reordering almost never happen."],
   "Illustrative scenario: a voice-agent team streams audio over WebSockets on TCP and hears stutter on mobile networks. Moving the audio to WebRTC over UDP, and keeping control messages on TCP, removes the stalls caused by retransmission waits.",
   ["TCP: reliable ordered byte stream; frame your messages.",
    "UDP: datagrams with no guarantees; build what you need on top.",
    "QUIC brings TCP-like reliability with independent streams over UDP."],
   """flowchart TD
  A["Application data"] --> D{"Need every byte in order?"}
  D -- yes --> T["TCP or QUIC"]
  D -- "no, late data is useless" --> U["UDP"]
  T --> F["Frame messages with a length prefix"]
  U --> S["Add sequence numbers, detect gaps"]
  T --> H["Head-of-line blocking on loss, QUIC limits it per stream"]""",
   "Flowchart: application data goes to TCP or QUIC when every byte must arrive in order, with messages framed by a length prefix and head-of-line blocking on loss limited per stream in QUIC; otherwise to UDP with sequence numbers and gap detection.")))
# ------------------------------------------------------------------ d-lakehouse
sid = "d-lakehouse"
S.append(SUBJ(sid, "Lakehouse Table Formats: Snapshots, Atomic Commits and Time Travel",
 "Training data, evaluation sets and analytics tables now live mostly in object storage. Plain files there have no transactions, so concurrent writers corrupt tables and nobody can reproduce last month's dataset. Open table formats such as Apache Iceberg and Delta Lake add snapshots and atomic commits, which give you ACID writes, time travel and reproducible training runs.",
 "A table is a set of immutable data files plus metadata that lists which files make up each snapshot. Iceberg's spec keeps table state in metadata files and replaces the old metadata with an atomic swap; writers work optimistically and, if the table changed since they started, retry against the new state. Delta Lake keeps a transaction log, compacted into Parquet, that gives ACID properties and time travel on object stores. Reading as of an older snapshot gives the exact earlier table.\n\nCommon mistake: overwriting files in place, which breaks readers and removes history.",
 "Drill: in the code, add an expire_snapshots(keep=2) method that drops old snapshots and the data files only they reference. Show that time travel to an expired snapshot fails clearly and that the current table still reads correctly.",
 [T(sid, "files", "Files, snapshots and metadata",
   "Instead of treating a directory as a table, a table format tracks individual data files. Iceberg's spec says writers create data files in place and add them to the table only in an explicit commit, and all changes create a new metadata file that replaces the old one with an atomic swap. A snapshot is the complete set of data files at one point in time, tracked through manifests. Because data files are never modified, a reader holding an old snapshot keeps seeing a consistent table while writers commit new ones.",
   [("Manifests", "Lists of data files with statistics, so planners can skip files that cannot match a query."),
    ("Delta log", "Delta Lake records each commit as an entry in a transaction log, periodically compacted into Parquet checkpoints.")]),
  T(sid, "occ", "Optimistic concurrency and retries",
   "Two writers may commit at the same time. Each reads the current metadata, writes new data files, and tries to swap the table pointer from the version it read to its new version. Iceberg's spec describes this atomic swap as the basis for serializable isolation: if another writer committed first, the swap fails and the writer retries against the new state. The code shows writer B's first commit rejected because A committed first, then succeeding on retry with both writers' rows present, which is the lost-update problem avoided.",
   [("Compare-and-swap", "Commit only if the pointer still references the version you started from."),
    ("Conflicts", "Appends rarely conflict; concurrent updates to the same rows may need to fail.")]),
  T(sid, "travel", "Time travel, updates and housekeeping",
   "Because old snapshots remain, you can query a table as of a snapshot id or time, which makes model training reproducible: record the snapshot used for each run. Updates and deletes are usually copy-on-write, rewriting affected files into a new snapshot, or merge-on-read with delete files. Every commit adds snapshots, so tables need housekeeping: expire old snapshots, remove unreferenced files, and compact small files. The Delta Lake paper reports the format is deployed at thousands of Databricks customers.",
   [("Reproducibility", "Log the snapshot id with every training or evaluation run."),
    ("Retention", "Expiring snapshots trades history for storage; set it by policy.")])],
 [Q("How does an Iceberg commit become visible, per the spec?", ["An atomic swap of the table metadata file", "Overwriting data files in place", "Renaming the directory", "A database lock held for the whole job"], 0, "All changes create a new metadata file and replace the old one with an atomic swap."),
  Q("Writer B's commit fails because writer A committed first. What should B do?", ["Retry against the new table state", "Overwrite A's commit", "Delete the table", "Give up permanently"], 0, "Optimistic concurrency: re-read and retry."),
  Q("What does Delta Lake use to provide ACID properties on object stores?", ["A transaction log compacted into Parquet", "A separate relational database", "File locks on S3", "Daily full copies"], 0, "From the Delta Lake paper's abstract."),
  Q("How can a team make a model training run reproducible with a table format?", ["Record the snapshot id used and read as of that snapshot later", "Copy the table every day", "Never update the table", "Use only CSV files"], 0, "Time travel to a recorded snapshot gives the same data.")],
 [R("Apache Iceberg table specification", "https://iceberg.apache.org/spec/", "spec", "advanced", "The format's own specification: data files, manifests, snapshots, metadata files swapped atomically, and the optimistic concurrency rules that give serializable isolation. The commit model in the code follows its overview."),
  R("Armbrust et al.: Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores (VLDB 2020)", "https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf", "paper", "advanced", "The Delta Lake paper: why object stores make ACID hard, the transaction log compacted into Parquet, time travel, upserts and the deployment at thousands of customers."),
  R("Delta Lake documentation: introduction", "https://docs.delta.io/latest/delta-intro.html", "docs", "intro", "The open-source project's documentation with quickstarts for reading, writing, updating and time-travelling Delta tables, useful once the concepts in this lesson are clear.")],
 L("A shared spreadsheet that everyone edits at once soon breaks. A better system keeps every saved version, lets each person prepare changes separately, and makes a change official by moving one bookmark to point at the new version. If someone else moved the bookmark first, you redo your change on top of theirs. Table formats work like that bookmark, for files in cloud storage.",
   ["Write new immutable data files; never modify existing ones.",
    "Create a new snapshot listing the current files plus your new ones, in new metadata.",
    "Commit with an atomic compare-and-swap of the table pointer; on conflict, re-read and retry.",
    "Read as of a snapshot for reproducible jobs; record the id with each run.",
    "Expire old snapshots, remove orphan files and compact small files on a schedule."],
   "The code models a table as snapshots over immutable files with one pointer guarded by compare-and-swap. After three appends the table has o1, o2 and o3; reading as of snapshot 1 returns only o1 and o2. Writers A and B start from the same version; A commits first, B's commit is rejected and succeeds on retry, giving o1 to o5. A copy-on-write update leaves 6 snapshots, which is why expiry is needed.",
   "d_lakehouse.py",
   ["Overwriting files in place on object storage.",
    "Letting two jobs write a table without optimistic concurrency.",
    "Never expiring snapshots, so storage grows without bound.",
    "Training models on 'latest' without recording the snapshot."],
   "Illustrative scenario: an ML platform stores its evaluation sets as Iceberg tables. Every evaluation run logs the table snapshot id, so when a score changes the team can tell whether the model or the data changed.",
   ["A table is immutable files plus snapshots; a commit is one atomic pointer swap.",
    "Optimistic concurrency retries on conflict instead of locking.",
    "Time travel makes data, and therefore models, reproducible."],
   """flowchart TD
  W["Writer"] --> F["Write new immutable data files"]
  F --> N["New metadata: snapshot lists files"]
  N --> C{"Pointer still at version read?"}
  C -- yes --> S["Atomic swap: commit visible"]
  C -- no --> R["Re-read current state and retry"]
  R --> N
  S --> T["Readers can time travel to any kept snapshot"]""",
   "Flowchart: a writer writes new immutable files and new metadata for a snapshot, then commits with an atomic pointer swap if the table has not changed, or re-reads and retries if it has; readers can time travel to any kept snapshot."),
 case=C("Databricks", "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores", "https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf",
   "Databricks built Delta Lake because cloud object stores, implemented as key-value stores, make ACID transactions and fast metadata operations difficult. Delta Lake uses a transaction log compacted into Apache Parquet to provide ACID properties, time travel and faster metadata operations. The VLDB 2020 paper reports deployment at thousands of Databricks customers.", sid)))
# ------------------------------------------------------------------ d-pipeline
sid = "d-pipeline"
S.append(SUBJ(sid, "Idempotent Pipelines and Data Contracts: Safe Re-runs and Backfills",
 "Pipelines fail and get re-run, and backfills replay months of history. If a re-run appends duplicates, every downstream number and every training set built from it is wrong. Idempotent tasks and data contracts are the two habits that keep re-runs safe and bad batches out of production tables.",
 "A task is idempotent if running it twice gives the same result as running it once. Airflow's best-practice guide says tasks should produce the same outcome on every re-run: do not use INSERT during a re-run, use UPSERT, and read and write a specific partition, such as one keyed on data_interval_start, instead of 'the latest data'. dbt's incremental models use is_incremental() to process only new rows and a unique_key so re-processed rows update instead of duplicating. A data contract states the schema and rules a producer promises, and the pipeline checks a batch against it before publishing.\n\nCommon mistake: reading 'now' or 'latest' inside a task, so a re-run processes different data.",
 "Drill: add a late-arriving correction for order o2 to the code, re-run that day's partition, and show the upsert updates o2 without duplicating it. Then add a contract rule that amount must be non-negative and show a batch with a negative amount is quarantined.",
 [T(sid, "idem", "Idempotent tasks",
   "The code loads one day's orders twice, as a retry would. Appending gives a total of 30.0 for a day whose true total is 15.0; an upsert keyed on order id gives 15.0. The other half of idempotency is fixed inputs: each run reads a partition named by its logical date, not the newest data, so a re-run next week processes exactly the same rows. Airflow's guide applies the same rule to outputs on S3 or HDFS: write to a partition, so a re-run replaces it.",
   [("Partition overwrite", "Delete and rewrite one partition in a transaction, or upsert by key."),
    ("No now()", "Use the run's logical date, not the wall clock, inside tasks.")]),
  T(sid, "incr", "Incremental models and backfills",
   "Full rebuilds are simple but expensive. dbt's incremental materialisation adds a filter inside is_incremental() so later runs only select new or changed rows, and unique_key tells it which rows to update rather than insert, with strategies such as merge. Backfills then become a sequence of idempotent partition runs. The code builds orders_dim incrementally: after a second batch updates o3 to 7.5, the table still has three rows, not four.",
   [("Late data", "Look back a window, for example three days, and upsert, so late rows are picked up."),
    ("Full refresh", "Keep a way to rebuild from scratch when logic changes.")]),
  T(sid, "contract", "Data contracts and quarantine",
   "A data contract is the producer's promise about a dataset: column names and types, required fields, allowed values and freshness. Checking each batch against the contract before publishing turns silent corruption into a visible failure. In the code, one batch has an amount stored as a string and another renamed a column to 'amt'; both are quarantined with their violations listed instead of being merged. Contracts complement tests on the output table, which catch problems only after they land.",
   [("Fail before publish", "Validate in a staging area; publish only batches that pass."),
    ("Version contracts", "Breaking changes need a new version and a migration window.")])],
 [Q("Airflow's best-practice guide says what about INSERT during task re-runs?", ["Do not use it; replace it with UPSERT", "Always use it", "Use it with a lock", "Use it only on Mondays"], 0, "An INSERT on re-run can duplicate rows; the guide recommends UPSERT."),
  Q("In the code, what is the day's total after a retry with append-only loading?", ["30.0 instead of 15.0", "15.0", "0", "45.0"], 0, "The retry appends the same rows again."),
  Q("What does dbt's unique_key do in an incremental model?", ["Makes re-processed rows update instead of duplicating", "Encrypts the key", "Sorts the table", "Disables incremental runs"], 0, "With unique_key, matching rows are updated or replaced."),
  Q("Why read a specific partition such as data_interval_start instead of the latest data?", ["So a re-run processes exactly the same input", "It is faster", "It avoids authentication", "It compresses better"], 0, "Reading latest data makes outputs differ between re-runs.")],
 [R("Apache Airflow: Best Practices (Airflow documentation)", "https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html", "docs", "intermediate", "The guide's section on writing a DAG says tasks should give the same outcome on every re-run: no INSERT on re-run, use UPSERT, and read and write a specific partition such as data_interval_start."),
  R("dbt Developer Hub: Configure incremental models", "https://docs.getdbt.com/docs/build/incremental-models", "docs", "intermediate", "How incremental models work: the is_incremental() filter, unique_key for updates instead of duplicates, incremental strategies such as merge, and when to run a full refresh."),
  R("Data contracts: the Open Data Contract Standard and the Data Contract CLI (datacontract.com)", "https://datacontract.com/", "spec", "intro", "Introduces the Open Data Contract Standard, a YAML format maintained by Bitol, a Linux Foundation project, for schema definitions and quality rules, and the Data Contract CLI for testing datasets against a contract."),
  R("Designing Data-Intensive Applications (Martin Kleppmann, O'Reilly)", "https://dataintensive.net/", "book", "advanced", "Its chapters on batch and stream processing explain why deterministic, idempotent processing makes failures and reprocessing safe, the theory behind the practices here.")],
 L("A bank transfer form with a unique reference number can be submitted twice without paying twice, because the bank sees the same reference and ignores the copy. Idempotent pipelines work the same way: every row has a key, every run has a fixed date, and running the job again changes nothing that was already right. A data contract is the checklist at the loading dock that refuses damaged deliveries.",
   ["Give every run a logical date and read only that partition.",
    "Write by upsert on a business key, or overwrite exactly that partition.",
    "Make incremental models look back a window and upsert to absorb late data.",
    "Check each batch against the contract in staging; quarantine failures with reasons.",
    "Test by running the same partition twice and comparing outputs."],
   "The code loads one day of orders and simulates a retry. Append-only loading doubles the day's total to 30.0; upserting by order id keeps 15.0. An incremental orders_dim ends with three rows after o3 is updated to 7.5. Two bad batches, one with a string amount and one with a renamed column, are quarantined with their violations and not published.",
   "d_pipeline.py",
   ["Using INSERT in tasks that may be retried.",
    "Reading the latest data or the current time inside a task.",
    "Publishing first and testing afterwards, so bad data reaches consumers.",
    "Changing a producer's schema without versioning the contract."],
   "Illustrative scenario: a team building fine-tuning datasets from support tickets reruns a week of extraction after a bug fix. Because each day's partition is upserted by ticket id, the re-run fixes the bad rows without duplicating the good ones, and a contract check stops a batch where the ticket text column was renamed.",
   ["Idempotent means a re-run gives the same result: upsert or overwrite a partition.",
    "Fix inputs by logical date, never 'latest'.",
    "Contracts stop bad batches before they are published."],
   """flowchart TD
  S["Scheduler run for logical date D"] --> R["Read partition D only"]
  R --> V{"Batch meets contract?"}
  V -- no --> Q["Quarantine with violations"]
  V -- yes --> U["Upsert by key into partition D"]
  U --> T["Tests on output table"]
  T --> P["Publish"]
  U -. "retry" .-> U""",
   "Flowchart: a scheduled run for logical date D reads only partition D, checks the batch against its contract and quarantines failures, otherwise upserts by key into partition D, tests the output and publishes; retries of the upsert are safe.")))
