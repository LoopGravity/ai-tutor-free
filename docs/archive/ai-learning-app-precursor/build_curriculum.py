#!/usr/bin/env python3
"""Generate deep expert AI learning curriculum (Oct 2026)."""
import json
from pathlib import Path

def S(id, title, why, resources, project, topics):
    return {
        "id": id,
        "title": title,
        "why": why,
        "resources": resources,
        "project": project,
        "topics": topics,
    }

def T(id, title, subtopics):
    return {"id": id, "title": title, "subtopics": [{"id": f"{id}-s{i+1}", "title": s} for i, s in enumerate(subtopics)]}

def L(id, name, subjects):
    return {"id": id, "name": name, "subjects": subjects}

# ---------------------------------------------------------------------------
# SHARED CORE
# ---------------------------------------------------------------------------
shared_core = {
    "title": "Shared Core (all tracks)",
    "blurb": "These foundations show up everywhere. Architects need them to design; engineers to ship; inference and infra people to optimize; agent builders to reason about failure modes. Do Level 1 of Shared Core before specializing hard.",
    "subjects": [
        S("sc-math", "Math & Probability You Actually Use",
          "You cannot debug loss curves, calibration, or sampling without this.",
          ["3Blue1Brown Essence of Linear Algebra", "Bishop Pattern Recognition and Machine Learning (selected chapters)", "Goodfellow Deep Learning Book Ch. 2–5"],
          "Derive cross-entropy and KL divergence by hand; simulate temperature / top-p sampling and plot entropy vs temperature.",
          [
            T("sc-math-la", "Linear Algebra", ["Vectors, matrices, norms", "Eigenvalues / SVD intuition", "Dot products as similarity", "Low-rank approximations"]),
            T("sc-math-prob", "Probability & Information", ["Bayes rule, conditioning", "Expectation / variance", "Entropy, cross-entropy, KL", "Maximum likelihood"]),
            T("sc-math-opt", "Optimization Basics", ["Gradients and chain rule", "SGD, Adam, AdamW", "Learning-rate schedules", "Overfitting vs underfitting"]),
          ]),
        S("sc-nn", "Neural Nets & Representation Learning",
          "Everything after this is a specialization of these ideas.",
          ["karpathy/nn-zero-to-hero", "Goodfellow Deep Learning", "PyTorch official tutorials"],
          "Train a small MLP and a CNN from scratch in PyTorch; ablate width, depth, and activation.",
          [
            T("sc-nn-basics", "Core Building Blocks", ["Layers, activations, loss", "Backprop intuition", "Regularization (dropout, weight decay)", "Batch / layer / RMSNorm"]),
            T("sc-nn-rep", "Representations", ["Embeddings", "Latent spaces", "Transfer learning", "Scaling laws intuition (Chinchilla / Kaplan)"]),
          ]),
        S("sc-llm", "LLM Mechanics (must-know)",
          "Shared vocabulary for every track: tokens in, logits out, everything in between.",
          ["Vaswani et al. Attention Is All You Need", "Hugging Face NLP Course", "karpathy/minbpe and nanoGPT"],
          "Implement BPE tokenization and a tiny GPT (nanoGPT-style) that trains on a small corpus.",
          [
            T("sc-llm-tok", "Tokenization", ["BPE / WordPiece / Unigram", "Special tokens, chat templates", "Tokenizer fertility and multilingual cost", "Detokenization pitfalls"]),
            T("sc-llm-attn", "Attention & Transformers", ["QKV self-attention", "Multi-head, GQA, MQA, MLA", "Positional encodings (RoPE, ALiBi)", "FFN / MoE layers", "Causal masking and KV cache"]),
            T("sc-llm-gen", "Generation & Decoding", ["Greedy, temperature, top-k, top-p", "Beam search (when it hurts)", "Stop sequences & structured decode", "Logprobs and entropy"]),
          ]),
        S("sc-eval", "Evaluation Literacy",
          "If you cannot measure it, you cannot improve or sell it.",
          ["HELM / Hugging Face Open LLM Leaderboard docs", "Anthropic / OpenAI eval cookbooks", "Ragas for RAG eval"],
          "Build a 50-item golden set for a domain task; score with exact match + LLM-as-judge; measure inter-rater agreement.",
          [
            T("sc-eval-types", "What to Measure", ["Capability vs safety vs cost", "Process vs outcome metrics", "Online vs offline eval", "Contamination and leakage"]),
            T("sc-eval-prac", "Practice", ["Golden sets and rubrics", "LLM-as-judge pitfalls", "Regression gates in CI", "A/B and shadow traffic"]),
          ]),
        S("sc-sec", "AI Security & Trust Basics",
          "Agents with tools are attack surfaces. Every track hits this.",
          ["OWASP Top 10 for LLM Applications", "NIST AI Risk Management Framework", "Google Secure AI Framework (SAIF) overview"],
          "Red-team a toy RAG chatbot for prompt injection and tool-abuse; document findings and mitigations.",
          [
            T("sc-sec-threats", "Threat Model", ["Prompt injection (direct/indirect)", "Data / model poisoning", "Supply chain (models, MCP servers, plugins)", "Secrets in context and logs"]),
            T("sc-sec-controls", "Controls", ["Least-privilege tools", "Sandboxing & egress allowlists", "Output validation", "Human approval gates"]),
          ]),
    ],
}

