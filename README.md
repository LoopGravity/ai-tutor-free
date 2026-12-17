# Sapient Edge — AI Learning Atlas (v21)

**A free, offline "Khan Academy for AI engineering", centered on agentic AI.** 200 full lessons, each with an intuition, a step-by-step walkthrough, a diagram, a worked example, runnable code (or a note that it is conceptual), common mistakes, a real sourced case study where one exists (otherwise a labelled illustrative scenario), key takeaways, a quiz with explanations, and annotated resources. There are 11 interactive explainers. Mastery levels go Familiar → Proficient → Mastered.

**0→100 expert learning paths for 13 enterprise agentic-AI roles**, organized as 11 tracks plus a Shared Core.

**Roles (new in v4).** The 8 core roles are AI Engineer · Forward Deployed Engineer · Agent Ops Engineer · AI Security Engineer · AI Infrastructure Engineer · Cloud Security Engineer (AI) · AI Governance Engineer · AI Evals Engineer. The other 5 are roles most lists miss: **AI-Ready Data Engineer** · ML / Post-training Engineer · AI Platform / LLMOps Engineer · AI Solutions Architect · AI Product Engineer / Manager.

**Tracks:** AI Architect · AI Engineer · AI Inference Engineer · AI Infrastructure · Agentic AI · **AI-Ready Data Engineering** (new) · **AgentOps, Evals, Security & Governance** · **Backend & Software Foundations** (v10) · **ML & Deep Learning Foundations** (v12) · **System Design & Distributed Systems** (v13) · **Research Frontier** (v16: ten recent arXiv papers, labelled active research and verified against the papers).

Everything is centered on agentic AI and on the data engineering agents depend on. It's an atlas, not a link dump. Every subject and every topic has an original explainer. There are 65 concept cards with diagrams and worked examples (the math is checked), plus quizzes, hands-on labs, capstones, learning paths (including a **Universal Agentic Path** that covers all 13 roles in order) a glossary and a catalogue of 39 verified free courses and a Library of 44 practitioner items. Current as of November 2026.

![Home course map](docs/screenshots/16-desktop-home.png)

![A lesson](docs/screenshots/17-desktop-lesson.png)

## At a glance

| | v3 | v7 | v8 | v9 | v10 | v12 | v13 | v14 | v15 | v16 | v17 | v18 | v19 | v20 | v21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full lessons (intuition, how, diagram, example, mistakes, enterprise, takeaways, quiz, annotated resources) | – | – | **129** | 129 | **146** | **156** | **184** | 184 | 184 | **194** | 194 | **200** | **207** | **215** | **231** |
| Per-lesson diagrams (with alt text) | – | 0 | **129** | 129 | **146** | **156** | **184** | 184 | 184 | **194** | 194 | **200** | **207** | **215** | **231** |
| Interactive explainers (dependency-free JS/SVG) | – | – | **11** | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 |
| Subtopic explanations | – | 0 | **782** | 782 | **918** | **1,054** | **1,306** | 1,306 | **1,308** | **1,368** | **1,370** | **1,424** | **1,487** | **1,562** | **1,663** |
| Annotated resources (why + level) | – | 0 | **275** | 275 (page-specific) | **349** unique (602 entries) | **426** unique (685 entries) | **510** unique (801 entries) | **527** unique (819 entries) | 527 unique (819 entries) | **559** unique (859 entries) | **574** unique (877 entries) | **589** unique (916 entries) | **605** unique (956 entries) | **620** unique (1,005 entries) | **667** unique (1,063 entries) |
| Words of teaching content (curriculum JSON) | – | 82,537 | **151,084** | **166,637** | **192,676** | **217,073** | **269,189** | **272,138** | **281,004** | **311,222** | **316,978** | **332,908** | **351,400** | **374,318** | **404,672** |
| Real case studies with verified source URL | – | – | – | **44** (31 sources) | **56** (41 sources) | **62** (47 sources) | **86** (70 sources) | 86 (70 sources) | 86 (70 sources) | 86 (70 sources) | 86 (70 sources) | **89** (73 sources) | 89 (73 sources) | 89 (73 sources) | **93** (77 sources) |
| Lessons with code (v13: Python 146, YAML 13, bash 6, SQL 2, Rego 1; v12: Python 119, YAML 13, bash 6, SQL 2, Rego 1; v10: Python 109, YAML 13, bash 6, SQL 2, Rego 1) | – | – | 2 | **117** | **131** | **141** | **168** | 168 | 168 | **178** | 178 | **184** | **191** | **199** | **215** |
| Lessons marked conceptual (no code by design) | – | – | – | **12** | **15** | 15 | **16** | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Role cards (mission, day-to-day, skills, tools, interview signals, capstone, mapped curriculum) | – | **13** | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 | 13 |
| Tracks (+ Shared Core) | 5 | **7** | 7 | 7 | **8** | **9** | **10** | 10 | 10 | **11** | 11 | 11 | 11 | 11 | 11 |
| Subjects | 91 | **129** | 129 | 129 | **146** | **156** | **184** | 184 | 184 | **194** | 194 | **200** | **207** | **215** | **231** |
| Topics (each with its own explainer) | 198 | **328** | 328 | 328 | **362** | **396** | **480** | 480 | 480 | **500** | 500 | **518** | **539** | **563** | **611** |
| Subtopics | 990 | **1,644** | 1,644 | 1,644 | **1,780** | **1,916** | **2,168** | 2,168 | **2,170** | **2,230** | **2,231** | **2,285** | **2,348** | **2,420** | **2,521** |
| Quiz questions (≥3 per subject, with explanations) | 283 | **412** | 412 | 412 | **463** | **503** | **615** | 615 | 615 | **655** | 655 | **679** | **707** | **740** | **804** |
| Unique resource URLs (link-checked) | 130 | **275** | 275 | 275 | **349** | **426** (430 incl. free courses) | **510** (514 incl. free courses) | **527** (541 incl. free courses and Library) | 527 (541 incl. free courses and Library) | **559** (593 incl. free courses, Library and paper links) | **574** (610 incl. free courses, Library and paper links) | **589** (625 incl. free courses, Library and paper links) | **605** (641 incl. free courses, Library and paper links) | **656** link-checked (652 returned 2xx) | 715 link-checked (711 returned 2xx) |
| Concept cards (diagram + worked example) | 41 | **57** | 57 | 57 | **59** | **62** | **64** | 64 | 64 | **65** | 65 | 65 | 65 | 65 | 65 |
| Capstone projects | 6 | **8** | 8 | 8 | **9** | **10** | **11** | 11 | 11 | 11 | 11 | 11 | 11 | 11 | 11 |
| Project ladder builds (4 tiers) | – | **28** | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 | 28 |
| Learning paths | 5 | **7** | 7 | 7 | **8** | **9** | **10** | 10 | **11** | **12** | 12 | **13** | **14** | **15** | **16** |
| Glossary terms | 104 | **143** | 143 | 143 | **159** | **199** | **232** | 232 | 232 | 232 | 232 | **240** | **252** | **267** | **291** |
| Library items (Videos / Repos / Guides / Books, free or paid tag) | – | – | – | – | – | – | – | **28** | 28 | 28 | **44** | **45** | **46** | **47** | 47 |
| Interview-prep modules / practice questions | – | – | – | – | – | – | – | – | **17 / 103** | 17 / 103 | 17 / 103 | 17 / 103 | 17 / 103 | 17 / 103 | 17 / 103 |
| Research Frontier lessons (papers verified against arXiv; numbers cross-checked) | – | – | – | – | – | – | – | – | – | **10** (90 checked results) | 10 (90 checked results) | 10 (90 checked results) | 10 (90 checked results) | 10 (90 checked results) | 10 (90 checked results) |

## What's new in v21: final QA, gap audit and 16 new lessons

Request: "finalise this AI tutor content, and show me the final version (final for up to now) and see what else can you add, update, correct, gaps" (plus the later request to put the full project in a GitHub repo). Checked 16 Dec 2026 (America/Detroit). Gap audit, ranked, with every role covered and agentic AI and data engineering at the centre: `docs/v21_gap_audit.md`.

