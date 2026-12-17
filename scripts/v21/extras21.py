"""v21 extras: final QA corrections, gap-audit build items, reel courses. Checked 16 Dec 2026 (America/Detroit)."""
from common21 import R

CHECKED_ON = "2026-12-16"
LEVELS = [
 ("agentic", "g-l8", "L8 Planning, Coordination and Agent Frameworks, Hands-On", ["g-tot", "g-blackboard", "g-terminal", "g-genui", "g-pydanticai", "g-maf"]),
 ("ml", "m-l6", "L6 RL Beyond Tables: Approximation, DQN and Bandits", ["m-rlapprox", "m-bandits"]),
 ("engineer", "e-l7", "L7 Advantages, Process Rewards, Distillation and Search", ["e-gae", "e-prm", "e-distill"]),
 ("sysdesign", "sd-l7", "L7 Foundations Revisited: Tenancy, MapReduce and Transport", ["sd-tenancy", "sd-mapreduce", "sd-tcpudp"]),
 ("data", "d-l6", "L6 Reliable Tables and Pipelines", ["d-lakehouse", "d-pipeline"]),
]
NEW_IDS = [i for lv in LEVELS for i in lv[4 - 1]]

RELATED = {
 "g-tot": ["g-patterns", "g-reflect", "e-reasoning", "g-blackboard", "e-distill", "g-harness"],
 "g-blackboard": ["g-multi", "g-a2a", "g-consensus", "g-tot", "g-maf", "e-multi"],
 "g-terminal": ["g-harness", "g-secure", "g-guard", "g-repomap", "g-stop", "g-pydanticai"],
 "g-genui": ["g-tools", "g-mcp", "g-secure", "e-tools", "g-terminal", "g-pydanticai"],
 "g-pydanticai": ["g-frameworks", "g-tools", "g-eval", "e-tools", "g-maf", "g-genui"],
 "g-maf": ["g-frameworks", "g-multi", "g-resume", "g-blackboard", "g-pydanticai", "d-pipeline"],
 "m-rlapprox": ["m-rltd", "m-rlmdp", "m-pytorch", "m-bandits", "e-gae", "g-rlenv"],
 "m-bandits": ["m-rlmdp", "m-eval", "m-rlapprox", "e-distill", "e-eval", "m-math"],
 "e-gae": ["m-rlpg", "e-rlhf", "e-grpo", "m-rlapprox", "e-prm", "e-post"],
 "e-prm": ["e-reasoning", "e-rlhf", "e-grpo", "g-rlhack", "e-gae", "e-eval"],
 "e-distill": ["e-ft", "e-post", "e-reasoning", "m-bandits", "g-tot", "e-prm"],
 "sd-tenancy": ["sd-ratelimit", "b-postgres", "d-perm", "g-secure", "sd-partition", "sd-availability"],
 "sd-mapreduce": ["sd-partition", "sd-log", "sd-searchidx", "d-found", "d-pipeline", "sd-replication"],
 "sd-tcpudp": ["sd-realtime", "sd-lb", "sd-edge", "e-voice", "sd-chat", "sd-estimate"],
 "d-lakehouse": ["d-found", "d-model", "d-catalog", "d-cdc", "d-pipeline", "sd-txn"],
 "d-pipeline": ["d-quality", "d-cdc", "d-found", "d-lakehouse", "b-webhooks", "sd-mapreduce"],
}
REVERSE = {}
for new, olds in RELATED.items():
    for o in olds:
        if o not in RELATED: REVERSE.setdefault(o, []).append(new)

IR_DOI = R("Introduction to Information Retrieval (Manning, Raghavan and Schütze), Cambridge University Press DOI", "https://doi.org/10.1017/CBO9780511809071", "book", "intermediate",
           "Publisher record for the same textbook, added in v21 as a fallback because the free online edition at nlp.stanford.edu could not be reached from either of our two networks on 16 Dec 2026; it is not confirmed dead.")
SRC_ATTACH = {"sd-searchidx": [IR_DOI], "sd-websearch": [IR_DOI]}
# Moved page: the old vLLM benchmarks URL now serves the general contributing page (checked on two networks, 16 Dec 2026).
URL_FIX = {("f-econ", "https://docs.vllm.ai/en/latest/contributing/benchmarks.html"): R("vLLM Benchmark CLI documentation", "https://docs.vllm.ai/en/latest/benchmarking/cli/", "docs", "reference",
           "vLLM's benchmark CLI page: vllm bench serve and the throughput and latency benchmarks, with sample output reporting time to first token (TTFT), time per output token (TPOT) and throughput. Replaces a moved URL.")}

