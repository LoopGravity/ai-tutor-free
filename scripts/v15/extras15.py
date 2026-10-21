"""v15 extras: interview-prep intro, typical structure, project deep-dive template, untimed path and audit rows.
Source: diva (@divaagurlxw), X post https://x.com/divaagurlxw/status/2112462473412616559 (15 AI-engineer interview concepts)."""
SRC = "diva (@divaagurlxw), '15 AI engineer interview concepts' (X post, https://x.com/divaagurlxw/status/2112462473412616559)"
INTRO = ("Interview prep for AI engineer roles, in 17 modules. Modules 1–15 follow the 15 concepts in diva's (@divaagurlxw) post. "
         "The Atlas added module 16 (the coding round) and module 17 (the AI system design round). The post claims that most interviews "
         "are just these 15 concepts. That figure is not sourced, so treat the list as a useful checklist, not a guarantee. Each module links "
         "to the lessons that teach it and has practice questions from junior to senior. Each question has a 'strong answer covers' checklist "
         "and a common weak answer, and each module ends with a 2-minute whiteboard prompt. The questions are practice prompts written for "
         "the Atlas, not questions collected from real interviews.")
STRUCTURE = [
 ("Recruiter or hiring-manager screen", "Usually a short call about your background, motivation, the role and logistics. Have a 60-second summary of one project ready, with what you built, your role and a measurable result."),
 ("Coding round", "Often a data-structures problem, a practical build such as calling an LLM API with retries, streaming and validation, or both. You are judged on working code, how clearly you think aloud, and edge cases (module 16)."),
 ("ML and LLM fundamentals", "Conceptual questions on transformers, tokenization, RAG, fine-tuning, inference and evaluation, usually with follow-ups that probe trade-offs (modules 1–15)."),
 ("System design", "Design an AI system end to end: requirements, estimates, architecture, evaluation, failure modes and cost (module 17 and the System Design track)."),
 ("Behavioral and project deep-dive", "Walk through something you built in depth: decisions, alternatives, metrics, failures and what you would change (the template below)."),
]
STRUCTURE_NOTE = ("This is a typical shape, not a rule. Companies vary in the number of rounds, their order, and whether they use take-home tasks. "
                  "Ask your recruiter what each round covers.")
DEEPDIVE = dict(
 intro=("Pick one project you actually built, ideally a Tier 2 or Tier 3 project from the Project Ladder, and prepare to talk about it for 20 to 30 minutes. "
        "The project's 'done' criteria give you measurable results to quote, but only quote numbers you actually measured."),
 sections=[
  ("Context in 30 seconds", "The problem, who it was for, and why it mattered."),
  ("Your role", "What you personally did, as distinct from the team."),
  ("Architecture in 60 seconds", "Draw the components and the data flow. Be ready to zoom into any box."),
  ("Key decision and the alternative you rejected", "For example RAG vs fine-tuning, which model, framework vs custom loop. Explain why, with evidence."),
  ("How you measured quality", "Your eval set, metrics, baseline and result. Explain how you know it works."),
  ("A failure and how you debugged it", "One concrete incident or bug: the symptom, how you found the cause, the fix, and the test you added."),
  ("Cost, latency and scale", "Numbers you measured, and what would break at 10× the load."),
  ("What you would do differently", "An honest look back. Interviewers often probe this."),
 ],
 projects=["p-semsearch", "p-evals-ci", "p-docrag", "p-router", "p-obs", "p-guardrails", "p-streaming", "p-lora", "p-agentic-rag", "p-memory", "p-durable", "p-inference"],
)
PATH = dict(id="interview-diva", title="AI Engineer Interview Prep (diva's 15 concepts + coding + system design)", untimed=True, emoji="🎤",
 who=("An untimed path through the lessons behind the 17 interview-prep modules: diva's (@divaagurlxw) 15 concepts, plus a coding round and "
      "an AI system design round. Pair each step with that module's mock questions on the Interview Prep page. The post's claim that "
      "'90% of interviews' are these concepts is not sourced and is not repeated here."),
 steps=[["shared", "sc-llm", "Module 1: LLM mechanics"], ["ml", "m-transformer", "Module 1: attention, multi-head, positional encoding"],
        ["shared", "sc-found", "Module 1: from RNNs to transformers"], ["engineer", "e-tok", "Module 2: tokenization and embeddings"],
        ["engineer", "e-prompt", "Module 3: prompt and context engineering"], ["inference", "i-struct", "Module 3: structured output"],
        ["engineer", "e-rag", "Module 4: RAG"], ["data", "d-unstruct", "Module 4: chunking and ingestion"],
        ["engineer", "e-vector", "Module 5: vector search and HNSW"], ["sysdesign", "sd-searchidx", "Module 5: BM25 and hybrid search"],
        ["engineer", "e-tools", "Module 6: tool calling"], ["agentic", "g-mcp", "Module 6: MCP"],
        ["agentic", "g-mental", "Module 7: the agent loop"], ["agentic", "g-patterns", "Module 7: agentic patterns"],
        ["agentic", "g-harness", "Module 7: harnesses and coding agents"], ["agentic", "g-mem", "Module 8: memory"],
        ["agentic", "g-multi", "Module 8: multi-agent patterns"], ["engineer", "e-ft", "Module 9: fine-tuning, LoRA, QLoRA"],
        ["engineer", "e-post", "Module 10: RLHF and DPO"], ["engineer", "e-synth", "Module 10: distillation"],
        ["inference", "i-quant", "Module 11: quantization"], ["inference", "i-life", "Module 12: prefill and decode"],
        ["inference", "i-batch", "Module 12: batching and KV cache"], ["inference", "i-spec", "Module 12: speculative decoding"],
        ["engineer", "e-multi", "Module 12: routing"], ["engineer", "e-vision", "Module 13: VLMs and document AI"],
        ["trust", "t-evalfound", "Module 14: golden sets and metrics"], ["trust", "t-judge", "Module 14: LLM-as-judge"],
        ["shared", "sc-sec", "Module 15: prompt injection and controls"], ["trust", "t-agentops", "Module 15: tracing and SLOs"],
        ["engineer", "e-prod", "Module 15: production hardening"], ["backend", "b-dsa", "Module 16: DSA for the coding round"],
        ["backend", "b-resilience", "Module 16: retries and backoff"], ["sysdesign", "sd-ai-rag", "Module 17: RAG at scale"],
        ["sysdesign", "sd-interview", "Module 17: the system design interview method"]])