- **Five new levels, 16 lessons.** Every lesson has on-page teaching, a Mermaid diagram with alt text, a worked example, runnable code, a quiz with explanations, annotated resources and a drill.
  - Agentic L8 "Planning, Coordination and Agent Frameworks, Hands-On": `g-tot` (Tree-of-Thoughts search and replanning), `g-blackboard` (blackboards, mailboxes, orchestrator-worker; case: Anthropic's multi-agent research system), `g-terminal` (Claude Code hands-on: permission rules, PreToolUse hooks, CLAUDE.md, SWE-bench), `g-genui` (generative UI), `g-pydanticai` (Pydantic AI: typed outputs, TestModel and FunctionModel), `g-maf` (Microsoft Agent Framework: graph workflows and checkpoints).
  - ML L6 "RL Beyond Tables": `m-rlapprox` (function approximation, Baird's counterexample, the deadly triad, DQN and Double DQN; DeepMind papers labelled study only), `m-bandits` (greedy, epsilon-greedy, UCB1, 100 seeds at two horizons).
  - Engineer L7 "Advantages, Process Rewards, Distillation and Search": `e-gae`, `e-prm` (case: OpenAI "Let's Verify Step by Step"), `e-distill` (forward vs reverse KL, temperature, UCT tree search).
  - System Design L7 "Foundations Revisited": `sd-tenancy` (silo, pool, bridge, row-level security, noisy neighbours), `sd-mapreduce` (case: Google MapReduce, study only), `sd-tcpudp` (TCP framing, UDP datagrams, QUIC).
  - Data L6 "Reliable Tables and Pipelines": `d-lakehouse` (snapshots, atomic commits, time travel; case: Delta Lake), `d-pipeline` (idempotent tasks, incremental models, data contracts).
- **Corrections.**
  - Quiz answers all sat in one position in 85 lessons; they were rotated with the same deterministic helper used since v20.
  - 19 orphan lessons had no related links; each got same-level neighbour links.
  - `g-browser` code used `page.accessibility.snapshot()`, which current Playwright removed, and a link label that example.com no longer shows. It now uses `page.locator("body").aria_snapshot()` and "Learn more"; it runs with Playwright 1.66.0.
  - The vLLM benchmarks URL (`contributing/benchmarks.html`) now serves the general contributing page; `f-econ` links the current Benchmark CLI page.
  - `nlp.stanford.edu/IR-book/` is unreachable from both networks but not confirmed dead; the Cambridge DOI for the same book was added as a fallback on `sd-searchidx` and `sd-websearch`.
  - One quiz question duplicated between `sd-realtime` and `sd-chat` was reworded.
  - 12 lessons whose code imports third-party packages now start with a `# Requires pip install ...` comment (m-transformer: verified with CPU torch 2.14.1).
- **QA fixes.** qa14 mobile `jump_ok` now polls up to 4 s instead of a fixed 900 ms wait. `scripts/v9/test_snippets.py` now reads every imported module name, so the torch snippets are skipped as third-party instead of failing. New: `scripts/qa/validate_content.py` (whole-site integrity: ids, titles, quiz, orphans, paths, glossary) and `scripts/qa/run_thirdparty.py` (runs the Pydantic AI, Agent Framework, torch and PyTorch snippets in their own venvs; `docs/thirdparty_snippets.json`).
- **Free courses.** 12 courses from the Facebook reel the owner sent (AT-5) were added to the free-course catalogue; left out were the unavailable "Blog Platform" video, the paid skool community and the Google Drive and Docs files. The DeepLearning.AI LLMOps course is labelled study only because it is built on Google Cloud.
- **Also added.** 24 glossary terms and an untimed path, "Agents on solid data: planning, frameworks, tenancy and pipelines" (11 steps).

Build: `python3 scripts/build_v21.py`, which applies on top of the committed v20 data and is idempotent (two builds from the v20 baseline give identical files). QA: `scripts/qa/qa21.py --shots` (screenshots 60 to 66). Details of QA results are in `docs/qa21_report.json` and `docs/content_validation.json`.

## What's new in v20: RL Book review (`dipeshgautam2012/rl-book-project`) and the MCP lesson fix

Source: the repository link sent on 26 Nov 2026 ("After that Also this one"), reviewed the same day from a full clone (last commit `4aacd98`, pushed 6 Nov 2026), GitHub metadata, every Python listing run or syntax-checked offline, numerical checks of the book's algorithms against reference implementations, claims checked against fetched primary sources (DeepSeekMath, InstructGPT, DPO, the Nature DeepSeek-R1 paper, Dr. GRPO, TRL docs, Gao et al.), and an outbound link check. Full record: `docs/rlbook_verification.json` (also `docs/rlbook_repo_meta.json`, `docs/rlbook_facts.json`, `docs/rlbook_check_*.json`, per-link results in `docs/rlbook_linkcheck.csv`).

- **Verdict.** A young (created 5 Nov 2026), single-author, derivations-first RL textbook: 15 chapters, 8 appendices, 29 Python listings, 228 stars, 59 forks, 31 commits. Strong derivations, a clean RLHF/KL derivation, a value-iteration listing that matches a reference to about 3e-12, and gridworld and CartPole exercises that reproduce. It also has measured bugs and no LICENSE file (the README says CC BY 4.0, and the README and Zenodo record disclose that generative AI helped with prose and layout).
- **Bugs measured.** First-visit Monte Carlo keeps the last visit in four listings (reproduced: 1.0 instead of 10.0; open issue #2 confirms it). Policy evaluation with an in-place sweep did not converge in 3 of 20 random MDPs with self-loops. The GRPO listing's KL term has zero expected gradient and does not constrain the policy. Two files are syntax errors, six fragment files fail standalone, and the Markdown has 22 dropped citations (the PDF renders them).
- **Not a bug, noted.** The book's PPO is a clipped-ratio loop with an RLOO advantage and no value network. Chapter 12's R1 pipeline follows the Nature description except that the paper's second RL stage targets helpfulness and harmlessness with a reward model. There is no DPO, GAE or bandit material.
- **Gap map** (20 rows, `docs/rlbook_verification.json`): closed by v20: MDP and Bellman, Monte Carlo, SARSA and Q-learning, policy gradient and actor-critic, RLHF/PPO/RLOO/GRPO, DPO, reward hacking, environment design, evaluation; partial: TD(lambda), rejection sampling and distillation, the exercise chapters; open: function approximation and the deadly triad, DQN, Robbins-Monro, bandits and exploration, process rewards, GAE, on-policy distillation and tree search, and whether RL beats the base model.
- **Three new levels with eight lessons.** ML L5 "RL Foundations" (`m-rlmdp`, `m-rltd`, `m-rlpg`), Engineer L6 "RL for Language Models" (`e-rlhf`, `e-grpo`), Agentic L7 "RL for Agents" (`g-rlenv`, `g-rlhack`, `g-rleval`). Each has a diagram, runnable stdlib code with asserts, a quiz and verified sources. 18 glossary terms, 32 quiz questions, the repository on matching lessons, the Library (Repos) entry with the review note, and an untimed path.
- **The owed `g-mcp` fix.** The old lesson taught the `initialize` handshake. It now teaches the 2026-07-28 revision, consistent with `g-wire`: stateless requests, per-request `_meta`, `server/discover`, `resultType`, the error codes, and a labelled note that earlier revisions began with `initialize`. Checked three ways: a build-time scan (`scripts/v20/mcpfix20.py`, which flagged the old text and passes the new), a DOM check in `qa20.py`, and screenshots 56 and 59.
- **Link check.** 30 unique links (11 from the repository's files, which cites papers by reference so its outbound set is small, and 19 cited by the v20 lessons; `scripts/v20/rlbook_links.py`): 28 returned 2xx, 2 are dead (old repository and Pages addresses inside the book's build script and notes, 404 and confirmed on a second network). Plain `http://` links were checked through their `https://` upgrade. Atlas-wide: 652 of 656 resource URLs returned 2xx on 26 Nov 2026; the four exceptions are Meta's Rule of Two blog (400 to curl, known since v19), `nlp.stanford.edu/IR-book/` (curl timeout), and 403 bot blocks on the Alignment Forum home page and ISO 42001. None is a v20 URL; all 31 resource URLs on the nine touched lessons returned 2xx.
- **Limits.** The audit matches topics by keyword, which shows where a topic is named, not how well it is taught. Not verified: the Nature volume and page numbers, the PPO paper (its fetch returned an empty page, so none is cited), the Zenodo licence, and the Sutton and Barto book beyond a draft table of contents.

Build: `python3 scripts/build_v20.py` (applies on top of the committed v19 data and is idempotent; two runs give identical files). Facts: `python3 scripts/v20/verify_rlbook.py`. QA: `scripts/qa/qa20.py` (desktop and mobile, Playwright venv) takes screenshots 53 to 59; qa9 `--full`, qa13, qa16, qa17, qa18 and qa19 pass, qa14 passes except the pre-existing mobile `jump_ok` false. Audit: 31 new rows (495 rows, all covered). Snippets: 177 Python snippets, 169 execute, 168 pass (the one failure, `m-transformer`, needs PyTorch and predates v20).

![Markov decision process lesson](docs/screenshots/53-desktop-m-rlmdp.png)
![GRPO diagram](docs/screenshots/54-desktop-e-grpo.png)
![Agent environment code](docs/screenshots/55-desktop-g-rlenv.png)
![Rewritten MCP lesson](docs/screenshots/56-desktop-g-mcp.png)
![RL book in the Library](docs/screenshots/57-desktop-library-rlbook.png)
![L6 on mobile](docs/screenshots/58-mobile-engineer-l6.png)
![MCP diagram on mobile](docs/screenshots/59-mobile-g-mcp-diagram.png)

## What's new in v19: Agentic AI from Scratch review (`Ramakm/agentic-ai-from-scratch`)

Source: the repository link sent on 26 Nov 2026 ("Also this one is good"), reviewed the same day from a full-history clone (main `bf2e389`, pushed 26 Nov 2026 14:38 America/New_York), GitHub metadata, the repository's own test suites run offline in a copy, every lesson `main.py` run offline, and an outbound link check of all its Markdown files. Full record: `docs/aafs_verification.json` (also `docs/aafs_repo_meta.json`, `docs/aafs_facts.json`, per-link results in `docs/aafs_linkcheck.csv`).

- **Verdict.** Sound, well-tested from-scratch teaching code: 137 of the advertised 163 lessons are live (phases 00 to 12; phases 13 to 15, 26 lessons, are planned), each with docs, a runnable offline `main.py` against a scripted model, tests and a quiz. Young: created 22 Nov 2026, 24 stars, 7 forks, 32 commits, two merged pull requests, MIT.
- **Measured, not assumed.** 136 of 137 lesson test suites pass offline (1,158 tests). The failure, `10.03 test_cpu_limit_kills_busy_code`, is environment-dependent: it sets the CPU soft limit equal to the hard limit, and Linux then sends SIGKILL instead of SIGXCPU (reproduced; `getrlimit(2)` agrees; with the soft limit below the hard limit it gets SIGXCPU). 135 of 137 `main.py` scripts exit 0; the other two are by design. The MCP phase matches the current 2026-07-28 specification.
- **Findings.** README still says "most lessons still need writing" while the roadmap says 137 of 163 are live. Two claims carry no citation (04.11 and 03.05). Live-mode measurements are small samples. The default live provider is a local model server and the code has adapters for several providers, so Atlas exercises stay on the scripted model. Two teaching demos use `shell=True` and should not be copied.
- **Link check** (474 unique links, `scripts/v19/aafs_links.py`): 444 returned 2xx, 8 returned 404 (6 distinct pages confirmed dead on a second network), 15 are bot-blocked (403) and unverified, 5 could not be reached over https from the review box (one is a non-standard port the second-network fetcher also rejects, so it stays unverified), and 2 others (one 400, one 500) were alive on the second network. Plain `http://` links were checked through their `https://` upgrade.
- **Gap map** (18 rows, `docs/aafs_verification.json`): covered 7, closed by v19 5, partial 2, open 2, not compared or not adopted 2 (counts are in the record; keyword mentions show where a topic is named, not how well it is taught).
- **New level L6 "From-Scratch Agent Mechanics"** in the Agentic AI track, seven lessons with a diagram, runnable stdlib code (all deterministic, offline), quiz and verified sources: `g-stop` (stop reasons, budgets, stuck-loop detection), `g-calls` (lossless repair, validation, rejections the model can use), `g-wire` (MCP 2026-07-28 on the wire: stateless JSON-RPC, `server/discover`, per-request `_meta`), `g-guard` (process guards, rlimits, where they stop; includes the SIGXCPU measurement), `g-memgate` (memory write gates, quarantine, poisoning), `g-resume` (journal plus idempotency key, durable agent steps), `g-repomap` (repository maps, graph ranking, token budget).
- **Also added.** The repository on `g-harness`, `g-tools`, `g-mcp`, `g-secure`, `g-mem` and `g-eval`; the current MCP changelog on `g-mcp`; Anthropic sandboxing on `g-secure`; Stripe idempotent requests on `t-durable`; the Library (Repos) entry with the review note; an untimed path "Agent mechanics from scratch"; 12 glossary terms; 45 reverse links.
- **Known limitation, fixed in v20.** The older `g-mcp` lesson taught the `initialize` handshake of earlier revisions. It is flagged, and `g-wire` and the attached changelog cover the current revision; its body was not rewritten.
- **Still open (not built in v19):** tree-of-thoughts search, replanning on surprise, blackboards and mailboxes, terminal agents, generative UI, Pydantic AI.

Build: `python3 scripts/build_v19.py` (applies on top of the committed v18 data and is idempotent; two runs give identical files). Facts: `python3 scripts/v19/verify_aafs.py`. QA: `scripts/qa/qa19.py` (desktop and mobile, run with the Playwright venv) takes screenshots 47 to 52; qa9 `--full`, qa13, qa16, qa17 and qa18 pass, qa14 passes except the pre-existing mobile `jump_ok` false. Audit: 28 new rows (464 rows, all covered). Snippets: 169 Python snippets, 160 execute (the one failure, `m-transformer`, needs PyTorch and predates v19). Link check: 636 of 641 resource URLs returned 2xx; the five exceptions are the three known ones from v17, a transient 429 from GitHub on a v18 URL, and Meta's Rule of Two blog (400 to curl from this box, loaded on a second network).

![Stop reasons lesson](docs/screenshots/47-desktop-g-stop.png)
![Process guard diagram](docs/screenshots/48-desktop-g-guard.png)
![Repository in the Library](docs/screenshots/50-desktop-library-aafs.png)
![L6 on mobile](docs/screenshots/51-mobile-agentic-l6.png)

## What's new in v18: System Design Primer review (`donnemartin/system-design-primer`)

Source: the repository link sent on 26 Nov 2026, reviewed the same day from a depth-50 clone (master `ae9bbd7`, 19 Mar 2026), GitHub repository metadata and an outbound link check of the README. Full record: `docs/sdp_verification.json` (also `docs/sdp_repo_meta.json`, `docs/sdp_facts.json`, per-link results in `docs/sdp_linkcheck.csv`).

- **Verdict.** Great for fundamentals and interview structure (topic index with trade-offs, a four-step method, estimation tables, 8 system design and 6 object-oriented solutions, three Anki decks with 42, 8 and 6 notes). Dated for cloud-native and AI practice: the README text has no mention of Kubernetes, containers, serverless, gRPC, circuit breakers, observability, multi-tenancy, vector search or LLMs, and its company-architecture table links 22 High Scalability posts from 2009 to 2017.
- **Maintenance (evidence).** Not archived; 379,381 stars; 646 open issues and PRs in GitHub's counter (291 issues and 354 PRs by search). The 7 master commits of 2026 (8 to 19 March) are all link or grammar fixes. GitHub's `pushed_at` (15 Sep 2026) is later than the last master commit and is unexplained. License: CC BY 4.0 in `LICENSE.txt`; GitHub reports it as "Other" (NOASSERTION).
- **Link check** (294 unique external links, `scripts/v18/sdp_links.py`): 222 returned 2xx, 2 are dead (404, both confirmed from a second network), 49 are bot-blocked and unverified, 6 sit behind a login wall, 13 could not be reached over https from the review box (spot checks found several alive, so they are not counted dead) and 36 redirect to a different host (for example `techblog.netflix.com`, `blog.twitter.com`, `coreos.com/etcd`, `developers.google.com/protocol-buffers`). The README has 146 plain `http://` link occurrences. The box's egress returns a proxy 500 for every plain `http://` request, so `http://` links were checked via their `https://` upgrade; the first run (before this was understood) was discarded and the checker was rerun.
- **One wrong label.** The primer's "DynamoDB" row links the Dynamo paper, which describes Amazon's internal key-value store, not the AWS service.
- **New level L6 "Primer Gaps and 2026 Extensions"** in the System Design track, six lessons with a diagram, runnable stdlib code, quiz and sources: `sd-primer` (reading the primer in 2026, with the sound-versus-dated table and gap map), `sd-edge` (DNS, reverse proxies, API gateways, service discovery, the LLM gateway), `sd-datastores` (relational, key-value, document, wide-column, graph and vector, federation and denormalization, Dynamo case), `sd-availability` (nines, composite SLAs, the agent-chain penalty, Azure reliable-web-app case), `sd-ratelimit` (token bucket, TPM/RPM quotas, load shedding, Stripe case), `sd-lld` (LRU cache and parking lot).
- **Primer attached** (clean link) to 9 more lessons (`sd-lb`, `sd-cache`, `sd-replication`, `sd-partition`, `sd-cap`, `sd-websearch`, `b-async`, `b-apis`, `b-postgres`; it was already on 4), to the Library (Repos) with the review note, and a new untimed path "System Design Primer, 2026 edition". Verified Microsoft, NGINX, Anthropic and Stripe sources were attached to `a-gateway`, `b-resilience` and `sd-lb`; 38 reverse links point back to the new lessons; 8 glossary terms added.
- **Still open (not built in v18):** multi-tenant isolation as its own lesson, refresh-ahead caching, TCP versus UDP fundamentals, the primer's Mint design, and MapReduce. `docs/anki_system_design.csv` exports all 136 quiz questions of the System Design track as flashcards.

Build: `python3 scripts/build_v18.py` (applies on top of the committed v17 data and is idempotent; two runs give identical files). QA: `scripts/qa/qa18.py` (desktop and mobile) takes screenshots 41 to 46; qa13, qa14, qa16 and qa17 still pass except a pre-existing mobile `jump_ok` false in qa14. Audit: 24 new rows (436 rows, all covered). Link check: all 18 distinct v18 resource URLs returned 200.

![The primer review lesson](docs/screenshots/41-desktop-sd-primer.png)
![Rate limiter lesson diagram](docs/screenshots/42-desktop-sd-ratelimit.png)
![Primer in the Library](docs/screenshots/44-desktop-library-primer.png)
![L6 on mobile](docs/screenshots/45-mobile-sysdesign-l6.png)

## What's new in v17: Kirisando's 24-link list (Library and `#/free`)

Source: Kirisando (@kirisando), a list of 24 "free" AI resources (X post, https://x.com/kirisando/status/2124655056309936233), posted 23 Nov 2026 00:03 UTC (22 Nov 2026, 7:03 PM America/New_York). Every link was checked. The post used Impact affiliate short links (`imp.i384100.net`) for items 15–24; the Atlas stores only the clean, direct URLs, with no tracking parameters.

The post's "total cost: $0" claim does not hold for the Coursera items. The Real-World AI with Claude specialization FAQ says you cannot take it for free. Official Anthropic training for several of the same titles is free on [Claude Academy](https://academy.claude.com/courses), and that is the URL the Atlas lists.

Quoted lines the post attributes to Dario Amodei (junior-lawyer / analyst / consultant work, and the advice "obviously, learning to use AI") were **not found verbatim** in a primary transcript or interview. Related, but not identical, wording appears in [Axios (28 May 2025)](https://www.axios.com/2025/05/28/ai-jobs-white-collar-unemployment-anthropic) and the [CBS 60 Minutes transcript (16 Nov 2025)](https://www.cbsnews.com/news/anthropic-ceo-dario-amodei-warning-of-ai-potential-dangers-60-minutes-transcript/). The Atlas treats the post's quoted lines as an unverified paraphrase and does not invent a source. The post's 95%/5% closer is the post's framing, not a sourced Dario quote.

- **Added to the Library** (16 items): Anthropic's prompt-engineering tutorial and `claude-cookbooks` (the post's `anthropic-cookbook` URL has been renamed), Microsoft Generative AI for Beginners (the official README confirms the post's "21 lessons" claim), the OpenAI Cookbook, Karpathy's `nn-zero-to-hero` series hub, CrewAI and AutoGen as **frameworks not courses** (AutoGen is archived), Awesome LLM Apps (the README says 100+, not "hundreds"), Google Cloud `generative-ai` samples labelled **Study only: Gemini/Vertex-specific**, Claude Academy, the free official Claude API / MCP Advanced / Claude Code 101 courses, the Microsoft Agent Framework Learn overview, the DeepLearning.AI Short Courses catalog, and Dr. Jules White's Claude Code Coursera course listed honestly as **paid**.
- **Added to `#/free`** (9 entries): the Claude Academy catalog and the free official API, intro MCP, MCP Advanced and Claude Code 101 courses, Generative AI for Beginners, the Short Courses catalog, Zero to Hero, and the prompt-engineering tutorial.
- **Refreshed in place:** `microsoft/ai-agents-for-beginners` (still 18 lessons; samples now use Microsoft Agent Framework), the Hugging Face Agents Course (the post's "free and with certification" claim is confirmed: certification is free; Unit 1 + 80% quiz for fundamentals, plus a Unit 4 GAIA-subset 30% project for completion; these are course certificates, not a degree), and `dair-ai/Prompt-Engineering-Guide` (repo last pushed 11 Mar 2026).
- **Skipped, with reasons:** the archived `anthropics/courses` repo (official courses moved to Claude Academy; the old Skilljar site closes in early December 2026); the paywalled AWIT / Coursera "Real-World AI with Claude" specialization and its three courses; Teaching AI Fluency for the engineering Library (educator audience; a free official course exists at academy.claude.com); Claude AI for Marketing (third-party, paid, marketing-focused); Claude From Zero (third-party paid Coursera course in a Rust specialization).
- **Small gaps filled:** `g-frameworks` no longer treats AutoGen as a current option; it now states that the repo is archived and points at Microsoft Agent Framework, and the previously empty CrewAI/AutoGen subtopic has an explanation. Official Claude Academy courses and the renamed cookbooks URL are now in the catalogue.
- **Larger gaps left for a later batch:** there is still no dedicated Atlas lesson that is a full Claude Code practicum, and no hands-on Microsoft Agent Framework lesson (the Learn overview is attached as a resource). A fetch of `github.com/microsoft/agent-framework` from this build environment on 23 Nov 2026 returned 404, so the Atlas links the public Microsoft Learn overview rather than an unconfirmed GitHub URL.
- **Verification record:** `docs/kirisando_verification.json` (all 24 links, the Dario-quote result, what was already in the Atlas, what was dropped, and the gaps).

Build: `python3 scripts/build_v17.py` (applies on top of the committed v16 data and is idempotent). QA: `scripts/qa/qa17.py` (desktop and mobile) takes screenshots 37 to 40. Audit: 15 new rows (412 rows, all covered). Link check: all v17 URLs returned 200.

![Library study-only and archived badges](docs/screenshots/37-desktop-library-study-only.png)

## What's new in v16: Research Frontier (`#/research`, track `research`)

Source: DAIR.AI, "Top AI Papers of the Week (Oct 26 – Nov 1, 2026)" (https://x.com/dair_ai/status/2116949404934406295), taken from a study pack another bot wrote. The pack was **not trusted as written**: every paper was re-read on arXiv, and the lessons use only figures found in the papers themselves.

**Everything in this section is active research, not established practice.** The page explains that, gives an 8-step guide to reading a paper critically (plus a concept card), and every lesson separates what the paper established, what it claimed and what is opinion.

- **Ten lessons, in this order:** (1) Verification in Agent Harnesses 2610.34577, (2) HarnessMM 2610.32813, (3) EMMA 2610.35966, (4) AgentBaton 2610.35959, (5) Agentic Backdoors 2610.37741, (6) A Heart Means Recursion 2610.36449, (7) DecisionRAG 2610.35868, (8) System One Rerankers 2610.32318, (9) Unified Training 2610.40564, (10) EmbeddingGemma 2 2610.37364 (**study only**: the user does not use Google AI models, so its exercise runs no Gemma or Google model).
- **Each lesson** has an intuition, how it works, a Mermaid diagram, a worked example, runnable code, common mistakes, "the real results" (exact numbers, each linked to its section of the paper), an established / claimed / opinion box, takeaways, a quiz, resources and a **paper club drill** (one design question that applies the paper to a real system). A paper header shows the arXiv title, authors, v1 date, abstract / HTML / PDF links, and the verification status with notes. Each lesson links both ways to related existing lessons (agent evals, memory, routing, security, RAG and reranking, post-training, embeddings).
- **Exercises** use only pure Python in mock mode (`scripts/v16/code/`, standard library only, offline, no network and no model). Where a real model would go, the comments name Claude, Codex (OpenAI) or Grok clients. Toy numbers are labelled as toys and are not the papers' numbers.
- **Untimed path:** "Research Frontier (DAIR.AI Oct 26 – Nov 1 2026)" (each paper is preceded by the established lesson it builds on).
- **Verification record:** `docs/research_verification.json` is written by `python3 scripts/v16/verify_papers.py --write`. It checks each paper's arXiv abstract page (title, all authors, v1 date) and that every figure in every lesson result occurs in the stated section of the paper's arXiv HTML. The build refuses to run if the lessons and that record disagree.

| # | Paper | arXiv | Result of checking the pack against the paper |
|---|-------|-------|-----------------------------------------------|
| 1 | Rethinking Verification in Agent Harnesses | 2610.34577 | Confirmed. Caveat: only Qwen, GLM, DeepSeek, Kimi and MiniMax coding models were tested. |
| 2 | HarnessMM (Recursive Self-Improvement for Harness Token Efficiency) | 2610.32813 | Confirmed with notes: "Codex" and "DeepSeek Harness" are runtimes with a pinned backbone, not evidence about OpenAI Codex models. |
| 3 | EMMA (Structured Episodic Memory for Multi-Agent Workflow Synthesis) | 2610.35966 | **Mismatch found:** the pack read the Table 4 columns in the wrong order (AppWorld, KramaBench, BBEH); the paper's order is KB, BBEH, AppW. The paper's text says "Table 5" where Table 4 is meant. |
| 4 | AgentBaton (Efficient Model Collaboration in Agentic Tasks) | 2610.35959 | Confirmed (0/113, 6/113, 113/113 match Table 2). |
| 5 | Agentic Backdoors via Pretraining Poisoning | 2610.37741 | Confirmed with notes: small models (0.6B to 4B), fixed-string payload; production-scale severity is the authors' expectation. Defender's view only. |
| 6 | A Heart Means Recursion (Exploring Visual Meaning and Communication in VLMs) | 2610.36449 | Confirmed. Synthetic tasks; the human study has 7 participants. |
| 7 | DecisionRAG (Retriever-Free Retrieval: Navigating Documents with Decision Models) | 2610.35868 | Confirmed with notes: GPT-5 reranking is level (47.5 vs 47.4 R@1) or ahead (ConditionalQA Hit@1 73.4 vs 69.7) in the paper's own Table 2. The honest claim is "comparable". |
| 8 | System One models Are Not Better Rerankers | 2610.32318 | Confirmed (arXiv writes a lowercase "models"). Released Qwen-based models only. |
| 9 | Training Foundation Models with a Single Algorithm (Unified Training) | 2610.40564 | Confirmed with notes: 124M and 0.76B models, no universally best mixture. |
| 10 | EmbeddingGemma 2: Unified and Efficient Multimodal Representations | 2610.37364 | Confirmed with notes: the "new Pareto frontier" is the vendor's own chart; larger models score higher on MTEB multilingual in the same table. |

Also found: the pack's author affiliations are not in arXiv metadata, so they are not used; the roundup's short names (DecisionRAG, Unified Training, ...) differ from the arXiv titles, which each lesson shows.

Build: `python3 scripts/build_v16.py` (applies on top of the committed v15 data and is idempotent). QA: `scripts/qa/qa16.py` (desktop and mobile) takes screenshots 33 to 36. Audit: 12 new rows (397 rows, all covered).

![Research Frontier](docs/screenshots/33-desktop-research-frontier.png)

## What's new in v15: AI Engineer Interview Prep (`#/interview`)

Source: diva (@divaagurlxw), "15 AI engineer interview concepts" (X post, https://x.com/divaagurlxw/status/2112462473412616559). The post says "90% of AI Engineer interviews" are these concepts. That figure is unsourced, so the Atlas treats the list as a checklist and does not repeat the figure.

- **17 modules.** Modules 1–15 are diva's concepts. The Atlas added module 16 (coding round: DSA patterns, a streaming chat endpoint, retry and backoff, JSON-schema validation, simple retrieval) and module 17 (AI system design round, linked to the sd-* lessons including sd-interview).
- **Every module includes:**
  - links to the Atlas lessons that teach it (108 links to 84 distinct lessons);
  - related Project Ladder builds;
  - a 2-minute whiteboard prompt;
  - 6 or 7 practice questions, each tagged junior, mid or senior, with a "strong answer covers" checklist and a common weak answer.
- **103 questions:** 18 junior, 44 mid, 41 senior. RAG includes the refund-policy drill (retrieval failure vs generation failure). The questions are practice prompts written for the Atlas, not questions collected from real interviews.
- **Mock-interview mode.** A random question picker works across all modules, per module, or on your weak modules only. You reveal the strong answer, then rate yourself Weak, OK or Strong. Ratings are stored in `localStorage` (`progress.iv`), and a module is marked "Needs work" if any of its answers is rated Weak or its average rating is below OK.
- **Also on the page:**
  - "How AI engineer interviews are usually structured" (recruiter screen, coding, ML/LLM fundamentals, system design, behavioral and project deep-dive), described as typical, not as statistics;
  - a project deep-dive template tied to the Project Ladder.
- **An untimed path,** "AI Engineer Interview Prep", with 35 lesson steps.
- **Two gaps found while mapping were filled with one subtopic each:** pruning and structured sparsity (i-quant), and RAG vs fine-tuning for fresh data (e-rag).
- **Audit.** 31 rows attributed to diva were added, and all 385 rows read "covered".

Build: `python3 scripts/build_v15.py` (applies on top of the committed v14 data and is idempotent). QA: `scripts/qa/qa15.py` (desktop and mobile) takes screenshots 31 and 32.

![Interview prep](docs/screenshots/31-desktop-interview-prep.png)
![Mobile mock interview](docs/screenshots/32-mobile-mock-interview.png)

## What's new in v14: the Library (from Ansh Bhatnagar's roadmap)

Source: Ansh Bhatnagar (@iansh04_), AI learning roadmap image (X post, https://x.com/iansh04_/status/2112424761221603800). The image is cut off partway through its Books list, so only the visible items were used and nothing below the cut was guessed.

- **Library on `#/free`.** 28 items, grouped as Videos (8), Repos (10), Guides (5) and Books (5). Each has its real title (from YouTube oEmbed or the watch page, the GitHub API, or the publisher page), a one-line note, a Free or Paid tag, and links to related lessons. Where the post's label differs from the real title, the item shows a "Post label" note (8 items). 24 items are free and 4 are paid books. "Free (PDF); print is paid" and "Free (code/summaries); book is paid" count as free.
- **18 annotated resources on 14 lessons**, each added only if the lesson did not already have that URL. Examples: dmls-book on m-ship and m-eval, Understanding Deep Learning on sc-nn, Raschka on m-transformer, and the OpenAI and Google agent guides on the agentic lessons.
- **Deduped (4).** GenAI_Agents was listed twice. Anthropic's "Building effective agents" was already on 18 lessons. The Made With ML and Prompt Engineering Guide repos were not attached to lessons because those lessons already link the rendered sites.
- **Book 5** has no URL in the image. It is Michael Albada's "Building Applications with AI Agents" (O'Reilly, 2025). The O'Reilly page was verified, and the author's GitHub repo links to it.
- **Dropped:** none, because every visible link was live.
- **Audit.** 28 rows attributed to Ansh Bhatnagar were added to `docs/coverage_audit.csv`, and all 354 rows read "covered".

Build: `python3 scripts/build_v14.py` (applies on top of the committed v13 data and is idempotent). QA: `scripts/qa/qa14.py` checks the Library and takes screenshot 30.

![Library](docs/screenshots/30-desktop-library.png)

## What's new in v13: System Design & Distributed Systems (Neo Kim's 15 case studies)

Source: Neo Kim (@systemdesignone), "15 system design case studies" (X post). The post's "god-level in 3 weeks" framing is hype, so the new path is untimed. All 15 case studies, plus the gaps that had zero coverage before (CAP, PACELC, consistent hashing, consistency models, CRDT/OT, inverted indexes, geospatial indexing, sagas, estimation), are rows in `docs/coverage_audit.csv`. That is 32 new rows, and all 326 rows read "covered".

- **New track: System Design & Distributed Systems** (`#/track/sysdesign`, placed after Backend and ML). It has 28 lessons at the full lesson bar, plus hero and level art. 27 lessons have stdlib-only Python snippets that run; `sd-interview` is conceptual by design.
  - **L1 building blocks:**
    - estimation (Norvig latency numbers)
    - load balancing (Google Maglev)
    - caching and CDNs (Facebook memcache, NSDI '13)
    - replication (Amazon Dynamo)
    - partitioning and a consistent-hash ring with vnodes (Discord)
    - CAP, PACELC and consistency models (Brewer's "CAP twelve years later")
  - **L2 patterns:**
    - Raft consensus (the Raft paper)
    - logs and messaging (Spotify event delivery)
    - 2PC, sagas, outbox and idempotency keys (Stripe)
    - real-time connections (Slack)
    - OT vs CRDTs (Figma)
    - inverted index and BM25 (illustrative)
    - geohash, quadtree, S2 and H3 (Uber H3)
  - **L3–L4 case studies:** each one covers requirements, estimates, a high-level diagram, a deep dive on the key trade-off, failure modes and how it maps to AI systems.
    - Kafka (the LinkedIn Kafka paper)
    - Google Search (Brin & Page, 1998)
    - YouTube and Spotify (Vitess history)
    - Google Docs (Google Drive blog on OT)
    - WhatsApp and Slack (WhatsApp's "1 million is so 2011")
    - Twitter timeline and Reddit (Twitter's 2017 infrastructure post and 2013 TPS record; Reddit's r/place post)
    - Bluesky (Kleppmann et al., DIN '24)
    - Uber ETA (DeepETA)
    - Bitly URL shortener (illustrative drill: 100M writes/month, 10:1 reads, 5 years)
    - stock exchange (LMAX, Martin Fowler)
    - payments (Airbnb Orpheus)
  - **L5 AI systems:**
    - a ChatGPT-scale chat service (vLLM PagedAttention)
    - RAG over 100M documents (DiskANN)
    - a multi-tenant agent platform (Firecracker)
    - the system design interview method
- **Verification.** Every real case was checked against a source that was actually fetched. The hybrid celebrity fan-out is presented as a general pattern, because no fetched source details Twitter's exact rule. The four lessons without a verified case are labelled "Illustrative scenario".
- **New content:**
  - an untimed path, "System Design (Neo Kim case studies)", with all 28 lessons plus the capstone
  - all 28 lessons on the Universal Agentic Path, after the ML lessons
  - a capstone: a load-tested URL shortener plus one AI-system design doc
  - 2 concept cards: CAP/PACELC, and fan-out on write vs read
  - 34 glossary terms
  - role mappings for Solutions Architect, Platform, AI Infra, FDE and AI Engineer
- **Cross-links.** A new "Related lessons" line on each lesson links to existing lessons instead of duplicating them: `b-async`, `b-resilience`, `a-scale`, `d-cdc`, `a-ref`, `e-cache`, `t-durable`, `e-vector`, `e-rag`, `e-voice` and others. That is 62 links in total.
- **Fix:** Mermaid labels in every lesson diagram inherited the site's light paragraph colour, which made them nearly unreadable on the light diagram background. They now render dark.

Build: `python3 scripts/build_v13.py` (applies on top of the committed v12 data and is idempotent). QA: `scripts/qa/qa13.py`.

![System design case study with diagram](docs/screenshots/28-desktop-system-design-lesson.png)

## What's new in v12: ML & Deep Learning Foundations, an AI Engineer roadmap path and free courses

Source: Dhanush N, "AI Engineer: The Ultimate Learning Roadmap" (X post). Every one of its 13 sections is mapped in `docs/coverage_audit.csv` (65 rows, all "covered").

- **New track: ML & Deep Learning Foundations** (`#/track/ml`). It has 7 lessons at the full lesson bar, and every snippet runs under numpy / pandas / scikit-learn / PyTorch / FastAPI:
  1. Math for ML (vectors, gradients, gradient descent, Adam)
  2. Data wrangling and leakage
  3. Classical ML with scikit-learn
  4. Evaluating models (precision/recall, PR-AUC, calibration)
  5. PyTorch training loops
  6. A transformer from scratch (attention widget)
  7. Shipping an AI service (FastAPI, Pydantic, tests, drift/PSI)
- **Sourced case studies** for these lessons:
  - Kapoor & Narayanan on leakage (arXiv 2207.07048)
  - Uber Michelangelo
  - The Epic Sepsis Model external validation (JAMA Intern Med 2021, PubMed 34152373)
  - nanoGPT
  - Booking.com's "150 successful ML models" (KDD 2019)
- **New path:** "AI Engineer (Dhanush N roadmap)", untimed. The ML lessons are also on the Universal Agentic Path, after the backend foundations.
- **New content:** an ML capstone ("Churn Model to Monitored Production Service"), 2 new concept cards (precision-recall trade-off, bias-variance) and 31 new glossary terms. The AI Engineer, ML/Post-training and Data Engineer roles now include the new lessons.
- **Free courses** (`#/free`): 30 free courses and docs from a "LEARN AI FOR FREE" list. Each was checked live, uses its canonical URL, is deduplicated, and is paired with lessons. 14 of them were also added as annotated resources on existing lessons. buildwithai.com was dropped because it returns 404.
- **Fixes:**
  - Glossary entries added in v10/v11 used a `definition` key and rendered as "undefined". They are now normalised to `def`.
  - The v11 agent lessons on the universal path now sit next to agent frameworks rather than after the capstones.
  - Two moved links were updated: Python wiki TimeComplexity and Stanford CS336.

Build: `python3 scripts/build_v12.py` (applies on top of the committed v11 data and is idempotent).

## What's new in v10: backend foundations and FDE engagement craft

Source: Dhanush N, "Forward Deployed Engineer: The Ultimate Roadmap". A coverage grep against it found gaps in PostgreSQL, MongoDB, webhooks, DSA and SAML, and thin coverage of GraphQL, SOWs and change management. v10 fills them at the full v9 lesson bar.

- **New track: Backend & Software Foundations (12 lessons, L1–L4).**
  - Python and TypeScript; DSA; Git, Linux and the CLI; debugging.
  - REST vs GraphQL vs gRPC; PostgreSQL (indexing, transactions, pgvector); MongoDB and document stores.
  - OAuth2, OIDC, SAML SSO, RBAC and ABAC; caching, queues and background jobs; webhooks and event-driven integration.
  - API design and versioning; rate limits, retries, timeouts and idempotency.
- **Five FDE engagement-craft lessons in the Architect track.**
  - Discovery, requirements and SOW scoping with success metrics.
  - Pilot to production: security review, data residency and procurement.
  - Enterprise integration: SSO, VPN/on-prem, SAP, Salesforce and ServiceNow.
  - Change management, adoption and stakeholder communication.
  - ROI baseline and business impact.
- **Two new concept cards:** the FDE pilot-to-production gate and the enterprise integration map.
- **12 new real case studies,** each with a verified source URL: Dropbox, Cloudflare, GitLab, GitHub, Notion, Discord, Slack, Stripe (×2), Morgan Stanley (×2) and Klarna. The other 5 new lessons use labelled illustrative scenarios.
- **New FDE capstone:** ship an AI support assistant into an existing product, with SSO, a ticketing integration, evals and an ROI report.
- **Mapping and coverage.**
  - Role mappings updated: FDE, AI Engineer, Data Engineer, Solutions Architect and Product.
  - The Universal path now includes all 17 new lessons.
  - New untimed path: "Forward Deployed Engineer (Dhanush N roadmap)" (33 steps, 11 sections).
  - 16 new glossary terms.
  - 34 attributed roadmap topics added to `docs/coverage_audit.csv`. All 34 are covered.
- Build: `python3 scripts/build_v10.py` (runs build_v9 → … → v3, then adds the v10 content from `scripts/v10/`).

## What's new in v9: real cases, real code, real annotations

- **44 lessons now cite a real, publicly documented case study** from 31 sources, including Klarna, Uber, Shopify, LinkedIn, DoorDash, Meta (Llama 3, GenAI clusters, RoCE, TestGen-LLM), OpenAI (Kubernetes at 7,500 nodes), Anthropic, Apple, Moonshot AI (Mooncake), DeepSeek, Google (Zanzibar, code migrations), GitHub Copilot, JPMorgan Chase, Grab, Honeycomb, Air Canada, Replit, PromptArmor (Slack AI) and Invariant Labs (GitHub MCP).
  - Each case has a source link, a 2–4 sentence summary and the lesson to draw from it. Every fact was checked against the source page.
  - The other 85 lessons keep their enterprise example, now clearly labelled **Illustrative scenario**. We never invent company facts.
  - Cases live in `scripts/v9/cases.py`.
- **Code in 117 of 129 lessons**, shown with a language label and a copy button. 12 lessons are marked **Conceptual** on purpose (org design, reference architectures, regulation and similar).
  - `python3 scripts/v9/test_snippets.py` checks every snippet:
    - all 96 Python snippets pass `ast.parse`, and the 93 that need no network, GPU or third-party SDK run cleanly;
    - the 13 YAML snippets parse;
    - the 5 bash snippets pass `bash -n`.
  - The 3 SDK snippets (MCP server, OpenAI Agents SDK, Playwright) are syntax-checked only.
- **Page-specific notes for all 275 resources.** Each "why read this" note was written from the fetched page. A few pages blocked our fetcher (O'Reilly, ISO, docs.vllm.ai); those notes are based on the known content and say so. Notes are in `scripts/v9/resnotes9.py`.
- **QA:** `scripts/qa/qa9.py --full` loads all 129 lessons on desktop and mobile. Every lesson has code or a conceptual note plus a labelled scenario, all 44 case blocks render, and there are 0 console errors and no horizontal overflow.

![Code and case study in a lesson](docs/screenshots/22-desktop-lesson-code-and-case.png)

![A real case study on mobile](docs/screenshots/23-mobile-lesson-case-study.png)

## What's new in v8: learn on-site

- **Every subject is now a full lesson.** Each has: 💡 Intuition → ⚙️ How it works → 🗺️ Diagram → 🧪 Interactive explainer (where relevant) → 🧮 Worked example or code → 📚 Topics (with subtopic explanations) → ⚠️ Common mistakes → 🏢 In the enterprise → ✅ Key takeaways → 📝 Quiz → 🔗 Annotated resources (why to read each one, plus its level) → lab and prev/next.
- **11 interactive explainers**, all dependency-free JS + SVG and keyboard accessible: softmax & temperature, tokenization, self-attention, KV cache memory, static vs continuous batching, quantization, RAG retrieval, agent loop, eval math (pass@k / pass^k / sample size), model routing, context budget. Find them all under **Explainers** (`#/playground`).
- **Learner UX:**
  - Home course map.
  - Mastery levels per lesson (Familiar / Proficient / Mastered, earned through quizzes), reading time and prev/next.
  - Deep-linkable routes (`#/lesson/<id>`, `#/track/<id>`, …).
  - Mobile reading typography; skip link, focus rings and diagram alt text.
  - XP, ranks and new badges.
- **Pedagogy:** see [`docs/pedagogy.md`](docs/pedagogy.md) for what we borrowed from Khan Academy, DeepLearning.AI, Hugging Face, fast.ai, Google MLCC and Microsoft Learn.
- **Quality bar enforced by the build:** `scripts/build_v8.py` fails if any lesson is missing a section. Lesson content lives in `scripts/v8/lessons/*.py`, and resource notes in `scripts/v8/resnotes.py`.
- **QA:** all 129 lessons load in headless Chrome on desktop (1440px) and mobile (390px). Every diagram renders, every explainer mounts, there are 0 console errors and no horizontal overflow.

![Lesson diagram and explainer](docs/screenshots/19-desktop-lesson-diagram-widget.png)

### New in v7: Suraj Sharma's 12 stages
This version goes deeper on the stages of Suraj Sharma's "6 months to become an AI Engineer in the Agentic Era" that the atlas covered only thinly:
- **8 new topics:** context engineering and token budgets, agentic RAG with self-correction, raw MCP over JSON-RPC, streaming UX, graceful-degradation fallback chains, the DPO feedback flywheel, ADRs and teardowns, and three-tier memory.
- **3 concept cards, with diagrams and worked math:** Context Token Budget Allocator, Agentic RAG Self-Correction Loop, and Fallback and Degradation Chain.
- **7 Project Ladder builds:** p-context, p-mcp-raw, p-agentic-rag, p-memory, p-streaming, p-flywheel and p-teardown.
- **An untimed path**, "Agentic AI Engineer (Suraj Sharma's 12 stages)", that maps each stage to a subject and a ladder project.
- **18 audit topics** attributed to the post, all now covered (185 of 185 audit items).

## New in v6: coverage audit
We checked the atlas against 167 topics taken from about 45 job postings from 2026, course syllabi (DeepLearning.AI, CS336, CS224N, FSDL, Hugging Face), vendor docs (OpenAI, Anthropic, Google, Bedrock, Azure Foundry, Databricks, LangChain, LlamaIndex) and roadmap repos. Before: 114 covered, 31 thin, 22 missing. After: 167 covered. See `docs/coverage_audit.csv` (after) and `docs/coverage_audit_before.csv`. To re-run it: `python3 scripts/audit/audit.py`.
The audit added 8 subjects: NLP Foundations, Agentic Design Patterns, Agent Frameworks & Platforms, Reasoning Models & API Platform, RL Environments, Generative Media, Agent Attacks and Responsible AI. It also added 8 topics to existing subjects.

## New in v5

- **Project Ladder view: one AI skill = one project.** There are 21 hands-on builds (28 as of v7) in 4 tiers (Starter → Expert). Each has a goal, stack options, steps, stretch goals, checkable "done when" criteria, mapped roles and linked subjects. They cover semantic search over notes, your own MCP server to a database, function calling that books real calendar meetings, evals that catch prompt regressions, multimodal PDF RAG, a receipt reader, model routing, an observability dashboard, guardrails, a research/cold-email agent, a LoRA fine-tune in your voice, and a phone voice agent. The agentic, data and ops builds are CDC data product, durable workflows, kill switches, policy as code, audit trail, secure landing zone, trajectory evals, self-hosted inference and an end-to-end FDE engagement.
- **3 new subjects:** Multimodal and Document RAG (layout parsing, tables/charts, ColPali visual retrieval, multimodal embeddings), Vision and Document AI (OCR vs VLM extraction, validated JSON from receipts and invoices), and Real-Time Voice Agents (STT/TTS, speech-to-speech, VAD and turn-taking, barge-in, latency budget, SIP/Twilio).
- **3 new concept cards:** voice agent latency pipeline · document/multimodal RAG pipeline · model router (cheap vs smart).

### New in v4

- **Roles view.** Each of the 13 role cards maps to existing and new subjects. Shared subjects are linked, not duplicated, and a 🔗 count shows how many roles reuse each one.
- **AI-Ready Data Engineering track (11 subjects):** lakehouse and table formats, semantic layer and text-to-SQL, CDC and streaming freshness, unstructured pipelines, data contracts and circuit breakers, catalogs and lineage, connecting agents to enterprise data (APIs, MCP, OAuth on-behalf-of), permission-aware retrieval, AI-ready data products and mesh, agent memory and write-back data, and data ops for agent fleets.
- **AgentOps, Evals, Security & Governance track (12 subjects):** tracing and SLOs, eval engineering and golden sets, queues and durable execution, LLM-as-judge calibration and online evals, cloud security for AI (workload identity, private endpoints, KMS, CSPM/AI-SPM), threat modeling, red teaming and sandboxing, policy as code (OPA/Cedar), AI audit logging, the EU AI Act / NIST AI RMF / ISO 42001 controls crosswalk (updated for the Digital Omnibus, Reg. (EU) 2026/1744), trajectory evals and pass^k, kill switches, budgets and runbooks, and operating agent fleets 24/7.
- **Delivery and platform subjects:** forward deployed engineering (discovery to production), AI solutions architecture and sizing, AI product management for agents, and AI platform / LLMOps.
- **10 new concept cards:** agent–data integration reference architecture · permission-aware RAG · CDC freshness budget · unstructured pipeline · Agent Ops control loop · eval pipeline · policy-as-code gates · AI audit trail · controls crosswalk · FDE engagement lifecycle.

## Repository layout and how to work with it

This repository, `LoopGravity/ai-tutor-free`, is the canonical home of the full Atlas project and keeps the git history of every version (v1 to v21).

| Folder | What is in it |
|---|---|
| `index.html`, `assets/` | The site itself: app shell, UI code, widgets, SVG art, bundled Mermaid. Site source, no build step. |
| `data/` | Lessons, quizzes, paths, glossary, Library and free-course catalogue (`curriculum.json`, `concepts.json`, per-track `_*.json`). |
| `scripts/` | Build scripts per version (`build_v3.py` to `build_v21.py`) and their lesson generators (`scripts/v*/`, with code snippets in `scripts/v*/code/`). |
| `scripts/qa/` | QA: headless-Chrome checks `qa9.py` to `qa21.py`, the whole-site validator `validate_content.py`, the third-party snippet runner `run_thirdparty.py`. |
| `scripts/linkcheck.py`, `scripts/audit/` | Link check of every resource URL; coverage audit against the topic checklist. |
| `docs/` | Audits, verification JSONs, link-check CSVs, Anki CSV, gap audits (`docs/v21_gap_audit.md`), screenshots (`docs/screenshots/`), `EXCLUDED.md`. |
| `docs/archive/`, `docs/reviews/` | Earlier precursor build and snapshot; run outputs from the v19 and v20 repository reviews. |
| `jobs/` | Job records (status files, regression scripts and logs) for v18 to v21, and the Facebook reel resource extraction in `jobs/fbreel/`. |

### Run it locally

```bash
git clone https://github.com/LoopGravity/ai-tutor-free.git
cd ai-tutor-free
python3 -m http.server 8080      # then open http://localhost:8080
```

Opening `index.html` directly in a browser also works; the site is fully offline.

### Run QA

```bash
python3 -m venv qa-venv && qa-venv/bin/pip install playwright numpy pyyaml && qa-venv/bin/python -m playwright install chromium
for q in qa9 qa12 qa13 qa14 qa15 qa16 qa17 qa18 qa19 qa20 qa21; do qa-venv/bin/python scripts/qa/$q.py; done
qa-venv/bin/python scripts/qa/qa9.py --full          # every lesson, desktop and mobile
python3 scripts/qa/validate_content.py              # ids, titles, quizzes, orphans, paths, glossary -> docs/content_validation.json
qa-venv/bin/python scripts/v9/test_snippets.py      # syntax-check and run lesson code
python3 scripts/linkcheck.py                        # -> docs/resources_linkcheck.csv
python3 scripts/audit/audit.py                      # -> docs/coverage_audit.csv
```

Snippets that need third-party packages are listed by `test_snippets.py` as skipped. `scripts/qa/run_thirdparty.py` runs them in their own venvs (Pydantic AI, Microsoft Agent Framework, torch); see `docs/thirdparty_snippets.json`.

### Rebuild

Each version's build applies on top of the previous committed data. For v21: restore the committed data if needed, then `python3 scripts/build_v21.py`. Running it twice gives identical files.

### Deploy

- **Vercel:** deploy the repository root as a static site (no build command, output directory `.`). The v21 site is at https://ai-learning-atlas-alpha.vercel.app
- **GitHub Pages:** `.github/workflows/pages.yml` publishes the repository root; set Pages source to "GitHub Actions".

## Use it

Open `index.html` in any modern browser. **It works fully offline:** Mermaid is bundled in `assets/vendor/`, and the page loads nothing from a CDN.

```bash
python3 -m http.server 8080   # optional; then open http://localhost:8080
```

Progress, XP, rank and streaks are saved in your browser (`localStorage`). Use **Export progress** to move them to another device.

## What's inside

- **Tracks → levels → subjects → topics → subtopics.** Every subject has *why it matters*, an original explainer, 3+ verified resources, a hands-on lab and a self-check quiz. Every topic has its own 60–150 word explainer.
- **Concept cards**, including new in v3: NCCL collectives & ring all-reduce · GPU sharing (MIG / time-slicing / MPS / DRA) · cold-start math · LLM gateway & KV-aware routing · cost per 1M tokens & capacity planning · prompt-injection defense in depth · MoE routing & capacity · HNSW / IVF / PQ · GraphRAG · A2A · computer-use agents · distillation · RoPE & long context · GPU failure triage (Xid, ECC, NCCL hangs).
- **AI infrastructure gap fill**: GPU interconnects & collective debugging, GPU sharing & batch scheduling (GPU Operator, MIG, time-slicing, DRA, Kueue, Volcano), GPU failure operations, AI-specific platform security (prompt injection, weight exfiltration, agent/tool/MCP permissions), unit economics & capacity/power planning, weight loading & cold start, LLM gateways & inference routing, P/D disaggregation frameworks, vector search internals.
- **Capstones** (one per track). Each one covers architecture, infra, deploy, security, observability, scaling and cost.
- **Learning paths**, with no fixed timelines: Cloud/DevOps → AI Infra · SWE → AI Engineer · Solutions Architect for clients · Perf engineer → Inference · AI Engineer → Agent builder.
- **Glossary**: A–Z, filtered by the search box.

| Path | Purpose |
|------|---------|
| `scripts/build_v21.py`, `scripts/v21/`, `docs/v21_gap_audit.md` | v21 build: 16 lessons in `g21a/b/c.py`, snippets in `scripts/v21/code/`, extras and corrections in `extras21.py`; `scripts/qa/qa21.py`, `scripts/qa/validate_content.py`, `scripts/qa/run_thirdparty.py` |
| `index.html` | App shell (curriculum + concepts embedded) |
| `assets/js/app.js` | UI logic (routes, lessons, mastery, XP/badges) |
| `assets/js/widgets.js` | 11 interactive explainers (no dependencies) |
| `scripts/build_v10.py` | Current build: runs build_v9, then adds the Backend track, FDE craft lessons, concepts, capstone, paths, roles and glossary from `scripts/v10/`, validates the full lesson bar, re-embeds `index.html` |
| `scripts/build_v9.py` | v9 build: runs build_v8, then adds case studies, code or conceptual flags and page-specific resource notes, validates them, re-embeds `index.html` |
| `scripts/v9/test_snippets.py` | Syntax-checks and runs the lesson code snippets |
| `scripts/qa/qa9.py` | Headless-Chrome QA of all lessons (desktop + mobile) |
| `scripts/build_v13.py`, `scripts/v13/` | v13 build: System Design track (28 lessons, snippets in `scripts/v13/code/`), extras, cross-links; `scripts/qa/qa13.py` checks it and takes screenshots 28–29 |
| `scripts/build_v16.py`, `scripts/v16/` | v16 build: Research Frontier (10 paper lessons in `rf16a/b5/b/c.py`, exercises in `scripts/v16/code/`, extras in `extras16.py`); `scripts/v16/verify_papers.py` re-checks every lesson figure against arXiv and writes `docs/research_verification.json`; `scripts/qa/qa16.py` checks it and takes screenshots 33–36 |
| `scripts/build_v20.py`, `scripts/v20/`, `docs/rlbook_verification.json` | v20 build: RL Book review (eight RL lessons in `g20a.py`/`g20b.py`/`g20c.py`, snippets in `scripts/v20/code/`, numerical checks in `scripts/v20/checks/`, extras in `extras20.py`, the g-mcp rewrite in `mcpfix20.py`); `verify_rlbook.py` and `rlbook_links.py` produce the facts and link check; `scripts/qa/qa20.py` checks it and takes screenshots 53–59 |
| `scripts/build_v19.py`, `scripts/v19/`, `docs/aafs_verification.json` | v19 build: Agentic AI from Scratch review (L6 lessons in `g19a.py`/`g19b.py`, snippets in `scripts/v19/code/`, extras in `extras19.py`); `aafs_links.py` checks the repository's links, `verify_aafs.py` measures the clone and test runs; `scripts/qa/qa19.py` checks it and takes screenshots 47–52; job record in `jobs/atlas-v19/` |
| `scripts/build_v18.py`, `scripts/v18/`, `docs/sdp_verification.json` | v18 build: System Design Primer review (L6 lessons in `sd18a.py`/`sd18b.py`, snippets in `scripts/v18/code/`, extras in `extras18.py`); `sdp_links.py` checks the README links, `verify_sdp.py` measures the clone; `scripts/qa/qa18.py` checks it and takes screenshots 41–46 |
| `scripts/build_v17.py`, `scripts/v17/`, `docs/kirisando_verification.json` | v17 build: Kirisando 24-link review (Library + `#/free` + lesson resources + AutoGen wording fix) from `scripts/v17/extras17.py`; writes the per-link verification record; `scripts/qa/qa17.py` checks it and takes screenshots 37–40 |
| `scripts/build_v14.py`, `scripts/v14/` | v14 build: Library (28 items) and 18 lesson resources from `scripts/v14/extras14.py`; `scripts/qa/qa14.py` checks it and takes screenshot 30 |
| `scripts/build_v8.py` | v8 build: runs the v7→v3 chain, merges `scripts/v8/lessons/*` and resource notes, validates the lesson bar, re-embeds `index.html` |
| `docs/pedagogy.md` | Lesson design and rationale |
| `assets/img/` | SVG illustrations (track heroes, level art) |
| `assets/vendor/mermaid.min.js` | Bundled Mermaid (offline diagrams) |
| `data/curriculum.json`, `data/concepts.json` | Full content (also per-track `data/_*.json` and `data/_roles.json`) |
| `scripts/build_v5.py` | Runs `build_v4.py` (which runs `build_v3.py`), then merges `scripts/v5/*` (voice/doc/vision subjects, concepts, Project Ladder) and re-embeds `index.html` |
| `scripts/linkcheck.py` | HTTP-checks every resource URL → `docs/resources_linkcheck.csv` |
| `docs/` | Screenshots, link report, stats, launch drafts |

## Link check

All 625 unique URLs (lesson resources, the free-course catalogue, the Library and each research lesson's paper abstract, HTML and PDF links) were re-checked on 2026-11-26 for v18, and 622 passed the automated curl check. Every URL added in v18 returned 200. The three exceptions are the same known ones as in v17, none added in v18: nlp.stanford.edu/IR-book returned 000 (TLS error, status 35) from this box, and alignmentforum.org and iso.org/standard/81230 return 403 to curl. The 294 outbound links of the System Design Primer README are reported separately in `docs/sdp_linkcheck.csv` (see v18 above).

For v20, 652 of 656 resource URLs passed the curl check on 2026-11-26 (the four exceptions are listed under What's new in v20; none is new in v20); the 30 links of the v20 review are in `docs/rlbook_linkcheck.csv`.

For v19, 636 of 641 resource URLs passed the curl check on 2026-11-26; every URL added in v19 returned 2xx except Meta's Rule of Two blog (400 to curl from this box; it loaded on a second network). The 474 outbound links of the reviewed repository are covered in `docs/aafs_verification.json`.

For v21, 711 of 715 resource URLs passed the curl check on 2026-12-16. The four exceptions are known from earlier versions: Meta's Rule of Two blog (400 to curl; loaded on a second network), nlp.stanford.edu/IR-book (000; unreachable on both networks, DOI fallback added), and 403 bot blocks on the Alignment Forum home page and ISO 42001. The two vLLM docs URLs that returned 429 during the v20 regression returned 200 on a second network; the moved vLLM benchmarks URL was replaced.

## GitHub Pages

The workflow `.github/workflows/pages.yml` publishes the repo root. After pushing, set Pages source to "GitHub Actions". No build step is needed.

## License

- **Content** (lesson text, explainers, quizzes, diagrams, glossary, docs and audits): [Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE-CONTENT). You may share and adapt it with attribution to **Sapient Edge**.
- **Code** (HTML, JavaScript, CSS, Python and shell scripts): [MIT](./LICENSE).
- How to tell them apart: files under `data/` and the prose in `docs/` and `README.md` are content; `index.html`, `assets/js/`, `assets/css/` and `scripts/` are code. Code snippets printed inside lessons are part of the lesson content and are also free to reuse.
- Bundled Mermaid (`assets/vendor/`) is MIT-licensed by its authors. Linked third-party resources keep their own licences.
- The owner can change this split at any time.

## Disclaimer

This is a learning atlas, not a certification. Prices, hardware figures and examples are illustrative, so re-check them before relying on them. Nothing here is legal advice on the EU AI Act or other compliance topics.