# ---------------------------------------------------------------------------
# TRACK 1: AI ARCHITECT
# ---------------------------------------------------------------------------
architect = {
    "id": "architect",
    "name": "AI Architect",
    "role": "Owns the system shape: requirements → reference architecture → build/buy → governance → cost and risk. Day to day: stakeholder interviews, ADRs, vendor bake-offs, security reviews, capacity/cost models, and unblocking engineers. Differs from AI Engineer (who ships the app) and Infra (who runs the GPUs): you decide what gets built and why it will still work in a year.",
    "levels": [
        L("a-l1", "L1 Foundations", [
            S("a-sys", "Systems Thinking for AI Products",
              "AI is a subsystem with probabilistic behavior; architecture must absorb that.",
              ["Designing Data-Intensive Applications (Kleppmann)", "Google SRE Book (selected)", "Microsoft Azure Architecture Center — AI"],
              "Write an ADR for a customer-support AI: workflow vs agent, retrieval vs fine-tune, and rollback plan.",
              [
                T("a-sys-req", "Requirements & Constraints", ["Functional vs non-functional", "Latency / accuracy / cost SLOs", "Data residency and tenancy", "Human-in-the-loop requirements"]),
                T("a-sys-decomp", "Decomposition", ["Bounded contexts for AI features", "Sync vs async paths", "Failure domains", "Strangler patterns around legacy"]),
              ]),
            S("a-mlsys", "ML System Lifecycle",
              "Know the full path from data to production so you do not design dead ends.",
              ["Hidden Technical Debt in Machine Learning Systems (Sculley et al.)", "Google MLOps whitepaper", "Chip Huyen Designing Machine Learning Systems"],
              "Map a current or past project onto the ML lifecycle and list every place drift or debt can hide.",
              [
                T("a-mlsys-pipe", "Pipeline Stages", ["Data → train → eval → serve → monitor", "Offline vs online features", "Feedback loops", "Shadow / canary / blue-green for models"]),
                T("a-mlsys-debt", "Debt & Drift", ["Data drift / concept drift", "Prompt/config drift", "Glue-code and pipeline jungles", "Ownership of model vs product metrics"]),
              ]),
        ]),
        L("a-l2", "L2 Practitioner", [
            S("a-ref", "Reference Architectures",
              "Reuse proven shapes; do not invent a snowflake per client.",
              ["AWS Well-Architected Machine Learning Lens", "Azure AI Landing Zone", "GCP Vertex AI architecture docs"],
              "Produce a one-page reference architecture for a multi-tenant RAG SaaS with auth, quotas, and audit.",
              [
                T("a-ref-patterns", "Common Patterns", ["Request/response LLM API", "RAG + citation", "Batch scoring / ETL enrichment", "Event-driven agent workers", "Human review queues"]),
                T("a-ref-layers", "Layering", ["Edge / API / orchestration / model / data", "Control plane vs data plane", "Multi-region and failover", "Shared services (auth, billing, observability)"]),
              ]),
            S("a-bb", "Build vs Buy vs Host",
              "Wrong call here burns months of runway.",
              ["OpenAI / Anthropic / Google enterprise docs", "vLLM / Hugging Face TGI docs (self-host)", "Gartner/Forrester AI platform summaries (public abstracts)"],
              "Build a scored decision matrix for a mid-market client: Bedrock vs Azure AI Foundry vs self-hosted vLLM on GPU cloud.",
              [
                T("a-bb-dims", "Decision Dimensions", ["Capability ceiling", "Latency & region", "Data control / sovereignty", "Unit economics", "Lock-in and exit"]),
                T("a-bb-options", "Options Landscape", ["Frontier APIs", "Cloud managed (Bedrock, Azure AI Foundry, Vertex)", "Open-weight self-host", "Hybrid routing (cheap model + escalate)"]),
              ]),
            S("a-data", "Enterprise Data for AI",
              "Most AI projects fail on data access, quality, and rights — not models.",
              ["Databricks Lakehouse AI docs", "Microsoft Fabric / Purview overview", "Data Mesh (Dehghani) concepts"],
              "Design a data contract + retrieval slice for one enterprise domain (e.g. policies) including PII handling.",
              [
                T("a-data-plat", "Platform Pieces", ["Lakehouse / warehouse", "Vector + keyword indexes", "Feature / embedding stores", "Catalog, lineage, quality"]),
                T("a-data-gov", "Rights & Quality", ["Licensing and training rights", "PII / PHI / secrets scanning", "Freshness SLAs", "Chunking & metadata standards"]),
              ]),
        ]),
        L("a-l3", "L3 Advanced", [
            S("a-secarch", "Security & Threat Modeling for AI",
              "Architects own the threat model before engineers write the loop.",
              ["OWASP Top 10 for LLM Applications", "MITRE ATLAS", "NIST AI RMF"],
              "Run a STRIDE-style threat model on an agent with MCP tools that can read email and write tickets.",
              [
                T("a-secarch-tm", "Threat Modeling", ["Assets: models, data, tools, keys", "Indirect prompt injection paths", "Confused deputy / tool abuse", "Model extraction & membership inference"]),
                T("a-secarch-ctrl", "Architectural Controls", ["Network isolation & sandboxes", "Tool allowlists / approval gates", "Secrets vaulting", "Immutable audit logs"]),
              ]),
            S("a-gov", "Governance, Risk & Compliance",
              "Enterprise deals die on GRC, not demos.",
              ["EU AI Act official text / summaries", "NIST AI RMF 1.0", "ISO/IEC 42001 overview"],
              "Classify a proposed AI system under EU AI Act risk tiers and draft a conformity checklist.",
              [
                T("a-gov-fw", "Frameworks", ["EU AI Act risk tiers", "NIST AI RMF functions", "ISO 42001 AIMS", "Sector rules (HIPAA, SOC2, FedRAMP)"]),
                T("a-gov-ops", "Operating Model", ["Model cards & system cards", "DPIA / AI impact assessments", "Human oversight roles", "Incident response for AI failures"]),
              ]),
            S("a-cost", "Cost Modeling & FinOps for AI",
              "Unit economics decide whether the architecture is viable.",
              ["Cloud provider pricing calculators", "Anthropic/OpenAI pricing pages", "FinOps Foundation AI cost guidance (public)"],
              "Build a spreadsheet: tokens in/out, cache hit rate, tool calls, GPU-hour alternative; find break-even vs API.",
              [
                T("a-cost-units", "Unit Economics", ["$/1M tokens in vs out", "Cache / prefix savings", "GPU-hour TCO", "Egress and storage"]),
                T("a-cost-ctrl", "Controls", ["Quotas & budgets per tenant", "Model routing tiers", "Batch vs realtime", "Chargeback / showback"]),
              ]),
        ]),
        L("a-l4", "L4 Expert", [
            S("a-scale", "Multi-Region, Multi-Tenant, High Availability",
              "Production AI must survive AZ loss and noisy neighbors.",
              ["AWS / Azure / GCP HA architecture guides", "Google SRE Book — Managing Load", "Kubernetes multi-cluster patterns"],
              "Design active-active inference for two regions with sticky sessions for KV-prefix affinity and a failover runbook.",
              [
                T("a-scale-ten", "Tenancy", ["Noisy-neighbor isolation", "Per-tenant keys & quotas", "Data partitioning", "Fairness in queues"]),
                T("a-scale-ha", "HA & DR", ["RPO/RTO for model + index", "Model artifact replication", "Traffic shifting", "Degraded modes (smaller model)"]),
              ]),
            S("a-plat", "Internal AI Platforms",
              "Scale the company by productizing AI plumbing once.",
              ["Spotify Backstage + AI portal patterns", "Netflix / Uber ML platform talks (public)", "Internal developer platform literature"],
              "Sketch an internal AI platform: prompt registry, eval harness, model gateway, cost dashboard, self-serve RAG.",
              [
                T("a-plat-cap", "Platform Capabilities", ["Model gateway & routing", "Prompt/version registry", "Shared eval service", "Sandbox tool runtime"]),
                T("a-plat-dx", "Developer Experience", ["Golden paths / templates", "Guardrail defaults", "Observability out of the box", "Chargeback clarity"]),
              ]),
        ]),
        L("a-l5", "L5 Frontier", [
            S("a-sov", "Sovereign & Regulated AI Architectures",
              "Governments and banks will pay for designs that keep weights and data in-boundary.",
              ["EU AI Act + data residency guidance", "Confidential computing (NVIDIA CC / TEEs) docs", "Air-gapped MLOps patterns"],
              "Design an air-gapped inference + RAG stack for a regulated client including update/patch channel.",
              [
                T("a-sov-ctrl", "Control Requirements", ["In-boundary weights & logs", "Confidential GPUs / TEEs", "Offline eval & red-team", "Signed model supply chain"]),
                T("a-sov-ops", "Operations", ["Sneakernet / signed updates", "Break-glass access", "Local embedding + search", "Evidence packs for auditors"]),
              ]),
            S("a-org", "Org Design & Transformation",
              "Architecture without operating model fails at handoff.",
              ["Team Topologies (Skelton/Pais)", "Google re:Work / DORA summaries", "Enterprise AI CoE playbooks (public)"],
              "Propose a CoE + federated squad model for a 2,000-person company adopting agents.",
              [
                T("a-org-model", "Operating Models", ["CoE vs federated vs hub-spoke", "Platform vs product teams", "RACI for model incidents", "Skills matrix for hiring"]),
                T("a-org-change", "Change Management", ["Pilot → scale criteria", "Shadow IT risk", "Vendor sprawl control", "Executive metrics that matter"]),
              ]),
        ]),
    ],
}