# Audit rows: (label, regex) checked against lesson content (not the interview page itself).
AUDIT = [
 ("Interview 1: next-token prediction & self-attention", r"next[- ]token|self-attention"), ("Interview 1: multi-head attention", r"multi-head"),
 ("Interview 1: positional encoding", r"positional (encoding|embedding)|rope\b"), ("Interview 1: why transformers replaced RNNs", r"\brnns?\b|recurrent"),
 ("Interview 2: tokenization (BPE) & embeddings", r"\bbpe\b|byte[- ]pair"), ("Interview 3: system prompts, few-shot, CoT", r"few-shot|chain[- ]of[- ]thought|system prompt"),
 ("Interview 3: structured outputs", r"structured output|json schema"), ("Interview 4: RAG chunking & context injection", r"chunk"),
 ("Interview 4: RAG vs fine-tuning for fresh data", r"rag (vs\.?|versus|or) fine-tun|fine-tun\w* (vs\.?|versus|or) rag|rag handles fresh facts|bakes in a snapshot|prompt and rag first"),
 ("Interview 5: hybrid search & reranking", r"hybrid|rerank"), ("Interview 5: HNSW", r"\bhnsw\b"),
 ("Interview 6: function/tool calling & MCP", r"tool call|function call|\bmcp\b"), ("Interview 7: plan-act-observe agent loop", r"agent loop|observe|\breact\b"),
 ("Interview 7: coding agents", r"coding agents?|claude code"), ("Interview 8: agent memory", r"memory"), ("Interview 8: multi-agent", r"multi-agent"),
 ("Interview 9: LoRA / QLoRA / PEFT", r"\blora\b|qlora|parameter-efficient"), ("Interview 10: RLHF & DPO", r"\brlhf\b|\bdpo\b"),
 ("Interview 10: knowledge distillation", r"distill"), ("Interview 11: INT8/INT4 quantization", r"\bint4\b|\bint8\b|quantiz"),
 ("Interview 11: pruning & sparsity", r"(weight|model|magnitude|structured|unstructured) pruning|pruning removes weights|structured sparsity|2:4 sparsity"),
 ("Interview 12: prefill/decode & KV cache", r"prefill|kv cache"), ("Interview 12: speculative decoding", r"speculative"),
 ("Interview 12: vLLM, batching & routing", r"\bvllm\b|continuous batching|routing"), ("Interview 13: multimodal / VLMs", r"\bvlms?\b|vision[- ]language|multimodal"),
 ("Interview 14: LLM-as-judge", r"llm-as-(a-)?judge|judge"), ("Interview 14: hallucination detection & regression after prompt change", r"hallucinat|regression"),
 ("Interview 15: guardrails & prompt injection", r"prompt injection|guardrail"), ("Interview 15: tracing & cost", r"tracing|cost"),
 ("Interview 16: coding round (DSA, streaming, retry/backoff, schema validation)", r"backoff|streaming|heap|pydantic"),
 ("Interview 17: AI system design round", r"system design|estimat")]
# Gap found while mapping: model pruning was only touched in passing (f-gpu mentions structured sparsity), so v15 adds one subtopic.
PRUNE_SUB = dict(subject="i-quant", topic="i-quant-w", sub=dict(id="i-quant-w-prune", title="Pruning and structured sparsity",
  text=("Pruning removes weights (unstructured) or whole heads, channels or layers (structured). Unstructured sparsity rarely speeds up "
        "dense GPU kernels. Fine-grained 2:4 structured sparsity is accelerated in hardware on some GPUs, such as NVIDIA's sparse tensor cores. "
        "Pruned models usually need fine-tuning to recover quality, so quantization is often the simpler first lever.")))
# Second gap: 'RAG vs fine-tuning for fresh data' was only a one-line takeaway in e-ft, so v15 adds a subtopic to e-rag.
RAGFT_SUB = dict(subject="e-rag", topic="e-rag-fail", sub=dict(id="e-rag-vs-ft", title="RAG vs fine-tuning for fresh data",
  text=("Fine-tuning bakes a snapshot of knowledge into the weights and is an unreliable way to add new facts. RAG picks up changes when "
        "you re-index, and it can cite sources and respect permissions. To prove the choice, build an eval set of questions about recently "
        "changed facts and compare accuracy, groundedness, cost and update latency. Fine-tuning can still help with format, tone or task "
        "behaviour on top of RAG.")))
SUBS = [PRUNE_SUB, RAGFT_SUB]
