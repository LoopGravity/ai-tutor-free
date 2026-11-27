"""v19 extras: review of Ramakm/agentic-ai-from-scratch (user-sent link, 'Also this one is good'), verified 26 Nov 2026."""
from common19 import R, AAFS, AAFS_URL

SRC = ("User-sent link https://github.com/Ramakm/agentic-ai-from-scratch, reviewed 26 Nov 2026 (America/New_York) from a full-history clone "
       "(main bf2e389, 2026-11-26 14:38 America/New_York), GitHub repository metadata, the repository's own offline test suites run in a copy, every lesson main.py run offline, "
       "and an outbound link check of all Markdown files. Lesson sources fetched the same day: MCP specification (latest, revision 2026-07-28), Linux getrlimit(2), Python resource docs, "
       "OpenAI Agents SDK, Anthropic (sandboxing, memory tool, building effective agents, context engineering), Stripe idempotent requests, Temporal event history, Aider repomap, OWASP LLM01, Meta Rule of Two.")
CHECKED_ON = "2026-11-26"
LEVEL = ("g-l6", "L6 From-Scratch Agent Mechanics", ["g-stop", "g-calls", "g-wire", "g-guard", "g-memgate", "g-resume", "g-repomap"])
NEW_IDS = list(LEVEL[2])

RELATED = {
 "g-stop": ["g-harness", "g-harness-intro", "e-agents", "g-long", "t-runbook", "t-agentops", "g-mental"],
 "g-calls": ["e-tools", "g-tools", "i-struct", "g-harness", "t-agentattacks", "g-mcp"],
 "g-wire": ["g-mcp", "g-a2a", "g-secure", "g-tools", "g-eco", "g-frameworks"],
 "g-guard": ["g-secure", "t-threat", "f-linux", "g-browser", "g-redteam", "a-secarch", "g-long"],
 "g-memgate": ["g-mem", "d-memory", "t-agentattacks", "g-secure", "rf-emma", "t-threat"],
 "g-resume": ["t-durable", "b-resilience", "sd-txn", "g-long", "t-runbook", "b-async", "sd-ratelimit"],
 "g-repomap": ["g-harness", "g-long", "e-agents", "e-vector", "g-mem", "g-eval"],
}
REVERSE = {}
for new, olds in RELATED.items():
    for o in olds:
        if o not in RELATED: REVERSE.setdefault(o, []).append(new)
for a, b in (("g-stop", "g-calls"), ("g-calls", "g-wire"), ("g-wire", "g-guard"), ("g-guard", "g-memgate"), ("g-memgate", "g-resume"), ("g-resume", "g-repomap")):
    RELATED[a] = RELATED[a] + [b]; RELATED[b] = [a] + RELATED[b]

def _a(why): return R(AAFS["title"], AAFS_URL, "repo", "intro", why)
AAFS_ATTACH = {
 "g-harness": _a("Builds a ReAct loop in about 120 lines with a scripted model, then adds stop conditions, retries, interrupts and budgets; read it beside the Atlas harness lesson to see every part as plain Python."),
 "g-tools": _a("Phase 2 builds a tool dispatcher with schema validation, errors as observations, idempotency and approval gates from scratch; useful for seeing the whole path from model output to tool run."),
 "g-mcp": _a("Phase 7 builds an MCP server and client over stdio against the 2026-07-28 revision, with tests; it is a current companion to the handshake-era material in this lesson."),
 "g-secure": _a("Phase 12 covers threat models, injection, exfiltration paths, least privilege, container policy and audit logs with offline tests; Phase 10.03 adds a process-level guard whose limits are honestly stated."),
 "g-mem": _a("Phase 4 builds buffers, summarisation, embeddings, a vector store, episodic memory and memory write policy with poisoning tests, all in the standard library."),
 "g-eval": _a("Phase 11 builds golden sets, trajectory checks, tool-call accuracy, replay and an eval harness, plus the honest statement of why agent evals are hard."),
}
SRC_ATTACH = {
 "g-mcp": [R("MCP specification (2026-07-28): Key changes", "https://modelcontextprotocol.io/specification/latest/changelog", "spec", "intermediate", "The current revision removes the initialize handshake and sessions, adds server/discover and per-request _meta; read it after this lesson, which still describes the earlier handshake-based revisions.")],
 "g-secure": [R("Anthropic: Making Claude Code safer with sandboxing", "https://www.anthropic.com/engineering/claude-code-sandboxing", "article", "intermediate", "Explains why agents need both filesystem and network isolation and how OS primitives such as bubblewrap and seatbelt provide it; a concrete reference design.")],
 "t-durable": [R("Stripe API: Idempotent requests", "https://docs.stripe.com/api/idempotent_requests", "docs", "intro", "The reference description of idempotency keys: saved first response, key length, pruning and parameter comparison; the target-side half of safe retries in durable agent workflows.")],
}
LIB = dict(group="Repos", title="Ramakm/agentic-ai-from-scratch", by="Ramakrushna Mohapatra", url=AAFS_URL, kind="repo", cost="Free",
 note=("Free MIT-licensed course that builds agents from a raw loop: 137 of 163 planned lessons are live (phases 00 to 12), each with docs, runnable offline code against a scripted model, tests, a six-question quiz and a skill artifact; phases 13 to 15 (production, UX, capstone) are still planned. "
       "Atlas v19 review (26 Nov 2026): repository created 22 Nov 2026 with 24 stars and 7 forks, so it is young; 136 of 137 offline lesson test suites pass on a Linux box (one CPU-limit test is environment-dependent, cause found); "
       "the MCP phase matches the current 2026-07-28 specification; 6 distinct outbound pages are confirmed 404 on two networks; the live-model mode defaults to a local model server, so Atlas exercises use the scripted model instead. "
       "Excellent for from-scratch mechanics; treat its small live-model measurements as illustrations, not benchmarks."),
 lessons=["g-stop", "g-calls", "g-wire", "g-guard", "g-memgate", "g-resume", "g-repomap"], postLabel="Agentic AI from Scratch (link sent by the user)",
 labelNote="Review result: sound, well-tested teaching code; young repository; some claims uncited; see docs/aafs_verification.json.", badge="")

