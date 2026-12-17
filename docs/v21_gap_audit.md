# AI Learning Atlas — v21 gap audit

Checked: 16 Dec 2026 (America/Detroit). Scope: every role the Atlas covers, with agentic AI and data engineering at the centre. Each item is tagged **add**, **update**, **correct** or **gap**. Items built in v21 are marked **done (v21)**.

## Highest priority (built or next)

| Tag | Item | Role | Notes |
|---|---|---|---|
| **done (v21)** add | Tree of Thoughts and replanning | Agentic | Lesson `g-tot`; Game of 24 numbers from arXiv 2305.10601. |
| **done (v21)** add | Blackboard / orchestrator-worker multi-agent | Agentic | Lesson `g-blackboard`; Anthropic multi-agent research system case. |
| **done (v21)** add | Terminal agents, Claude Code hands-on | Agentic | Lesson `g-terminal`; permissions, hooks, CLAUDE.md, SWE-bench. |
| **done (v21)** add | Generative UI | Agentic | Lesson `g-genui`; AI SDK UI, closed component catalog. |
| **done (v21)** add | Pydantic AI hands-on | Agentic | Lesson `g-pydanticai`; TestModel, FunctionModel, offline tests. |
| **done (v21)** add | Microsoft Agent Framework hands-on | Agentic | Lesson `g-maf`; WorkflowBuilder, checkpoints, successor of SK + AutoGen. |
| **done (v21)** add | Function approximation, deadly triad, DQN | ML | Lesson `m-rlapprox`; Baird's counterexample exact; DQN/Double DQN study only. |
| **done (v21)** add | Multi-armed bandits and UCB | ML | Lesson `m-bandits`; 100-seed regret at two horizons. |
| **done (v21)** add | Generalized Advantage Estimation | Engineer | Lesson `e-gae`; bias–variance dial used by PPO. |
| **done (v21)** add | Process reward models | Engineer | Lesson `e-prm`; OpenAI Let's Verify case; PRM800K. |
| **done (v21)** add | Distillation and tree search | Engineer | Lesson `e-distill`; forward vs reverse KL, UCT, AlphaZero study only. |
| **done (v21)** add | Multi-tenant isolation | Sysdesign | Lesson `sd-tenancy`; silo/pool/bridge, RLS, noisy neighbour. |
| **done (v21)** add | MapReduce | Sysdesign / Data | Lesson `sd-mapreduce`; re-execution and combiners; MapReduce paper study only. |
| **done (v21)** add | TCP vs UDP and QUIC | Sysdesign | Lesson `sd-tcpudp`; framing, RFC 9293 / 768 / 9000. |
| **done (v21)** add | Lakehouse table formats | Data | Lesson `d-lakehouse`; Iceberg atomic swap, Delta Lake case. |
| **done (v21)** add | Idempotent pipelines and data contracts | Data | Lesson `d-pipeline`; Airflow UPSERT + partitions, dbt unique_key. |
| **done (v21)** update | Free courses from Facebook reel | Library | 12 courses added; dead blog tutorial, skool community and Google Drive folders excluded. |
| **done (v21)** correct | Quiz answers all in one position | All | 85 lessons rotated with the deterministic Q helper. |
| **done (v21)** correct | Orphan lessons with no related links | Architect, Engineer, Inference, Infra, Agentic | 19 orphans given same-level neighbour links. |
| **done (v21)** correct | IR-book unreachable | Sysdesign | DOI fallback attached; Stanford site not confirmed dead. |
| **done (v21)** correct | vLLM benchmarks URL moved | Infra | Replaced with current Benchmark CLI page. |
| **done (v21)** correct | m-transformer / third-party snippets | ML | Pip-install labels; torch snippets skipped as third-party, not failed. |
| **done (v21)** update | qa14 mobile jump_ok | QA | Poll up to 4s instead of fixed 900ms wait. |

## Remaining gaps, checked against the content

Each claim was checked with a keyword search over every lesson's teaching text (resources excluded) on 16 Dec 2026. "0 hits" means no lesson mentions the term; "partial" names the lessons that do.

### Agentic AI

| Rank | Tag | Item | Evidence |
|---|---|---|---|
| 1 | gap | Agent benchmark harnesses hands-on (AgentBench, BrowserGym, tau-bench) | AgentBench 0 hits, BrowserGym 0, tau-bench only in `t-traj`. |
| 2 | gap | Memory systems hands-on (Mem0, Letta / MemGPT, Zep patterns) | 0 hits for all three; concepts only in `g-mem`, `g-memgate`. |
| 3 | gap | Cost and latency budgets for multi-agent systems | Anthropic token multiples now in `g-blackboard`; no budgeting lesson. |
| 4 | update | LangGraph and OpenAI Agents SDK code lessons, side by side with `g-maf` and `g-pydanticai` | Named only in `g-frameworks`, `g-stop`, `t-agentops`, `t-durable`. |
| 5 | gap | Approval queues and human-in-the-loop UX beyond generative UI | Partial in `g-genui`, `g-maf`. |
| 6 | update | Agent identity and delegated OAuth for tools | OAuth in `b-auth`, `a-entint`, `f-aisec`, `g-mcp`, `d-connect`; no agent-identity lesson. |
| 7 | gap | Computer-use comparison (screenshot vs DOM agents, sandboxes) | `g-browser`, `g-cua` exist; no side-by-side. |

