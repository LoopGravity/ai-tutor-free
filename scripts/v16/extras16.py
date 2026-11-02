"""v16 extras: the 'Research Frontier' track, #/research page content, path, reverse cross-links and coverage-audit rows for DAIR.AI's
'Top AI Papers of the Week (Oct 26 - Nov 1, 2026)'. Every lesson here was verified against the paper itself (scripts/v16/verify_papers.py)."""
SRC = ("DAIR.AI, 'Top AI Papers of the Week (Oct 26 - Nov 1, 2026)' (https://x.com/dair_ai/status/2116949404934406295), "
       "re-verified against each paper's arXiv abstract page and full text")
TRACK = dict(id="research", name="Research Frontier", icon="research",
  role="Active research, not established practice. Ten recent arXiv papers from DAIR.AI's weekly roundup (Oct 26 to Nov 1 2026), each turned into a lesson whose numbers were checked against the paper itself: verification in agent harnesses, decision reuse, scoped agent memory, model handoff, pretraining backdoors, visual steering, retrieval by navigation, decision models versus rerankers, one-loss training, and a study-only embedding report.")
ORDER = ["rf-verify", "rf-harnessmm", "rf-emma", "rf-baton", "rf-backdoor", "rf-heart", "rf-decisionrag", "rf-sysone", "rf-unified", "rf-embgemma"]
LEVELS = [("rf-l1", "L1 DAIR.AI roundup, Oct 26 to Nov 1 2026", ORDER)]
# lessons linked to each other (both ways are added by the build)
INTERNAL = {"rf-verify": ["rf-baton", "rf-harnessmm"], "rf-harnessmm": ["rf-baton"], "rf-emma": ["rf-harnessmm"], "rf-backdoor": ["rf-heart"],
            "rf-decisionrag": ["rf-sysone"], "rf-unified": ["rf-backdoor"], "rf-embgemma": ["rf-sysone"]}
INTRO = ("Everything in this section is ACTIVE RESEARCH, not established practice. These are recent arXiv preprints (v1 dates 23 to 29 October 2026). "
         "Most have not been independently replicated, most were run on a handful of models, and several of the headline numbers come from the authors' own benchmarks. "
         "Each lesson separates what the paper established, what it claimed, and what is opinion, gives the exact numbers with a link to the section they came from, and ends with a paper-club question to apply the idea to a real system. "
         "Nothing here is a recommendation to change production practice on the strength of one preprint.")
HOW = [
 ("Read the claim, then the setup", "Before looking at any chart, write down what the paper says it shows, then find what was actually run: which models, how many tasks, how many seeds, and which baselines. A claim with three seeds and one model family is a hint, not a law."),
 ("Check who ran the baselines", "Authors usually tune their own method harder than they tune the competitors. Look for baselines run by someone else, or at least with the same budget, and notice when the comparison is against a weak or outdated one."),
 ("Ask whether the number would change with another seed or sample", "Look for sample sizes, confidence intervals, significance tests and the number of runs. Differences of a point or two on a few dozen tasks are often noise. Single-seed runs and non-monotone trends deserve a shrug."),
 ("Separate cost from quality", "A method that is 3 points better and 10 times more expensive is a different result from one that is 3 points better at the same price. Check that costs include the work of building, tuning and running the method, not just the final calls."),
 ("Watch for transfer claims", "Results on one model family do not automatically hold for another, and results on small models do not automatically hold at scale. Papers often say so in the limitations; read that section early."),
 ("Distinguish self-reported from independent results", "A vendor's chart about its own model, or an author's benchmark built for their own method, is a claim. Independent replications and third-party benchmarks carry more weight."),
 ("Read the numbers, not the adjectives", "Words such as 'stellar', 'frontier' or 'significant' are the authors' framing. Find the table, check the columns and the rows, and compare with the strongest baseline in the same table."),
 ("Mind the version", "An arXiv preprint can change between versions. Cite the version you read, and re-check numbers if the paper is revised. Peer review, where it exists, comes later."),
]
OPEN_Q = ["What would change my mind about this result?", "What is the smallest experiment I can run, offline, that tests the idea on my own system?", "Which part of this is established, which is claimed, and which is only the authors' or my opinion?"]
# an existing lesson to read before each paper in the path
BASE = {"rf-verify": ("t-evalfound", "Baseline: golden sets and metrics"), "rf-harnessmm": ("g-harness", "Baseline: what a harness does"),
        "rf-emma": ("g-mem", "Baseline: agent memory"), "rf-baton": ("e-multi", "Baseline: routing and cascades"),
        "rf-backdoor": ("sc-sec", "Baseline: prompt injection and controls"), "rf-heart": ("e-multimodal-app", "Baseline: multimodal apps"),
        "rf-decisionrag": ("e-rag", "Baseline: RAG"), "rf-sysone": ("e-vector", "Baseline: vector search and reranking"),
        "rf-unified": ("e-post", "Baseline: post-training"), "rf-embgemma": ("e-tok", "Baseline: tokens and embeddings")}