# Third-party requirements shown above lesson code (only lessons whose code imports non-stdlib modules).
PIP = {"torch": "torch", "numpy": "numpy", "pydantic_ai": "pydantic-ai-slim", "agent_framework": "agent-framework-core", "yaml": "pyyaml", "sklearn": "scikit-learn", "pandas": "pandas",
       "transformers": "transformers", "datasets": "datasets", "fastapi": "fastapi", "pydantic": "pydantic", "requests": "requests", "httpx": "httpx", "openai": "openai", "anthropic": "anthropic",
       "tiktoken": "tiktoken", "mcp": "mcp", "redis": "redis", "psycopg": "psycopg", "sqlalchemy": "sqlalchemy", "scipy": "scipy", "matplotlib": "matplotlib", "langgraph": "langgraph", "pyarrow": "pyarrow", "playwright": "playwright"}
VERIFIED_WITH = {"m-transformer": "verified on 16 Dec 2026 with CPU torch 2.14.1", "g-pydanticai": "verified on 16 Dec 2026 with pydantic-ai-slim 2.82.0, no API key needed",
                 "g-maf": "verified on 16 Dec 2026 with agent-framework-core 1.28.0, no API key needed"}

COURSES = [  # from the user-sent Facebook reel (AT-5, /workspace/fbreel/resources.json); every URL rechecked 16 Dec 2026
 dict(topic="Python & foundations", title="Learn Python (Scrimba)", provider="Scrimba", url="https://scrimba.com/t/t0python", level="intro",
      why="Interactive beginner Python course where you edit the code inside the screencast; free to finish (Scrimba Pro is optional). Recommended in a reel the owner sent as a first step.", lessons=["b-python"]),
 dict(topic="Python & foundations", title="AI Python for Beginners", provider="DeepLearning.AI (Andrew Ng)", url="https://www.deeplearning.ai/courses/ai-python-for-beginners", level="intro",
      why="Python basics taught through small AI tasks, with an AI chatbot as a coding helper; free to enrol, certificate and some graded work need a paid plan.", lessons=["b-python", "e-api"]),
 dict(topic="LLMs & generative AI", title="Generative AI for Software Development", provider="DeepLearning.AI (Laurence Moroney)", url="https://www.deeplearning.ai/specializations/generative-ai-for-software-development", level="intermediate",
      why="A specialization on pair-coding with LLMs: prompting for code, testing, debugging, documentation and design; useful context before the terminal-agent lesson.", lessons=["g-terminal", "e-prompt"]),
 dict(topic="RAG & agents", title="Learn RAG From Scratch (freeCodeCamp, by a LangChain engineer)", provider="freeCodeCamp.org", url="https://www.youtube.com/watch?v=sVcwVQRHIc8", level="intermediate",
      why="A long free video course that builds retrieval-augmented generation step by step: indexing, retrieval, query translation, routing and re-ranking. Title and channel confirmed through YouTube's oEmbed endpoint.", lessons=["e-rag", "sd-ai-rag"]),
 dict(topic="RAG & agents", title="LangChain Chat with Your Data", provider="DeepLearning.AI (Harrison Chase)", url="https://www.deeplearning.ai/courses/langchain-chat-with-your-data", level="intro",
      why="Short course on loading documents, splitting, embeddings, vector stores, retrieval and question answering over your own data with LangChain; free to enrol.", lessons=["e-rag", "e-vector"]),
 dict(topic="RAG & agents", title="Building and Evaluating Advanced RAG", provider="DeepLearning.AI (Jerry Liu, Anupam Datta)", url="https://www.deeplearning.ai/courses/building-evaluating-advanced-rag", level="intermediate",
      why="Sentence-window and auto-merging retrieval plus a RAG evaluation triad (context relevance, groundedness, answer relevance); free to enrol.", lessons=["e-rag", "e-eval"]),
 dict(topic="RAG & agents", title="What are AI Agents? (IBM Technology)", provider="IBM Technology (YouTube)", url="https://www.youtube.com/watch?v=F8NKVhkZZWI", level="intro",
      why="A short explainer on compound AI systems and agents that reason, act and use tools; good for non-specialists. Title and channel confirmed through YouTube's oEmbed endpoint.", lessons=["g-mental"]),
 dict(topic="RAG & agents", title="Multi AI Agent Systems: When One AI Brain Isn't Enough (IBM Technology)", provider="IBM Technology (YouTube)", url="https://www.youtube.com/watch?v=kYkZI3oj2W4", level="intro",
      why="A short explainer on when to split work across several agents and how they coordinate; pair it with the blackboard and orchestrator-worker lesson. Confirmed through YouTube's oEmbed endpoint.", lessons=["g-multi", "g-blackboard"]),
 dict(topic="RAG & agents", title="Evaluating AI Agents", provider="DeepLearning.AI (John Gilhuly, Aman Khan; with Arize AI)", url="https://www.deeplearning.ai/courses/evaluating-ai-agents", level="intermediate",
      why="Tracing an agent, evaluating router, tool and trajectory steps, and running structured experiments; free to enrol, the accomplishment needs a paid plan.", lessons=["g-eval", "t-traj"]),
 dict(topic="MLOps", title="Evaluating and Debugging Generative AI", provider="DeepLearning.AI (Carey Phelps; with Weights & Biases)", url="https://www.deeplearning.ai/courses/evaluating-debugging-generative-ai", level="intermediate",
      why="Experiment tracking, tracing and evaluation of generative models with Weights & Biases; free to enrol.", lessons=["e-llmops", "e-eval"]),
 dict(topic="MLOps", title="LLMOps (study only: built on Google Cloud)", provider="DeepLearning.AI (Erwin Huizenga)", url="https://www.deeplearning.ai/courses/llmops", level="intermediate",
      why="Study only: an LLM tuning pipeline with data preparation, versioning and deployment, practised with BigQuery, Kubeflow Pipelines and Google Cloud. Read it for the pipeline shape; do the exercises with non-Google tools.", lessons=["e-llmops"]),
 dict(topic="Start here (no code)", title="The Complete AI Engineer Roadmap for 2026 (Bashi Smith)", provider="Bashi Smith (YouTube)", url="https://www.youtube.com/watch?v=ZSOecQCdea4", level="intro",
      why="A creator's 30-minute roadmap video that the reel summarised; it links the courses above. Treat it as one person's opinion and note that the channel also promotes a paid community.", lessons=["g-mental"]),
]
LIB_SOURCE_NOTE = ("v21 added 12 free courses from the user-sent Facebook reel (AT-5). Left out: the 'Blog Platform' tutorial (YouTube reports it unavailable), the paid skool.com community and the shared Google Drive and Docs files (promotional, and Google-hosted). "
                   "Karpathy's Intro to LLMs and the Hugging Face LLM and Agents courses were already in the Atlas.")