GLOSSARY = [
 ("Stop reason", "A named, testable cause for ending an agent run, such as final_answer, max_steps, repeated_call, error_streak, oscillation or cost_budget, stored with the trace."),
 ("Wrap-up call", "One last model call, with no tools offered, asked to give the best answer from the observations gathered; used when a safety net stops a run, and marked partial."),
 ("Lossless repair", "Fixing a malformed tool call only where two readers would agree on the meaning, such as stripping a code fence or a trailing comma; anything else is rejected."),
 ("server/discover", "MCP method, required of servers in the 2026-07-28 revision, that returns supported protocol versions, capabilities and identity; also the stdio probe that tells modern servers from older ones."),
 ("Per-request metadata (MCP _meta)", "Protocol version and client capabilities carried in _meta on every MCP request in the 2026-07-28 revision, replacing the initialize handshake and sessions."),
 ("Process group", "The set of processes started from one session, which can be signalled together with killpg so a timeout kills a child and everything it spawned."),
 ("RLIMIT_CPU", "A kernel limit on CPU seconds; on Linux the process gets SIGXCPU at the soft limit and SIGKILL at the hard limit, so equal values mean the kill signal arrives first."),
 ("Write gate", "One ordered check a candidate memory must pass before it is stored, such as grounded, not a secret, consented, durable, specific or not a duplicate."),
 ("Memory quarantine", "Holding instruction-like text from tools or web pages for out-of-band approval instead of storing it, to stop memory poisoning."),
 ("Journal (durable execution)", "An append-only record of completed agent steps and results, replayed on restart so finished steps are not run again; does not by itself make side effects exactly-once."),
 ("Repository map", "A ranked, token-budgeted listing of signatures from the files most relevant to a coding task, built by parsing code, linking uses to definitions and ranking the graph."),
 ("Agents Rule of Two", "Meta's design rule that one agent session should have no more than two of: untrusted input, access to sensitive data, and the ability to change state or communicate externally."),
]
PATH = dict(id="agent-mechanics", title="Agent mechanics from scratch", untimed=True, emoji="\u2699",
 who=("Untimed path for engineers who want to understand every part of an agent harness by building it in plain Python: mental model, tools, loop and stop reasons, tool-call hygiene, protocols, sandboxing, memory, durability and context for coding agents. "
      "It uses the Atlas lessons together with the v19 lessons drawn from the Agentic AI from Scratch review. Move on when you can write the part yourself and name how it fails."),
 steps=[("g-mental", "Start: the agent mental model"), ("g-tools", "Tools as the API surface"), ("g-harness-intro", "Harness versus model"), ("g-harness", "The harness in depth"),
        ("g-stop", "Stop reasons, budgets and stuck loops"), ("g-calls", "Tool-call repair and validation"), ("g-mcp", "MCP concepts (earlier revisions)"), ("g-wire", "MCP on the wire, 2026-07-28"),
        ("g-secure", "Agent security and sandboxing"), ("g-guard", "Process guards and where they stop"), ("g-mem", "Memory systems"), ("g-memgate", "Memory write gates and poisoning"),
        ("g-long", "Long-horizon agents"), ("g-resume", "Journals and idempotency keys"), ("t-durable", "Queues and durable execution in production"), ("g-repomap", "Repository maps for coding agents"),
        ("g-eval", "Evaluating agents"), ("t-traj", "Trajectory evals"), ("g-redteam", "Red-teaming agents"), ("t-agentattacks", "Attacks on agents in depth")])