PATH_LABELS = {"rf-verify": "Paper 1: Verification in Agent Harnesses", "rf-harnessmm": "Paper 2: HarnessMM", "rf-emma": "Paper 3: EMMA", "rf-baton": "Paper 4: AgentBaton",
               "rf-backdoor": "Paper 5: Agentic Backdoors", "rf-heart": "Paper 6: A Heart Means Recursion", "rf-decisionrag": "Paper 7: DecisionRAG",
               "rf-sysone": "Paper 8: System One Rerankers", "rf-unified": "Paper 9: Unified Training", "rf-embgemma": "Paper 10 (study only): EmbeddingGemma 2"}
PATH = dict(id="research-dair-oct26", title="Research Frontier (DAIR.AI Oct 26 – Nov 1 2026)", untimed=True, emoji="🔬",
  who=("An untimed reading path through ten recent papers from DAIR.AI's weekly roundup. Each paper is preceded by the established lesson it builds on, then the Research Frontier lesson, with exact numbers checked against the paper. "
       "This is active research, not established practice. Lesson 10 (EmbeddingGemma 2) is study only: nothing in it runs a Google model."))
GLOSSARY = []
# coverage-audit rows (label, regex) for the DAIR.AI roundup
AUDIT = [
 ("DAIR.AI 1: verification in agent harnesses (completion gates, reminders, independent critic)", r"completion gate|independent (critic|review)|verification in agent harnesses"),
 ("DAIR.AI 2: HarnessMM (guarded decision reuse, token cost)", r"harnessmm|decision reuse|guarded reuse"),
 ("DAIR.AI 3: EMMA (scoped, guarded episodic memory)", r"emma|episodic memory"),
 ("DAIR.AI 4: AgentBaton (one-time handoff capable to cheaper model)", r"agentbaton|handoff"),
 ("DAIR.AI 5: agentic backdoors via pretraining poisoning", r"pretraining poison|agentic backdoor|backdoor"),
 ("DAIR.AI 6: visual steering in vision-language models", r"visual steering|heart means recursion"),
 ("DAIR.AI 7: DecisionRAG (retrieval by navigation with decision models)", r"decisionrag|navigat\w+ (a )?corpus|retriever-free"),
 ("DAIR.AI 8: decision models versus rerankers (System One)", r"system one|decision (fine-tun|model)"),
 ("DAIR.AI 8b: calibration and ECE", r"\bece\b|expected calibration error|temperature scaling"),
 ("DAIR.AI 9: unified training (one likelihood loss, MaxRL)", r"unified training|maxrl|single algorithm"),
 ("DAIR.AI 10: multimodal embeddings (EmbeddingGemma 2, Matryoshka truncation)", r"embeddinggemma|matryoshka|multimodal embedding"),
 ("Research literacy: reading a paper critically (active research vs established practice)", r"active research|paper club|established practice"),
]
# verification log shown on #/research and in the README (what did not match, or needed a caveat, when the source pack was checked against arXiv)
LOG = [
 ("All ten papers", "Confirmed: every arXiv ID resolves, and the title, the full author list and the v1 submission date match the abstract page. Every number used in a lesson was found in the paper's own text (the build re-checks this against the saved verification record)."),
 ("EMMA (2610.35966)", "MISMATCH in the source pack: its training-executions table read the benchmark columns as AppWorld, KramaBench, BBEH. The paper's Table 4 columns are KB (KramaBench), BBEH, AppW, so the lesson uses 61.8, 159.6 and 127.8 in that order. The paper's own text says 'Table 5' where Table 4 is meant."),
 ("HarnessMM (2610.32813)", "Caveat: 'Codex' and 'DeepSeek Harness' in the paper are agent runtimes run with a pinned backbone (the DeepSeek Harness MBPP run is Qwen-backed). They are not evidence about OpenAI Codex models, and the source pack's wording could be read that way."),
 ("DecisionRAG (2610.35868)", "Caveat: the paper's own Table 2 shows GPT-5 listwise reranking level with DecisionRAG on MultiDoc2Dial R@1 (47.5 versus 47.4) and ahead on ConditionalQA Hit@1 (73.4 versus 69.7). The honest claim is 'comparable', not 'better'. The 34 to 145 times slower figure is for GPT-5 generating the navigation decisions, not for reranking."),
 ("System One Rerankers (2610.32318)", "Note: arXiv writes the title with a lowercase 'models' ('System One models Are Not Better Rerankers'). The result is limited to released Qwen-based models and the authors' own fine-tune recipe, not their unpublished RLCD method."),
 ("Roundup labels (DecisionRAG, Unified Training, HarnessMM, EMMA, Heart, Embedding Gemma 2)", "These are the roundup's short names. The arXiv titles differ (for example 'Retriever-Free Retrieval: Navigating Documents with Decision Models' and 'Training Foundation Models with a Single Algorithm'). Each lesson shows the real arXiv title in its paper header."),
 ("Agentic Backdoors (2610.37741)", "Scale caveat: the models are 0.6B, 1.7B and 4B parameters trained from scratch; the production-scale severity is the authors' expectation, not a measurement. The lowest poison rates are single-seed runs and not monotone."),
 ("A Heart Means Recursion (2610.36449)", "Scale caveat: the tasks are synthetic and the human study is exploratory with 7 participants."),
 ("Unified Training (2610.40564)", "Scale caveat: the experiments use 124M and 0.76B parameter models; the authors report no universally best mixture and no predictive scaling laws."),
 ("EmbeddingGemma 2 (2610.37364)", "Vendor claim: 'a new Pareto frontier' is the authors' own chart about their own model; the paper's own summary table shows larger models scoring higher on MTEB multilingual. Study only: no Google model is run in the exercise."),
 ("Affiliations", "The source pack states author affiliations that are not in arXiv metadata. They are not used anywhere in the lessons."),
 ("AgentBaton (2610.35959)", "Confirmed: the source pack's prompt-based handoff counts (0/113, 6/113, 113/113) match the paper's Table 2. The lesson corrects one over-simple reading: efficient-to-capable handoff does not consistently preserve accuracy, and the better context format depends on the model."),
]
CONCEPTS = [dict(id="reading-ai-papers", title="Reading an AI paper critically: active research vs established practice",
  summary="A preprint is a claim, not a standard. Read what was run, who ran the baselines, how many samples and seeds, what it cost, and whether the result transfers, then label each finding established, claimed or opinion.",
  body=("Established practice has been replicated by several groups, survives changes of model and data, and usually has tooling and failure reports behind it. Active research is a recent result, often a single arXiv preprint, run on a few models by the authors who built the method. "
        "To read one critically, first write down the claim in one sentence. Then find the setup: the models, tasks, number of seeds and samples, and the baselines, and who tuned them. Check that costs include everything, such as building the method and calling a helper model, not just the final calls. "
        "Look for confidence intervals or significance tests, and treat differences of a point or two on small test sets as noise. Read the limitations early, because authors often state where the result stops applying. Separate what the tables show from the adjectives in the text, and from vendor charts about the vendor's own model. "
        "Finally, run the smallest offline experiment you can on your own system before changing anything in production. Each Research Frontier lesson ends with a paper club question that does exactly that."),
  example="A paper reports a 6 point gain over a baseline. You find that it used three seeds on one model family, that the baseline was run with default settings, and that the method needs a second model call per step. The honest label is: claimed gain, worth a small offline test, not yet practice.",
  mermaid='flowchart TD\n  P["New preprint"] --> C["Write the claim in one sentence"]\n  C --> S["Find the setup: models, tasks, seeds, baselines"]\n  S --> K["Check cost, intervals and limitations"]\n  K --> L{"Replicated and transferable?"}\n  L -- "no" --> R["Active research: label it, run a small offline test"]\n  L -- "yes" --> E["Established practice: adopt with the usual care"]',
  trackHints=["research", "trust", "engineer"])]