### Data engineering

| Rank | Tag | Item | Evidence |
|---|---|---|---|
| 1 | gap | Feature stores (training/serving consistency) | 0 hits. |
| 2 | gap | Streaming windows and joins (Flink / Spark Structured Streaming) | Flink only in `d-cdc`; windowed joins 0 hits. |
| 3 | gap | Columnar formats and predicate pushdown | Parquet in `d-found`, `d-unstruct`, `d-lakehouse`; pushdown 0 hits. |
| 4 | gap | Privacy transforms for training data (differential privacy, k-anonymity) | 0 hits for both. |
| 5 | update | Data mesh operating model | Only `d-products`. |
| 6 | update | Connect `e-synth` and `e-datafly` to `d-lakehouse` and `d-pipeline` | Cross-links only. |

### ML / RL

| Rank | Tag | Item | Evidence |
|---|---|---|---|
| 1 | gap | Offline RL and conservative Q-learning | 0 hits; important for logged agent data. |
| 2 | gap | Prioritized replay and distributional RL (follow-on to `m-rlapprox`) | 0 hits. |
| 3 | gap | Soft actor-critic / continuous control | 0 hits. |
| 4 | gap | Diffusion models as a teaching lesson | Only `e-genmedia`. |

### Engineer / post-training

| Rank | Tag | Item | Evidence |
|---|---|---|---|
| 1 | gap | Tool-use fine-tuning data (schemas, trajectories) | No dedicated lesson. |
| 2 | gap | On-policy distillation training loop at LM scale | Introduced as a toy in `e-distill`. |
| 3 | update | Cross-link engineer lessons to inference lessons on speculative decoding and batching | Already taught in `i-spec`, `i-batch`, `i-engines`; not a content gap. |

### System design, backend, architect, trust, inference, infra

| Rank | Tag | Item | Evidence |
|---|---|---|---|
| 1 | gap | Python structured concurrency (TaskGroup, cancellation) | 0 hits; `b-async` covers basics. |
| 2 | gap | Model supply chain (SLSA, signing) | SLSA 0 hits; signing only in `f-secinfra`. |
| 3 | gap | AI product requirements and eval-driven roadmaps (architect) | PRD 0 hits. |
| 4 | update | Multi-region active-active for AI APIs | Only `a-scale`. |
| 5 | update | KV-cache offloading | Only `i-gateway`; paged attention is well covered (6 lessons). |

Not gaps (checked and already covered): exactly-once delivery (6 lessons), backpressure (6), OpenTelemetry (5), feature flags (4), mixture of experts (7), LLM-judge position bias (`sc-eval`, `t-judge`), multi-agent debate (4), HNSW (5), speculative decoding (5), continuous batching (5).

## Corrections still open (not built)

| Tag | Item | Notes |
|---|---|---|
| correct | Path `aie-dhanush` repeats `m-transformer` and `m-ship` on purpose (different weeks of the source plan) | Validator warns; leave unless the owner wants a rename. |
| correct | Path `sysdesign-neo` mentions "3 weeks" only to call the source's timeline hype | Validator warns; leave. |
| correct | Meta Agents Rule of Two URL returns HTTP 400 to curl | Content loads via a second network; keep, treat 400 as bot/CDN quirk. |
| update | Redirected Anthropic, Claude and Pydantic doc hosts | New lessons use the current hosts; older lessons may still cite hosts that redirect (they resolve, so not broken). |
| update | Microsoft Agent Framework API surface is moving quickly | Pin noted (agent-framework-core 1.28.0); re-check before major version bumps. |

## Suggested order for v22

1. Agent benchmark harnesses and cost budgets for multi-agent systems.
2. Feature stores and streaming windows/joins.
3. Memory systems hands-on.
4. Offline RL as the follow-on to `m-rlapprox`.
5. LangGraph and OpenAI Agents SDK code lessons.
6. Privacy transforms for training data.
7. Tool-use fine-tuning data.

## Method

- Lesson bar enforced by `scripts/v21/chk21.py` and `scripts/build_v21.py`.
- Facts for new lessons taken from fetched primary sources under `/workspace/jobs/atlas-v21/src/` (arXiv abstracts, RFCs, Iceberg spec, Airflow and dbt docs, Anthropic research post, Claude Code docs, Pydantic AI and Microsoft Agent Framework docs). Google / DeepMind material labelled **(study only)**.
- Link policy: 403/429 = bot-blocked, unverified; 000 = box failure; 404 = dead only if a second network confirms.