# ---------------------------------------------------------------------------
# TRACK 2: AI ENGINEER
# ---------------------------------------------------------------------------
engineer = {
    "id": "engineer",
    "name": "AI Engineer",
    "role": "Ships AI-powered products on top of models: prompts, tools, RAG, evals, APIs, and production hardening. Day to day: build features, write golden sets, debug traces, cut latency/cost, and own the app loop. Differs from Architect (system shape / GRC) and Inference Engineer (kernels / serving engines): you own the application that calls the model.",
    "levels": [
        L("e-l1", "L1 Foundations", [
            S("e-api", "LLM Application Fundamentals",
              "Every product starts as messages, tokens, and a reliable client.",
              ["OpenAI API reference", "Anthropic API docs", "FastAPI documentation"],
              "Build a FastAPI service with streaming chat, retries, timeouts, token accounting, and structured JSON mode.",
              [
                T("e-api-client", "API Client Craft", ["Chat vs completions vs responses APIs", "Streaming SSE", "Idempotency & retries", "Timeouts and cancellation"]),
                T("e-api-msg", "Message Design", ["System / user / assistant / tool roles", "Chat templates", "Few-shot packing", "Context budgets"]),
              ]),
            S("e-prompt", "Prompt & Context Engineering",
              "Most quality gains before fine-tuning live here.",
              ["OpenAI Prompt Engineering Guide", "Anthropic Prompt Engineering Overview", "Lee et al. / popular context-engineering writeups (2025–26)"],
              "Take a flaky prompt; add schema, examples, and failure modes; measure accuracy on a 30-case set before/after.",
              [
                T("e-prompt-tech", "Techniques", ["Instructions + constraints", "Chain-of-thought vs no-CoT", "Self-consistency", "Structured output / JSON schema", "Delimiter & role hygiene"]),
                T("e-prompt-ctx", "Context Engineering", ["What belongs in system vs retrieved", "Ordering and recency bias", "Compaction / summarization", "Lost-in-the-middle"]),
              ]),
        ]),
        L("e-l2", "L2 Practitioner", [
            S("e-tools", "Tool Calling & Structured I/O",
              "Tools turn chat into software; schemas keep it sane.",
              ["OpenAI function calling docs", "JSON Schema spec", "Instructor / Pydantic validation patterns"],
              "Implement 5 tools with strict schemas, server-side validation, and safe error messages back to the model.",
              [
                T("e-tools-design", "Tool Design", ["Task-oriented vs CRUD tools", "Descriptions the model can use", "Argument schemas", "Idempotent side effects"]),
                T("e-tools-loop", "Tool Loop", ["Parallel tool calls", "Error repair turns", "Max iterations", "Human confirmation hooks"]),
              ]),
            S("e-rag", "RAG Systems",
              "Retrieval is the default enterprise grounding path.",
              ["Lewis et al. Retrieval-Augmented Generation", "LlamaIndex / LangChain RAG docs", "Ragas documentation"],
              "Ship a hybrid (BM25+vector) RAG with citations, refusal when unsupported, and a Ragas-style eval report.",
              [
                T("e-rag-index", "Indexing", ["Chunking strategies", "Embeddings choice", "Metadata filters", "Hybrid BM25 + dense", "Re-ranking"]),
                T("e-rag-query", "Query Path", ["Query rewrite / HyDE", "Multi-hop retrieval", "Citation grounding", "Refusal & coverage"]),
                T("e-rag-fail", "Failure Modes", ["Wrong chunk / split fact", "Stale index", "Prompt injection via docs", "Over-retrieval noise"]),
              ]),
            S("e-eval", "Product Evals & Quality Loops",
              "Ship with a gate, not a vibe check.",
              ["Braintrust / Promptfoo docs", "OpenAI Evals", "Anthropic eval guidance"],
              "Put evals in CI: 40 golden cases, fail the PR if score drops >3% or cost/latency regresses.",
              [
                T("e-eval-suite", "Suite Design", ["Capability / safety / style slices", "Golden + adversarial sets", "Process metrics (tool choice)", "Cost & latency budgets"]),
                T("e-eval-ops", "Ops", ["Versioned prompts in evals", "LLM-judge calibration", "Production sampling & labeling", "Regression dashboards"]),
              ]),
        ]),
        L("e-l3", "L3 Advanced", [
            S("e-agents", "Application-Level Agents",
              "When the next step depends on the last result — and only then.",
              ["LangGraph documentation", "Anthropic Building Effective Agents", "OpenAI Agents SDK docs"],
              "Replace a brittle multi-prompt chain with a single agent that has tools + stop conditions; compare eval scores and cost.",
              [
                T("e-agents-when", "When to Agent", ["Workflow vs agent decision tree", "State machines first", "Single agent before swarm", "Escalation to humans"]),
                T("e-agents-impl", "Implementation", ["Plan–Act–Observe loops", "Memory scratchpads", "Subagents / delegation", "Deterministic wrappers"]),
              ]),
            S("e-prod", "Production Hardening",
              "Demos are not products.",
              ["Twelve-Factor App", "OpenTelemetry docs", "OWASP LLM Top 10"],
              "Add tracing (prompt, tools, tokens), rate limits, spend caps, and a kill switch to your FastAPI LLM app.",
              [
                T("e-prod-rel", "Reliability", ["Timeouts / circuit breakers", "Fallback models", "Queueing & backpressure", "Idempotent writes"]),
                T("e-prod-obs", "Observability", ["Structured traces", "Token & $ metrics", "Quality sampling", "Alerting on eval drift"]),
                T("e-prod-sec", "App Security", ["AuthN/Z on tools", "Output filters", "PII redaction in logs", "Dependency pinning"]),
              ]),
            S("e-ft", "Fine-Tuning & Adaptation (App Side)",
              "Fine-tune when prompting and retrieval hit a ceiling — not before.",
              ["Hugging Face PEFT / LoRA docs", "OpenAI fine-tuning guide", "Direct Preference Optimization (Rafailov et al.)"],
              "Collect 500 curated examples; LoRA-tune a small open model; compare to prompt+RAG on the same eval set.",
              [
                T("e-ft-when", "Decision", ["Prompt/RAG ceiling tests", "Style / format / domain gaps", "Data volume & quality bar", "Catastrophic forgetting risk"]),
                T("e-ft-how", "Methods", ["SFT", "LoRA / QLoRA", "DPO / preference data", "Eval before merge"]),
              ]),
        ]),
        L("e-l4", "L4 Expert", [
            S("e-multi", "Multi-Model Routing & Ensembles",
              "Route cheap → expensive; specialize models by task.",
              ["RouteLLM paper / docs", "Cloud model router patterns", "Speculative cascades literature"],
              "Build a router: classify query difficulty, send easy to small model, hard to frontier; measure $ and quality.",
              [
                T("e-multi-route", "Routing", ["Heuristic vs learned routers", "Confidence / entropy signals", "Cascade and deferral", "A/B assignment"]),
                T("e-multi-ens", "Ensembles", ["Best-of-N", "Verifier models", "Debate / critique patterns", "Cost caps"]),
              ]),
            S("e-datafly", "Data Flywheels",
              "Production traffic is your best training and eval source — if you instrument it.",
              ["Chip Huyen — data-centric AI talks", "RLHF data pipeline overviews", "Label studio / Argilla docs"],
              "Instrument thumbs-up/down + tool-success; weekly export a curated fine-tune and eval delta set.",
              [
                T("e-datafly-cap", "Capture", ["Consent & redaction", "Session replay traces", "Failure mining", "Active learning queues"]),
                T("e-datafly-use", "Use", ["Eval expansion", "SFT / preference pairs", "Reward model signals", "Prompt regression cases"]),
              ]),
        ]),
        L("e-l5", "L5 Frontier", [
            S("e-post", "Post-Training Awareness for App Engineers",
              "You will collaborate with research engineers; speak their language.",
              ["InstructGPT paper", "DPO paper", "TRL documentation", "OpenEnv / Harbor (if using harness RL)"],
              "Read a GRPO/DPO training report; write a one-pager on what product signal would improve the reward.",
              [
                T("e-post-methods", "Methods Map", ["SFT → preference → RL", "RLHF / RLAIF", "DPO / ORPO / KTO", "GRPO & env-based RL"]),
                T("e-post-prod", "Product Implications", ["Harness overfitting", "Reward hacking", "Eval contamination", "When to ask for a train run"]),
              ]),
            S("e-edge", "On-Device & Edge AI Apps",
              "Mobile and desktop local models change latency, privacy, and UX.",
              ["llama.cpp README", "MLX / ExecuTorch docs", "Apple / Android on-device AI guides"],
              "Ship a local RAG demo with llama.cpp or MLX; compare quality/latency to a cloud API on 20 queries.",
              [
                T("e-edge-stack", "Stack", ["GGUF / quantized runtimes", "NPU / GPU / CPU backends", "Memory budgets", "Hybrid local+cloud"]),
                T("e-edge-ux", "UX Constraints", ["Cold start", "Partial offline", "Model update channels", "Privacy UX copy"]),
              ]),
        ]),
    ],
}