GLOSSARY = [
 ("Tree of Thoughts (ToT)", "A prompting and search method where a model proposes several partial solutions ('thoughts'), evaluates them, and explores the promising ones with breadth-first or depth-first search, backtracking when a branch fails."),
 ("Replanning", "Revising an agent's plan after an observation shows the current plan cannot work, instead of retrying the same failing step."),
 ("Blackboard architecture", "A coordination pattern where agents read from and write to a shared workspace and a controller decides which agent acts next, instead of every agent messaging every other."),
 ("Orchestrator-worker pattern", "A lead agent plans a task, spawns worker agents for subtasks, and combines their results."),
 ("Permission rule (terminal agent)", "A rule that allows, asks about or denies a tool call such as a shell command; in Claude Code deny rules are checked first, then ask, then allow."),
 ("PreToolUse hook", "A script that a terminal agent runs before a tool call, receiving the call as JSON, which can block or allow it."),
 ("Generative UI", "An interface where the model's tool calls choose which registered component to render, with the tool result as the component's data."),
 ("Executor and edge (workflow graph)", "In graph workflows such as Microsoft Agent Framework's, an executor is a step that handles a typed message and an edge, possibly conditional, routes its output to the next step."),
 ("Deadly triad", "Function approximation, bootstrapping and off-policy training; together they can make value-based RL diverge (Sutton and Barto, section 11.3)."),
 ("Experience replay", "Storing past transitions and training on random minibatches from them, which breaks the correlation between consecutive samples."),
 ("Target network", "A copy of the Q-network whose weights are updated only periodically and used to compute bootstrap targets, keeping them stable."),
 ("Multi-armed bandit", "A repeated choice among options with unknown random rewards, where you must balance trying options and using the best one found."),
 ("Regret", "The reward lost compared with always choosing the best option; bandit algorithms are compared by how slowly regret grows."),
 ("Upper confidence bound (UCB)", "A bandit rule that picks the option with the highest average plus an uncertainty bonus that shrinks as the option is tried more."),
 ("Generalized advantage estimation (GAE)", "An advantage estimate that sums future TD residuals weighted by (gamma lambda)^l; lambda trades bias from the critic against variance."),
 ("Process reward model (PRM)", "A reward model trained to score each step of a solution, not only its final answer."),
 ("Monte Carlo tree search (MCTS)", "A search method that repeatedly selects a path with a bandit rule such as UCT, expands a node, simulates an outcome and backs up the result."),
 ("Silo, pool and bridge", "Multi-tenant models: silo gives tenants dedicated resources, pool shares them, bridge mixes the two across services."),
 ("Row-level security (RLS)", "A database feature that applies a policy to every query on a table so each user or tenant sees only permitted rows."),
 ("Noisy neighbour", "A tenant whose load degrades the service for other tenants sharing the same resources."),
 ("Shuffle (MapReduce)", "The step that groups intermediate key-value pairs by key and sends each key to one reducer."),
 ("Message framing", "Marking where each message starts and ends on a byte stream such as TCP, for example with a length prefix."),
 ("Table snapshot", "In table formats such as Iceberg and Delta Lake, the complete list of data files that make up a table at one commit; old snapshots enable time travel."),
 ("Idempotent task", "A task that gives the same result whether it runs once or several times, for example by upserting by key or overwriting one partition."),
]
PATH = dict(id="agents-on-solid-data", title="Agents on solid data: planning, frameworks, tenancy and pipelines", untimed=True, emoji="\U0001F9F1",
 who=("Untimed path for engineers who build agents for real customers. It starts with how agents plan and coordinate, works hands-on through a terminal agent, generative UI, Pydantic AI and Microsoft Agent Framework, "
      "then covers what the agent stands on: tenant isolation, reliable tables and idempotent pipelines. All lessons were added in v21; move on when you can run each lesson's code and pass its quiz."),
 steps=[("g-patterns", "Start: agent patterns"), ("g-tot", "Search over thoughts and replanning"), ("g-blackboard", "Coordinate several agents"), ("g-terminal", "Terminal agents: permissions and hooks"),
        ("g-genui", "Generative UI"), ("g-pydanticai", "Typed agents and offline tests"), ("g-maf", "Graph workflows and checkpoints"), ("sd-tenancy", "Tenant isolation and noisy neighbours"),
        ("d-lakehouse", "Reliable tables"), ("d-pipeline", "Idempotent pipelines and contracts"), ("g-eval", "Finish: evaluate the agent")])