MAP = [  # (AAFS topic, atlas before v19, status, atlas lessons, v19 action). Keyword counts are mentions across a lesson's JSON, not proof of teaching depth.
 ("Phase 00 Setup and tooling: dev environment, keys, raw HTTP, SSE streaming, tracing", "Covered by LLM application fundamentals, production hardening, real-time connections and agent ops", "covered", "e-api, e-prod, sd-realtime, t-agentops", "none"),
 ("Phase 01 LLM foundations: tokens, sampling, chat templates, structured output, cost math", "Covered by application fundamentals, tokenizers, prompting and structured decoding", "covered", "e-api, e-tok, e-prompt, i-struct, a-llm-arch", "none"),
 ("Phase 02 Tool use: schemas, dispatcher, errors as observations, idempotency, approval gates", "Schemas and approvals covered; repair, validation and mis-formed-call rejection only touched (JSON Schema validation named in 4 lessons)", "closed", "e-tools, g-tools, b-resilience", "New lesson g-calls"),
 ("Phase 03 Agent loop: stop conditions, step and cost budgets, stuck loops, interrupts and resumption", "Loop covered; named stop reasons and stuck-loop detectors absent (step budget named in 3 lessons)", "closed", "g-harness, e-agents, g-mental, t-durable", "New lessons g-stop and g-resume"),
 ("Phase 04 Memory: buffers, vectors, episodic, write policy, poisoning and hygiene", "Memory systems covered; write gates and poisoning only touched (memory poisoning named in 2 lessons, memory write policy in 3)", "closed", "g-mem, d-memory, t-agentattacks", "New lesson g-memgate"),
 ("Phase 05 Agentic RAG: chunking, hybrid search, reranking, rewriting, corrective loops, graph retrieval", "Covered in depth", "covered", "e-rag, e-vector, sd-ai-rag, d-unstruct", "none"),
 ("Phase 06 Planning and reasoning: decomposition, tree of thoughts, reflection, verifiers, replanning", "Reflection, planning patterns and reasoning models covered; tree-of-thoughts search and replanning on surprise had 0 mentions", "open", "g-patterns, g-reflect, e-reasoning", "Open gap, queued for the next batch"),
 ("Phase 07 Model Context Protocol: JSON-RPC over stdio, tools, resources, HTTP, auth, composing servers", "MCP lesson teaches the initialize handshake and revisions 2025-06-18 and 2025-11-25; the current revision 2026-07-28 is stateless", "closed", "g-mcp, g-a2a, g-eco", "New lesson g-wire; current spec attached to g-mcp; g-mcp body not rewritten, flagged"),
 ("Phase 08 Multi-agent: orchestrator-worker, handoffs, A2A, blackboards, mailboxes, swarm failure modes", "Patterns, A2A and consensus covered; shared blackboards and mailboxes had 0 mentions", "partial", "g-multi, g-a2a, g-consensus", "Blackboards and mailboxes remain open"),
 ("Phase 09 Frameworks: same loop in ten frameworks, LangGraph, SDKs, CrewAI, AutoGen, LlamaIndex, Pydantic AI", "Frameworks and managed platforms covered; Pydantic AI had 0 mentions", "partial", "g-frameworks, g-multi", "Minor gap, not built"),
 ("Phase 10 Coding and computer use: file tools, sandbox, test-driven loops, repository maps, browser, computer use, terminals", "Browser and computer use covered; process-level sandbox, repository maps and terminal agents had 0 mentions", "closed", "g-browser, g-cua, g-long", "New lessons g-guard and g-repomap; terminal agents remain open"),
 ("Phase 11 Evaluation and observability: golden sets, trajectories, judges, tracing, replay, benchmarks, harness", "Covered in depth", "covered", "g-eval, t-traj, t-judge, t-evalfound, t-agentops", "none"),
 ("Phase 12 Safety and security: threat model, injection, exfiltration, least privilege, containers, permissions, audit logs", "Covered in depth; process-level guard and its limits absent", "covered", "g-secure, g-redteam, t-threat, t-agentattacks, t-policy, t-audit", "g-guard adds the cheap layer and its limits"),
 ("Phase 13 Production agents (planned upstream): durable execution, queues, caching, routing, cost, versioning, Docker, rate limits, incidents", "Covered by existing lessons while the upstream phase is unwritten", "covered", "t-durable, b-resilience, sd-ratelimit, a-gateway, e-prod, t-runbook, a-cost", "g-resume adds a from-scratch durable-step lesson"),
 ("Phase 14 Agent UX (planned upstream): streaming UIs, approvals, background agents, generative UI, voice", "Voice and real-time covered; generative UI had 0 mentions; neither project has the rest", "open", "e-voice, sd-realtime", "Open on both sides"),
 ("Phase 15 Capstone harness (planned upstream)", "Atlas has its own capstones", "covered", "capstones", "none"),
 ("Interview questions (8 cards, 50 questions)", "Atlas has interview-prep paths; not compared question by question", "not compared", "sysdesign-neo, interview-diva paths", "Not reviewed in depth"),
 ("Tutor skills installed with npx skills add (5 skills)", "Atlas has no tutor skills", "not adopted", "none", "Out of scope; the skills are Markdown only"),
]
EXTRAP = [  # (topic, status, lessons, note): first-principles extensions beyond the repository
 ("Durable execution from first principles (upstream lesson 13.02 is only planned)", "built", "g-resume", "Three runnable variants measure the crash window between effect and record; idempotency key at the target closes it"),
 ("Era detection for MCP servers behind a gateway", "built", "g-wire", "The discover-first probe is turned into a gateway start-up check in the enterprise scenario"),
 ("Measured behaviour of RLIMIT_CPU on Linux (soft equals hard sends SIGKILL, soft below hard sends SIGXCPU)", "built", "g-guard", "Reproduced twice on the build box and matched to the getrlimit(2) manual page; explains the one failing upstream test"),
 ("Stop-reason telemetry as an operational signal", "partial", "g-stop", "Stated as a practice with a scenario; no dashboard built"),
 ("Memory policy miss-rate against labelled samples", "partial", "g-memgate", "The known miss is shown; no labelled benchmark was built"),
 ("Rate limits and backpressure for agent calls (upstream 13.09 planned)", "covered elsewhere", "sd-ratelimit", "Already taught by the v18 lesson; cross-linked from g-resume"),
 ("Terminal agents and long-lived shell sessions", "open", "", "Not built"),
 ("Tree-of-thoughts search and replanning on surprise", "open", "", "Not built; candidates for the next batch"),
]
DATED_SOUND = [  # (verdict, item, evidence)
 ("sound", "MCP phase tracks the current specification", "Code constants PROTOCOL_VERSION are 2026-07-28 in the phase-7 code and the lessons use per-request _meta and server/discover, matching modelcontextprotocol.io/specification/latest fetched 26 Nov 2026"),
 ("sound", "Offline-by-default teaching code with tests", "136 of 137 lesson test suites pass in a copy with no network and no keys (1,158 tests); 135 of 137 main.py scripts exit 0, the two others are by design (no model available, usage without arguments)"),
 ("sound", "Failure-first teaching with disclosed small samples", "Lessons 03.05 and 03.12 report live runs of a small local model (20 runs and 9 runs) and say what they do and do not show"),
 ("needs fix", "Upstream test 10.03 test_cpu_limit_kills_busy_code fails on this box", "Expected SIGXCPU, got SIGKILL; setrlimit(RLIMIT_CPU, (1, 1)) sets soft equal to hard, and getrlimit(2) says SIGKILL arrives at the hard limit; (1, 3) gives SIGXCPU in a standalone repro; the lesson text says it was run on macOS"),
 ("stale", "README says most lessons still need writing", "The README Contributing paragraph says 'most lessons still need writing' while ROADMAP.md says 137 of 163 are live"),
 ("caution", "Headline lesson count includes planned lessons", "Badge and AGENTS.md say 163 lessons; 137 have docs, code, tests and quiz; phases 13, 14 and 15 (26 lessons) are planned only"),
 ("caution", "Young project", "Created 22 Nov 2026, 24 stars and 7 forks on 26 Nov 2026, 32 commits by one maintainer under two display names, two merged pull requests, no open issues"),
 ("caution", "Dead outbound links", "Eight URLs return 404 from the review box; six distinct pages (the agent-framework repository, three Ollama docs paths, an OWASP attack page and a NeurIPS 2014 abstract) are confirmed 404 on a second network, and the other two are anchor variants of a confirmed page"),
 ("caution", "Two uncited claims", "Lesson 04.11 says OpenAI closed an exfiltration route after a 2024 disclosure, and 03.05 says strong hosted models usually fix a call on the next turn; neither carries a citation or a measurement"),
 ("caution", "Unsandboxed demo code", "09.04 gives a scripted Bash tool shell=True with no sandbox and 07.11 uses shell=True to demonstrate an injection; both are teaching code on scripted models and should not be copied into production"),
 ("caution", "Default provider choice", "Live mode defaults to a local model server and a small model; the code also contains adapters for several providers, including Gemini; Atlas exercises use the scripted model and mark Gemini material study only"),
]
BEST5 = [
 ("03.03 Stop conditions and 03.12 Debugging a stuck loop", "Named stop reasons, wrap-up call and detectors, with a candid look at what a small model actually did"),
 ("03.05 Handling malformed actions", "A catalogue of malformed calls, the repair-versus-reject rule and a live-model survey"),
 ("07.02 to 07.05 MCP from scratch", "Server and client over stdio against the current revision, with tests"),
 ("10.03 Running code in a sandbox", "A guard with honest limits and a table of what actually isolates each threat; note the CPU-limit test caveat"),
 ("04.08 and 04.11 Memory writes and poisoning", "Propose-then-decide write gates, quarantine and an attack test that must stay green"),
]
AUDIT = [
 ("AAFS: named stop reasons", r"stop reason"), ("AAFS: no-tools wrap-up call", r"wrap-up call"), ("AAFS: repeated call and oscillation", r"oscillation"), ("AAFS: cost and step budgets", r"cost budget|step budget"),
 ("AAFS: lossless tool-call repair", r"lossless"), ("AAFS: literal_eval instead of eval", r"literal_eval"), ("AAFS: rejections as instructions", r"rejection"),
 ("MCP 2026-07-28: stateless revision", r"2026-07-28"), ("MCP: server/discover", r"server/discover"), ("MCP: per-request _meta", r"_meta"), ("MCP: stdio framing", r"newline|stdout"),
 ("AAFS: process guard", r"process guard"), ("AAFS: RLIMIT_CPU soft and hard", r"SIGXCPU"), ("AAFS: process group kill", r"killpg|process group"), ("AAFS: Rule of Two", r"Rule of Two"),
 ("AAFS: allow-listed environment", r"allow-list"), ("AAFS: memory write gates", r"write gate|ordered gates"), ("AAFS: memory quarantine", r"quarantine"), ("AAFS: grounding checks the quote", r"grounded|grounding"),
 ("AAFS: journal and replay", r"journal"), ("AAFS: idempotency key at the target", r"idempotency key"), ("AAFS: crash window between effect and record", r"crash"),
 ("AAFS: repository map", r"repository map"), ("AAFS: personalised PageRank", r"PageRank"), ("AAFS review: young repository", r"created 22 Nov 2026|young (repository|project)|24 stars"),
 ("AAFS review: failing CPU-limit test", r"test_cpu_limit|SIGKILL"), ("AAFS review: dead links confirmed", r"404"), ("AAFS review: planned phases 13 to 15", r"phases 13|planned upstream|26 planned|13 to 15"),
]
SPOT_CHECKS = [  # second-network checks (WebFetch tool, different egress than the review box), 26 Nov 2026
 dict(url="https://github.com/microsoft/agent-framework", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://github.com/ollama/ollama/blob/main/docs/modelfile.md", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://github.com/ollama/ollama/blob/main/docs/openai.md", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://github.com/ollama/ollama/blob/main/docs/faq.md", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://owasp.org/www-community/attacks/HTTP_Request_Smuggling", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://papers.nips.cc/paper/2014/hash/feab05aa91085b7a8012516bc3533958-Abstract.html", box="404", second_network="404", verdict="dead (confirmed on two networks)"),
 dict(url="https://ai.meta.com/blog/practical-ai-agent-security/", box="400", second_network="loaded (Agents Rule of Two, 31 Oct 2025)", verdict="alive; 400 was a bot wall"),
 dict(url="https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf", box="500", second_network="loaded (RRF paper, k = 60)", verdict="alive; 500 was transient"),
 dict(url="http://ilpubs.stanford.edu:8090/422/", box="000 (non-standard port)", second_network="not fetchable: the fetch tool rejects the URL", verdict="unverified"),
 dict(url="https://genai.owasp.org/llmrisk/llm01-prompt-injection/", box="403", second_network="loaded (LLM01:2025)", verdict="alive; 403 was bot blocking"),
]