# ---------------------------------------------------------------------------
# TRACK 3: AI INFERENCE ENGINEER
# ---------------------------------------------------------------------------
inference = {
    "id": "inference",
    "name": "AI Inference Engineer",
    "role": "Owns tokens-out-per-second, latency SLOs, and $ per million tokens on GPUs. Day to day: benchmark engines, tune KV cache and batching, implement speculative decoding / P-D disagg, profile CUDA, and chase p99. Differs from Infra (clusters, K8s, networking) and AI Engineer (app logic): you live inside the serving engine and the model graph.",
    "levels": [
        L("i-l1", "L1 Foundations", [
            S("i-lifecycle", "Inference Request Lifecycle",
              "You cannot optimize what you cannot name: tokenize → prefill → decode → detokenize.",
              ["vLLM documentation — architecture", "Efficient Memory Management for LLM Serving (PagedAttention paper)", "NVIDIA inference performance guides"],
              "Instrument a local vLLM server: log TTFT, ITL, tokens/s, and KV cache utilization for 3 prompt lengths.",
              [
                T("i-life-stages", "Stages", ["Tokenize / chat template", "Prefill (compute-bound)", "Decode (memory-bound)", "Detokenize & tool parse", "Streaming vs buffered"]),
                T("i-life-metrics", "Metrics", ["TTFT / TBT / ITL", "Tokens/s per GPU", "Goodput vs throughput", "KV cache hit rate", "Queue time"]),
              ]),
            S("i-engines", "Serving Engines Landscape",
              "Pick the engine for the workload, not the blog benchmark.",
              ["vLLM docs", "SGLang docs", "NVIDIA TensorRT-LLM docs", "Hugging Face TGI / llama.cpp"],
              "Run the same 7B model on vLLM and llama.cpp; compare setup time, throughput, and features you need.",
              [
                T("i-eng-open", "Open Engines", ["vLLM (PagedAttention, broad HW)", "SGLang (RadixAttention, structured out)", "TGI", "llama.cpp / Ollama (edge/CPU)"]),
                T("i-eng-nv", "NVIDIA Stack", ["TensorRT-LLM", "Triton Inference Server", "Dynamo / disagg components", "NIM microservices"]),
              ]),
        ]),
        L("i-l2", "L2 Practitioner", [
            S("i-batch", "Batching, Scheduling & KV Cache",
              "Continuous batching + paged KV is the difference between toy and production.",
              ["PagedAttention paper (Kwon et al.)", "vLLM scheduler docs", "Orca continuous batching paper"],
              "Saturate a GPU with continuous batching; ablate max_num_seqs and max_model_len; plot throughput vs latency.",
              [
                T("i-batch-types", "Batching", ["Static vs continuous / in-flight", "Chunked prefill", "Preemption & priorities", "Fairness policies"]),
                T("i-kv", "KV Cache", ["PagedAttention blocks", "Prefix / automatic prefix caching", "RadixAttention trees", "Cache eviction & fragmentation", "Quantized KV (FP8/INT8)"]),
              ]),
            S("i-quant", "Quantization for Serving",
              "Bits are memory; memory is batch size; batch size is $.",
              ["GPTQ paper", "AWQ paper", "bitsandbytes / AutoGPTQ / compressed-tensors docs", "FP8 / NVFP4 guides"],
              "Serve a 70B-class model in AWQ or FP8; measure quality on a 50-prompt eval vs BF16 (or API baseline).",
              [
                T("i-quant-w", "Weight Quant", ["INT8 / INT4 / GPTQ / AWQ / GGUF", "FP8 training vs inference", "Calibration sets", "Accuracy recovery"]),
                T("i-quant-act", "Activation & KV", ["SmoothQuant ideas", "KV FP8", "Outlier channels", "When quality collapses"]),
              ]),
            S("i-spec", "Speculative Decoding & Fast Decode",
              "Decode is memory-bound; speculation buys wall-clock when batch is small.",
              ["Leviathan et al. Speculative Decoding", "EAGLE / Medusa papers", "vLLM / SGLang speculative docs"],
              "Enable EAGLE or draft-model speculation on vLLM; measure speedup at batch 1, 8, 32.",
              [
                T("i-spec-methods", "Methods", ["Draft model", "EAGLE / Medusa heads", "N-gram / prompt lookup", "MTP (multi-token prediction)", "Tree verification"]),
                T("i-spec-limits", "Limits", ["Acceptance rate drivers", "Batch-size collapse of gains", "Verifier cost", "Quality parity checks"]),
              ]),
        ]),
        L("i-l3", "L3 Advanced", [
            S("i-pd", "Prefill/Decode Disaggregation",
              "Long prompts stall decodes; split the stages when traffic justifies it.",
              ["DistServe / Splitwise papers", "vLLM disaggregated serving guide (2026)", "NVIDIA Dynamo Planner materials"],
              "Deploy a minimal P/D split (or simulate with two vLLM instances + KV transfer); compare TTFT and TBT under long-ISL load.",
              [
                T("i-pd-why", "Motivation", ["ISL vs OSL asymmetry", "Piggyback interference", "SLA-aware rate matching", "When co-location wins"]),
                T("i-pd-impl", "Implementation", ["KV transfer (NIXL etc.)", "Proxy orchestration", "Bidirectional KV for multi-turn", "Capacity planning prefill vs decode GPUs"]),
              ]),
            S("i-dist", "Distributed Inference Parallelism",
              "Models larger than one GPU need a parallelism plan.",
              ["Megatron-LM parallelism docs", "vLLM distributed docs", "Expert parallelism / DeepSeek MoE serving notes"],
              "Serve a model with TP=2 and TP=4; explain bandwidth bottlenecks and when PP or EP helps.",
              [
                T("i-dist-types", "Parallelism Types", ["Tensor parallel", "Pipeline parallel", "Expert parallel (MoE)", "Sequence / context parallel", "Combined strategies"]),
                T("i-dist-comm", "Communication", ["NCCL collectives", "NVLink / NVSwitch", "InfiniBand / RoCE", "Overlap compute/comm"]),
              ]),
            S("i-struct", "Structured Output & Constrained Decode",
              "JSON mode is a serving feature with real perf tradeoffs.",
              ["Outlines documentation", "SGLang compressed FSM", "Guidance / XGrammar materials"],
              "Benchmark unconstrained vs grammar-constrained JSON generation on the same schema; measure tokens/s and validity.",
              [
                T("i-struct-tech", "Techniques", ["FSM / grammar masking", "Token healing", "Partial JSON repair", "Tool-call parsers"]),
                T("i-struct-ops", "Ops", ["Grammar compile cost", "Cache interactions", "Failure modes", "Client schema versioning"]),
              ]),
        ]),
        L("i-l4", "L4 Expert", [
            S("i-kernel", "GPU Kernels & Attention Impls",
              "At the frontier you read profiles and sometimes write Triton.",
              ["FlashAttention / FlashAttention-2/3 papers", "Triton tutorials", "CUDA C++ Programming Guide (selected)"],
              "Profile attention with Nsight; write a simple Triton fused kernel (e.g. elementwise or softmax) and compare to PyTorch.",
              [
                T("i-kernel-attn", "Attention Kernels", ["FlashAttention IO awareness", "GQA/MQA kernel paths", "Paged attention kernels", "MLA / DeepSeek attention variants"]),
                T("i-kernel-tool", "Tooling", ["Nsight Systems / Compute", "Triton language", "CUDA graphs", "torch.compile / Inductor"]),
              ]),
            S("i-slo", "Capacity Planning & SLO Engineering",
              "Inference is an SRE problem with GPUs.",
              ["Google SRE Book — Utilization", "NVIDIA Dynamo / capacity blogs", "Queueing theory primers (Littles law)"],
              "Given a latency SLO and traffic trace, size GPU count for vLLM with headroom; write a runbook for overload.",
              [
                T("i-slo-plan", "Planning", ["Load shapes (ISL/OSL)", "Concurrency vs batch", "Autoscale signals", "Warm pools & cold start"]),
                T("i-slo-deg", "Degradation", ["Admission control", "Shed non-critical", "Fallback model", "Priority lanes"]),
              ]),
        ]),
        L("i-l5", "L5 Frontier", [
            S("i-hw", "Next-Gen Hardware & Disagg Systems",
              "GB200/NVL72-class systems and CPU offload change the design space.",
              ["NVIDIA Blackwell / GB200 architecture whitepapers", "InferenceX / Dynamo ecosystem docs", "CXL / memory expansion primers"],
              "Write a design brief: when to use NVLink-heavy boxes vs many smaller GPUs for your traffic mix.",
              [
                T("i-hw-plat", "Platforms", ["Blackwell / GB200 NVL72", "AMD MI300 / ROCm stack", "CPU+GPU hybrid", "Inferentia / Trainium / TPU serve paths"]),
                T("i-hw-mem", "Memory Systems", ["HBM capacity/bandwidth", "KV offload to CPU/NVMe", "CXL pools", "Multi-host KV stores"]),
              ]),
            S("i-research", "Inference Research Watchlist",
              "Stay literate on papers that will be in engines next year.",
              ["MLSys / NeurIPS systems tracks", "vLLM / SGLang roadmaps", "SpecDecode-Bench style studies"],
              "Pick one 2026 MLSys inference paper; reproduce a figure or re-implement the core idea in a toy server.",
              [
                T("i-res-topics", "Active Topics", ["Better speculation", "Learned schedulers", "Cross-request KV memory", "Energy-aware serving", "MoE expert placement"]),
              ]),
        ]),
    ],
}