# Orphan lessons from the v21 content validator: give each two same-level neighbours (both directions).
ORPHAN_LINKS = {
 "a-mlsys": ["a-plat", "a-privacy"], "a-privacy": ["a-mlsys", "t-fleet"], "a-plat": ["a-mlsys", "f-finops"], "a-cards": ["a-privacy", "a-org"], "a-org": ["g-org", "a-cards"],
 "e-edge": ["e-voice", "i-hw"], "e-genmedia": ["e-multimodal-app", "e-vision"], "i-lora-serve": ["e-ft", "i-research"], "i-hw": ["i-research", "f-edgeinfra"], "i-research": ["i-hw", "i-lora-serve"],
 "f-sched": ["f-traininfra", "f-store"], "f-store": ["f-sched", "d-lakehouse"], "f-procure": ["f-finops", "f-energy"], "f-secinfra": ["f-sched", "sd-tenancy"], "f-energy": ["f-procure", "f-edgeinfra"],
 "f-traininfra": ["f-sched", "f-store"], "f-edgeinfra": ["e-edge", "f-energy"], "f-finops": ["f-procure", "a-plat"], "g-org": ["a-org", "g-multi"],
}
EOF_MARK = True
# Duplicate quiz question across two lessons (validator warning); reword the chat-system one.
QTEXT_FIX = {("sd-chat", "How does a reconnecting client avoid missing messages?"): "In the chat system design, how does a client that reconnects after a network drop catch up on the messages it missed?"}
# Stale code: Playwright removed page.accessibility (use locator.aria_snapshot, added in v1.49), and example.com's link now reads "Learn more". Verified 16 Dec 2026 with Playwright 1.66.0.
CODE_FIX = {"g-browser": [("    snapshot = page.accessibility.snapshot()        # compact tree to feed the model\n", "    snapshot = page.locator(\"body\").aria_snapshot()   # compact ARIA tree to feed the model (Playwright 1.49+)\n"),
                          ('page.get_by_role("link", name="More information").click()', 'page.get_by_role("link", name="Learn more").click()')]}