# ---------------------------------------------------------------------------
# TRACK 4: AI INFRASTRUCTURE
# ---------------------------------------------------------------------------
infra = {
    "id": "infra",
    "name": "AI Infrastructure",
    "role": "Owns the GPU platform: clusters, scheduling, storage, networking, observability, and cloud accounts that make training and inference possible. Day to day: Kubernetes device plugins, multi-instance GPUs, NCCL debugging, storage throughput, cost dashboards, and on-call. Differs from Inference Engineer (engine internals) and Architect (solution design): you keep the metal and control plane healthy.",
    "levels": [
        L("f-l1", "L1 Foundations", [
            S("f-gpu", "GPU Architecture Literacy",
              "You schedule and debug devices you must understand.",
              ["NVIDIA CUDA C++ Programming Guide (architecture chapters)", "NVIDIA GPU data center architecture briefs", "AMD ROCm overview"],
              "On a cloud GPU: collect nvidia-smi metrics under idle, prefill-heavy, and decode-heavy loads; explain the differences.",
              [
                T("f-gpu-hw", "Hardware", ["SMs, HBM, L2", "FP16/BF16/FP8/Tensor Cores", "MIG / MPS", "Power & thermal limits"]),
                T("f-gpu-sw", "Software Stack", ["CUDA / ROCm drivers", "cuDNN / NCCL", "Container toolkits (nvidia-container-toolkit)", "Multi-GPU visibility"]),
              ]),
            S("f-k8s", "Kubernetes for Accelerators",
              "Most modern AI platforms are K8s with device plugins.",
              ["Kubernetes docs — Device Plugins", "NVIDIA GPU Operator docs", "Kubeflow / Flyte overviews"],
              "Stand up a kind/minikube or cloud K8s node with GPU operator; schedule a simple CUDA job with resource requests.",
              [
                T("f-k8s-dev", "Device Integration", ["Device plugins", "GPU Operator", "Resource quotas", "Node affinity / taints"]),
                T("f-k8s-work", "Workloads", ["Deployments vs Jobs vs Ray", "Init containers for model pull", "EmptyDir vs PVC for weights", "Pod security for devices"]),
              ]),
        ]),
        L("f-l2", "L2 Practitioner", [
            S("f-sched", "Schedulers & Orchestrators",
              "GPUs are scarce; scheduling policy is product policy.",
              ["Slurm documentation", "Kueue docs", "Ray documentation", "Volcano / Yunikorn overviews"],
              "Compare Kueue vs Ray Jobs for a burst of inference replicas; document queueing and fairness behavior.",
              [
                T("f-sched-batch", "Batch / Train", ["Slurm partitions & GRES", "Gang scheduling", "Preemption", "Reservation & backfill"]),
                T("f-sched-svc", "Serving", ["HPA on custom metrics (tokens/s, queue)", "Kueue for AI jobs", "Ray Serve / KubeRay", "Binpacking GPUs"]),
              ]),
            S("f-store", "Storage for Models & Data",
              "Checkpoint and weight distribution dominate start time.",
              ["AWS / GCP / Azure high-perf storage guides", "JuiceFS / Alluxio / LakeFS docs", "OCI / Harbor registries"],
              "Benchmark model cold-start: pull 70B weights from object storage vs warm node cache; optimize with a cache layer.",
              [
                T("f-store-types", "Systems", ["Object stores", "Parallel file systems (Lustre/GPFS)", "Local NVMe scratch", "Model registries"]),
                T("f-store-pat", "Patterns", ["Immutable versioned artifacts", "P2P / lazy pull (Dragonball etc.)", "Dataset streaming", "Backup/DR of indexes"]),
              ]),
            S("f-net", "High-Performance Networking",
              "Distributed train/infer dies on bad fabric.",
              ["NCCL documentation", "InfiniBand / RoCE primers", "NVIDIA networking for AI briefs"],
              "Run NCCL tests (all-reduce bandwidth) on a multi-GPU node or cluster; interpret busbw vs algorithm bw.",
              [
                T("f-net-fab", "Fabrics", ["NVLink / NVSwitch", "PCIe topology", "InfiniBand", "RoCE & congestion", "Ethernet AI NICs"]),
                T("f-net-lib", "Libraries & Ops", ["NCCL env knobs", "GPUDirect RDMA", "Topology aware placement", "Packet loss symptoms"]),
              ]),
        ]),
        L("f-l3", "L3 Advanced", [
            S("f-obs", "Observability & SRE for AI",
              "GPUs need different dashboards than web CPUs.",
              ["OpenTelemetry docs", "Prometheus / Grafana", "NVIDIA DCGM exporter", "Google SRE Workbook"],
              "Build a Grafana board: GPU util, HBM, SM clocks, TTFT, queue depth, $ per 1M tokens.",
              [
                T("f-obs-met", "Metrics", ["DCGM fields", "Engine-level (vLLM) metrics", "SLIs for AI APIs", "Carbon / power if available"]),
                T("f-obs-ops", "Operations", ["On-call runbooks", "Error budgets for AI SLOs", "Incident archetypes (NCCL hang, OOM, thrash)", "Postmortems"]),
              ]),
            S("f-secinfra", "Infra Security & Isolation",
              "Multi-tenant GPUs are a hard isolation problem.",
              ["CIS Kubernetes Benchmark", "NVIDIA Confidential Computing docs", "Cloud IAM best practices"],
              "Design tenant isolation for a shared GPU cluster: network policies, secrets, MIG vs separate nodes.",
              [
                T("f-secinfra-iso", "Isolation", ["Namespace / project isolation", "MIG partitions", "Sandbox runtimes for agents", "Egress controls"]),
                T("f-secinfra-sup", "Supply Chain", ["Signed images & SBOMs", "Model artifact provenance", "Admission controllers", "Secret management"]),
              ]),
            S("f-cloud", "Cloud AI Platforms & Accounts",
              "Most clients live on hyperscalers; know the primitives.",
              ["AWS Bedrock + SageMaker docs", "Azure AI Foundry / ML docs", "GCP Vertex AI docs"],
              "Provision a minimal private inference endpoint on one cloud with VPC, logging, and quota alerts.",
              [
                T("f-cloud-svc", "Managed Services", ["Bedrock / Azure OpenAI / Vertex", "Managed K8s GPU node pools", "Spot / preemptible GPUs", "Marketplace model catalogs"]),
                T("f-cloud-ops", "Cloud Ops", ["Quotas & capacity reservations", "Private Link / PSC", "Cross-account roles", "Cost anomaly detection"]),
              ]),
        ]),
        L("f-l4", "L4 Expert", [
            S("f-traininfra", "Training Infrastructure at Scale",
              "Even if you serve more than train, clients will ask.",
              ["Megatron-LM / DeepSpeed docs", "PyTorch FSDP docs", "Slurm-at-scale war stories (public)"] ,
              "Write a runbook for a 8–64 GPU SFT job: data staging, checkpointing, failure restart, and NCCL debug.",
              [
                T("f-train-soft", "Software", ["FSDP / ZeRO", "Megatron TP/PP", "Checkpoint formats", "Mixed precision & loss spikes"]),
                T("f-train-ops", "Ops", ["Elastic jobs", "Preemption handling", "Cluster topology mapping", "Multi-tenant fairshare"]),
              ]),
            S("f-mlops", "MLOps / LLMOps Platforms",
              "Glue that makes experiments reproducible.",
              ["MLflow docs", "Weights & Biases docs", "Kubeflow Pipelines / Metaflow"],
              "Stand up experiment tracking + model registry for LoRA runs; promote a model to a staging endpoint via CI.",
              [
                T("f-mlops-exp", "Experimentation", ["Run tracking", "Dataset versioning", "Prompt/version lineage", "Reproducible environments"]),
                T("f-mlops-cd", "Delivery", ["Model CI/CD", "Canary & shadow", "Feature flags for prompts", "Rollback"]),
              ]),
        ]),
        L("f-l5", "L5 Frontier", [
            S("f-edgeinfra", "Edge, Sovereign & Air-Gapped Infra",
              "Not everything can call a public API.",
              ["Air-gapped Kubernetes patterns", "Confidential computing guides", "OEM appliance architectures"],
              "Design BOM + update pipeline for an on-prem 4–8 GPU inference appliance with signed updates.",
              [
                T("f-edge-des", "Design", ["Appliance vs cluster", "Offline registries", "Local DNS / PKI", "Hardware root of trust"]),
                T("f-edge-ops", "Ops", ["Remote attestation", "Break-glass", "Telemetry without data exfil", "Field replaceable units"]),
              ]),
            S("f-finops", "Platform FinOps & Capacity Markets",
              "GPU scarcity is a market; treat it like one.",
              ["FinOps Foundation materials", "Cloud reserved / Savings Plan docs", "GPU marketplace primers (CoreWeave etc.)"],
              "Build a quarterly capacity plan: reserved vs on-demand vs spot mix for steady + burst inference.",
              [
                T("f-finops-buy", "Buying", ["Reservations / committed use", "Spot interruptibility", "Secondary GPU clouds", "Depreciation of owned hardware"]),
                T("f-finops-alloc", "Allocation", ["Showback by team/model", "Idle GPU killers", "Binpack vs spread", "Carbon-aware shifting"]),
              ]),
        ]),
    ],
}

# ---------------------------------------------------------------------------
# TRACK 5: AGENTIC AI
# ---------------------------------------------------------------------------
agentic = {
    "id": "agentic",
    "name": "Agentic AI",
    "role": "Owns the harness: the loop, tools, memory, permissions, and stop conditions that turn a model into a worker. Day to day: design tool APIs, harden sandboxes, write process+outcome evals, debug runaway loops, and integrate MCP. Differs from AI Engineer (broader product) by specializing in long-horizon tool-using systems; differs from Architect by implementing the control plane, not only specifying it.",
    "levels": [
        L("g-l1", "L1 Foundations", [
            S("g-mental", "Agent Mental Model",
              "An agent is a bounded loop around a model — not magic autonomy.",
              ["Anthropic Building Effective Agents", "Letta / MemGPT papers (memory)", "Cognitive architectures primers"],
              "Implement a 40-line agent loop (model → tool → observe) with max_steps and a hard timeout; log every turn.",
              [
                T("g-mental-loop", "The Loop", ["Perceive → reason → act → observe", "State vs transcript", "Stop conditions", "Budgets: steps, tokens, $"]),
                T("g-mental-when", "Scope Discipline", ["Workflow first", "Single tool-user next", "Multi-agent last", "Human checkpoints"]),
              ]),
            S("g-tools", "Tools as the API Surface",
              "Tool design quality dominates agent IQ.",
              ["MCP specification", "OpenAI tools docs", "Twelve-factor agents ideas (public essays)"],
              "Rewrite a messy 15-endpoint toolset into 5 task-oriented tools; A/B tool-selection accuracy.",
              [
                T("g-tools-des", "Design", ["Task-oriented tools", "Strict schemas", "Side-effect classification (read/write/irreversible)", "Error contracts"]),
                T("g-tools-disc", "Discovery", ["Tool descriptions", "Dynamic toolsets", "Capability tokens", "Versioning & deprecation"]),
              ]),
        ]),
        L("g-l2", "L2 Practitioner", [
            S("g-harness", "Harness Engineering",
              "Same weights, different harness → different competence.",
              ["Claude Code / Codex / OpenCode architecture notes (public)", "LangGraph docs", "Agent harness control-plane essays (2026)"],
              "Build a harness with: schema validation, retries, context compaction, loop limit, and full trace export.",
              [
                T("g-harness-ctrl", "Control Plane", ["Loop driver", "Middleware (validate, redact, approve)", "Compaction strategies", "Checkpoint / resume"]),
                T("g-harness-rel", "Reliability", ["Timeouts per tool", "Idempotency keys", "Crash recovery", "Deterministic replays"]),
              ]),
            S("g-mem", "Memory Systems",
              "Long tasks need more than the context window.",
              ["MemGPT / Letta docs", "Vector + summary memory patterns", "Zep / similar memory service docs"],
              "Add working memory + episodic store to your agent; measure task success on a 20-step workflow.",
              [
                T("g-mem-types", "Types", ["Working (in-context)", "Episodic / trajectory", "Semantic (vector)", "Procedural (skills/tools)"]),
                T("g-mem-ops", "Operations", ["Write policies", "Summarization loss", "Retrieval noise", "Privacy of memories"]),
              ]),
            S("g-mcp", "MCP & Tool Protocols",
              "Standardize how agents reach enterprise systems.",
              ["Model Context Protocol spec (2026 revision)", "MCP security gateway patterns (InfoQ etc.)", "A2A protocol overviews"],
              "Expose one internal API as an MCP server with OAuth; connect two different hosts to it.",
              [
                T("g-mcp-arch", "Architecture", ["Host / client / server", "Resources, tools, prompts", "Transports", "Stateless remote servers"]),
                T("g-mcp-sec", "Security", ["OAuth & scoped tokens", "Manifest pinning", "Egress allowlists", "Gateway policy enforcement"]),
              ]),
        ]),
        L("g-l3", "L3 Advanced", [
            S("g-multi", "Multi-Agent Patterns",
              "Add agents only for isolation, parallelism, or adversarial review.",
              ["AutoGen / Semantic Kernel docs", "CrewAI / LangGraph multi-agent guides", "Google A2A materials"],
              "Implement supervisor–worker on a research task; compare to a single agent on cost, latency, and error rate.",
              [
                T("g-multi-topo", "Topologies", ["Supervisor–worker", "Pipeline specialists", "Debate / critic", "Market / auction (rare)"]),
                T("g-multi-coord", "Coordination", ["Shared state via tools/MCP", "A2A delegation", "Handoff protocols", "Failure containment"]),
              ]),
            S("g-secure", "Agent Security & Sandboxing",
              "A tool-calling agent is a remote code execution product.",
              ["OWASP LLM Top 10", "MCP defense-in-depth articles", "gVisor / Firecracker / E2B docs"],
              "Run the agent’s code tools inside a disposable sandbox with network allowlist; prove a blocked exfil attempt.",
              [
                T("g-secure-iso", "Isolation", ["OS sandboxes", "MicroVMs", "Browser isolation", "Filesystem ephemeral roots"]),
                T("g-secure-pol", "Policy", ["Human approval for writes", "Rate & spend limits", "Sensitive-action classifiers", "Indirect injection defenses"]),
              ]),
            S("g-eval", "Evaluating Agents",
              "Unit-test the loop, not only the final string.",
              ["AgentBench / SWE-bench style harnesses", "Trajectory eval practices", "Ragas + process metrics"],
              "Build an eval with outcome grade + tool-trace checks (correct tool, args, no forbidden calls).",
              [
                T("g-eval-what", "What to Score", ["Task success", "Trajectory efficiency", "Policy violations", "Calibration / abstention"]),
                T("g-eval-how", "How", ["Deterministic graders", "LLM judges on rubrics", "Held-out environments", "Continuous eval in prod"]),
              ]),
        ]),
        L("g-l4", "L4 Expert", [
            S("g-long", "Long-Horizon & Computer-Use Agents",
              "Hours-long work needs persistence, UI grounding, and recovery.",
              ["SWE-agent / OpenHands papers", "Computer-use / browser agent reports", "Anthropic computer use docs"],
              "Build a coding agent on a repo task with tests as grader; add resume-from-checkpoint after kill -9.",
              [
                T("g-long-state", "State", ["Workspace snapshots", "Diff-based memory", "Subtask graphs", "Time travel / replay"]),
                T("g-long-ui", "Computer Use", ["DOM vs screenshot grounding", "Action spaces", "Verification via tests", "Safe browse policies"]),
              ]),
            S("g-train", "Training Agents in Real Harnesses",
              "When prompting fails, train inside the tools you ship.",
              ["TRL GRPO docs", "OpenEnv / Harbor materials", "Multi-harness RL writeups (HF 2026)"],
              "Run a toy GRPO loop on a tiny env (or read+reproduce metrics from a public harness-RL report).",
              [
                T("g-train-trace", "Traces", ["Token ids + logprobs", "Loss masks", "Harness rewrite pitfalls", "Reward design & hacking"]),
                T("g-train-gen", "Generalization", ["Single vs multi-harness", "Env diversity", "Entropy collapse", "Distillation vs RL"]),
              ]),
        ]),
        L("g-l5", "L5 Frontier", [
            S("g-org", "Agentic Organizations & Autonomy Levels",
              "Enterprise adoption is an autonomy dial, not a binary.",
              ["SAE-style autonomy level adaptations for AI", "Human-on-the-loop literature", "Enterprise agent CoE playbooks"],
              "Define L0–L5 autonomy for a finance back-office process; map controls required at each level.",
              [
                T("g-org-levels", "Autonomy Levels", ["Suggest only", "Draft + human send", "Scoped auto", "Supervised multi-agent", "Lights-out with audit"]),
                T("g-org-risk", "Risk Ops", ["Kill switches", "Blast-radius limits", "Simulation before prod", "Insurance & liability notes"]),
              ]),
            S("g-ecosystem", "Protocol & Ecosystem Watch",
              "MCP, A2A, and skill marketplaces are moving targets — track them.",
              ["MCP roadmap / spec changelog", "A2A / ACP / ANP primers", "Agent skill marketplace patterns"],
              "Write a quarterly brief for Sapient Edge: protocol changes, security incidents, and buy/build advice.",
              [
                T("g-eco-std", "Standards", ["MCP evolution", "A2A interop", "Skill / plugin packaging", "Evaluation standards"]),
                T("g-eco-mkt", "Market", ["Host apps (IDEs, OS agents)", "Managed agent platforms", "Vertical agents", "Compliance overhang"]),
              ]),
        ]),
    ],
}

curriculum = {
    "meta": {
        "title": "Sapient Edge — AI Deep Learning Atlas",
        "subtitle": "0→100 expert paths for Architect · Engineer · Inference · Infrastructure · Agentic",
        "audience": "dfrak8 — working engineer, Sapient Edge LLC, Detroit; foundations→frontier, no absolute beginner fluff",
        "as_of": "2026-10",
        "version": "1.0.0",
        "instructions": "Start Shared Core L1, then pick a primary track. Check off subtopics as you go. Progress saves in this browser.",
    },
    "shared_core": shared_core,
    "tracks": [architect, engineer, inference, infra, agentic],
}

out = Path("/workspace/ai-learning-app/curriculum.json")
out.write_text(json.dumps(curriculum, indent=2), encoding="utf-8")
print("Wrote", out, "bytes", out.stat().st_size)

# counts
for t in curriculum["tracks"]:
    subs = sum(len(l["subjects"]) for l in t["levels"])
    tops = sum(len(s["topics"]) for l in t["levels"] for s in l["subjects"])
    subs_t = sum(len(tp["subtopics"]) for l in t["levels"] for s in l["subjects"] for tp in s["topics"])
    print(f"{t['id']}: levels={len(t['levels'])} subjects={subs} topics={tops} subtopics={subs_t}")
sc = curriculum["shared_core"]
print("shared subjects", len(sc["subjects"]))
