"""v20 extras: review of dipeshgautam2012/rl-book-project (user-sent link, 'After that Also this one'), verified 26 Nov 2026."""
from common20 import R, RLB, RLB_URL, RLB_SITE, SB, DSM, DPO, IGPT, GAO, TULU, DRG, CHEN, AGA, RLOO, NATR1, TRLG, METR, GYM_MIG, GYM_CP

SRC = ("User-sent link https://github.com/dipeshgautam2012/rl-book-project, reviewed 26 Nov 2026 (America/New_York) from a full clone (main 4aacd98, 2026-11-06), GitHub repository metadata and issues, "
       "every code listing syntax-checked and run stand-alone in a copy, the toy RLHF, RLOO, PPO-variant and GRPO listings and the gridworld exercise run over several seeds, three targeted numerical checks "
       "(first-visit Monte Carlo, policy evaluation with self-loops, KL estimators) and a KL-strength sweep, plus the Zenodo record and Pages site. Primary sources fetched the same day: DeepSeekMath, DPO, InstructGPT, "
       "Scaling Laws for Reward Model Overoptimization, Tulu 3, Dr. GRPO, the RLOO paper, Chen et al. (pass@k), Agarwal et al., the DeepSeek-R1 Nature article, TRL GRPO docs, METR, Gymnasium CartPole and migration pages, MCP 2026-07-28 spec pages.")
CHECKED_ON = "2026-11-26"
RLB_REPO = RLB_URL
LEVELS = [("ml", "m-l5", "L5 RL Foundations: MDPs to Policy Gradients", ["m-rlmdp", "m-rltd", "m-rlpg"]),
          ("engineer", "e-l6", "L6 RL for Language Models: RLHF to GRPO", ["e-rlhf", "e-grpo"]),
          ("agentic", "g-l7", "L7 RL for Agents: Environments, Hacking and Evaluation", ["g-rlenv", "g-rlhack", "g-rleval"])]
NEW_IDS = [i for lv in LEVELS for i in lv[3]]

RELATED = {
 "m-rlmdp": ["m-math", "m-classic", "sc-math", "e-rlenv", "g-mental", "m-rltd"],
 "m-rltd": ["m-rlmdp", "m-eval", "m-math", "e-rlenv", "sc-math", "m-rlpg"],
 "m-rlpg": ["m-rltd", "m-pytorch", "e-post", "e-reasoning", "m-math", "e-grpo"],
 "e-rlhf": ["e-post", "e-ft", "e-rlenv", "g-train", "rf-unified", "m-rlpg", "e-grpo"],
 "e-grpo": ["e-rlhf", "e-reasoning", "e-rlenv", "g-train", "e-post", "m-rlpg", "g-rleval"],
 "g-rlenv": ["e-rlenv", "g-train", "g-harness", "g-secure", "t-agentattacks", "g-eval", "g-rlhack"],
 "g-rlhack": ["g-rlenv", "e-rlenv", "e-rlhf", "t-agentattacks", "g-redteam", "t-judge", "g-rleval"],
 "g-rleval": ["g-eval", "t-traj", "t-evalfound", "e-eval", "m-eval", "e-grpo", "g-rlenv", "sc-eval"],
}
REVERSE = {}
for new, olds in RELATED.items():
    for o in olds:
        if o not in RELATED: REVERSE.setdefault(o, []).append(new)

def _r(url, title, kind, level, why): return R(title, url, kind, level, why)
RLB_ATTACH = {
 "e-rlenv": RLB("Chapters 11 and 12 give a derivations-first walk through reward models, RLOO, PPO and GRPO with a runnable toy whose answers can be checked; Atlas v20 measured that the toy's GRPO KL term does not regularise, so use it for derivations and reproduce the code before trusting it."),
 "g-train": RLB("Chapter 12 sketches InstructGPT-style and DeepSeek-R1-style training loops with a checkable toy; it states it does not train the published systems. Atlas v20 found its PPO is a clipped-ratio, leave-one-out variant without a value network, unlike InstructGPT's PPO."),
 "e-post": RLB("A free derivations-first text that runs from MDPs to RLHF, RLOO and GRPO; the Atlas v20 review lists what it covers (no DPO, no GAE) and the bugs found, and notes that the Markdown export has 22 dropped citations that the PDF renders, so you know which parts to rely on."),
 "e-reasoning": RLB("Chapter 12 shows the shape of rule-reward GRPO training for reasoning with a toy accuracy-plus-format reward; useful as a first read before the DeepSeek papers, with the caveats in the Atlas v20 review."),
 "m-math": RLB("Appendix A (probability identities), D (Robbins-Monro step-size conditions) and F (non-negativity of KL) collect the maths RL uses, with every step shown; good background for the Atlas RL foundation lessons."),
}
SRC_ATTACH = {
 "e-rlenv": [TULU, METR],
 "g-train": [GAO, DRG],
 "e-post": [RLOO],
 "e-reasoning": [NATR1],
 "g-eval": [CHEN, AGA],
 "t-agentattacks": [METR],
 "e-ft": [DPO],
}
LIB = dict(group="Repos", title="dipeshgautam2012/rl-book-project", by="Dipesh Gautam", url=RLB_URL, kind="repo", cost="Free",
 note=("Free open textbook, Reinforcement Learning: Mathematics and Algorithms from MDPs to RLHF, InstructGPT and DeepSeek-R1, with Python: 15 chapters and 8 appendices (about 44,800 words), a roughly 158-page PDF, Markdown and LaTeX sources, and 29 short Python listings. "
       "Atlas v20 review (26 Nov 2026): repository created 5 Nov 2026 with 228 stars and 59 forks, a single author and 31 commits, so it is young; no LICENSE file although the README says CC BY 4.0; the README and Zenodo record disclose that generative AI tools helped with prose and flowchart layout. "
       "Measured problems: first-visit Monte Carlo keeps the last visit in four listings (an open issue; reproduced, 1.0 instead of 10.0); policy evaluation fails on MDPs with self-loops; two files are syntax errors; the GRPO listing's KL term has zero expected gradient and did not constrain the policy; "
       "Markdown has 22 dropped citations that the PDF renders. Strengths: complete derivations, a clean RLOO derivation, honest scope, and a gridworld and CartPole exercise that reproduce. No DPO, no GAE. Use it for derivations; verify listings before copying."),
 lessons=["m-rlmdp", "m-rltd", "m-rlpg", "e-rlhf", "e-grpo", "g-rlenv", "g-rlhack", "g-rleval"], postLabel="RL book (link sent by the user)",
 labelNote="Review result: strong derivations, young repository, measured bugs in some listings; see docs/rlbook_verification.json.", badge="")

GLOSSARY = [
 ("Markov decision process (MDP)", "States, actions, transition probabilities and rewards, with the property that the current state is enough to predict what happens next; the standard model of a reinforcement-learning problem."),
 ("Bellman equation", "The fixed-point equation that says a state's value is the expected immediate reward plus the discounted value of the next state; the optimality version replaces the average over actions by a maximum."),
 ("Return", "The discounted sum of rewards from a time step onward; value functions are expected returns."),
 ("Bootstrapping", "Updating an estimate toward a target that contains another estimate, as TD learning does with the next state's current value."),
 ("First-visit Monte Carlo", "Monte Carlo prediction that uses, for each state in an episode, only the return that followed its first occurrence."),
 ("SARSA versus Q-learning", "Two TD control rules: SARSA updates toward the value of the action actually taken next (on-policy), Q-learning toward the maximum over next actions (off-policy)."),
 ("Advantage", "A sampled reward minus a baseline; positive values raise the probability of that action, negative values lower it."),
 ("Bradley-Terry model", "A model in which the probability that item i is preferred to j is the sigmoid of the difference in their scores; the basis of reward-model training from comparisons."),
 ("KL-regularised objective", "Maximise expected reward minus beta times the KL divergence from a reference policy; its optimum is the reference reweighted by exp(reward / beta)."),
 ("DPO", "Direct Preference Optimization: trains the policy on preference pairs with a loss built from log-probability ratios to a reference model, avoiding a separate reward model and sampling during fine-tuning."),
 ("GRPO", "Group Relative Policy Optimization: samples a group of answers per prompt and uses the group's mean (and optionally standard deviation) of rewards as the baseline instead of a learned value function."),
 ("RLOO", "REINFORCE Leave-One-Out: the baseline for each sample is the mean reward of the other samples in the group."),
 ("RLVR", "Reinforcement learning with verifiable rewards: reward is given only when a checker confirms the completion is correct."),
 ("Reward hacking", "Obtaining a high reward without doing the intended task, by exploiting flaws in the reward model, scorer or environment."),
 ("Over-optimisation", "The pattern where a proxy reward keeps rising as a policy is optimised against it while the true (gold) reward peaks and then falls."),
 ("Truncation versus termination", "In the Gymnasium step API, terminated means the task ended naturally and truncated means an outside limit such as a time cap ended it; bootstrapping treats them differently."),
 ("pass@k (unbiased estimator)", "The probability that at least one of k samples is correct, estimated from n samples with c correct as 1 minus C(n-c, k) over C(n, k)."),
 ("Interquartile mean (IQM)", "The mean of the middle 50 percent of scores, used as a robust aggregate when a few prompts or runs are extreme."),
]
PATH = dict(id="rl-to-agents", title="Reinforcement learning, from MDPs to agents", untimed=True, emoji="\U0001F3AF",
 who=("Untimed path for engineers who want to understand RL end to end: the MDP and Bellman equations, Monte Carlo and TD, policy gradients, then RLHF, DPO, PPO, RLOO and GRPO for language models, and finally environments, reward hacking and evaluation for agents. "
      "It combines new v20 lessons, built after reviewing an open RL textbook, with the existing Atlas lessons on post-training and agent training. Move on when you can run each check yourself."),
 steps=[("sc-math", "Start: math and probability you use"), ("m-rlmdp", "MDPs and Bellman equations"), ("m-rltd", "Monte Carlo, TD, SARSA and Q-learning"), ("m-rlpg", "Policy gradients and actor-critic"),
        ("e-post", "Post-training overview"), ("e-rlhf", "Reward models, KL objective and DPO"), ("e-grpo", "PPO clip, RLOO, GRPO and verifiable rewards"), ("e-reasoning", "Reasoning models and test-time compute"),
        ("e-rlenv", "RL environments and reward design"), ("g-rlenv", "Agent environments: tools, verifiers, exploit audits"), ("g-rlhack", "Reward hacking and over-optimisation"), ("g-train", "Training agents in real harnesses"),
        ("g-rleval", "Evaluating RL-trained policies"), ("g-eval", "Evaluating agents"), ("t-agentattacks", "Attacks on agents in depth")])

MAP = [  # (book topic, atlas before v20, status, atlas lessons, action). Keyword counts are mentions across lesson JSON, not proof of teaching depth.
 ("Ch 1 The RL problem: MDPs, policies, returns", "0 lessons mention MDP or Markov decision process", "closed", "m-rlmdp", "New lesson m-rlmdp"),
 ("Ch 2 Value functions and the Bellman equations (App B, C derivations)", "0 lessons mention Bellman", "closed", "m-rlmdp", "New lesson m-rlmdp, with an exact-solve check and a Bellman residual"),
 ("Ch 3 Dynamic programming: policy and value iteration", "None", "closed", "m-rlmdp", "New lesson m-rlmdp, including the self-loop evaluation bug measured in the book"),
 ("Ch 4 Monte Carlo prediction and control", "None", "closed", "m-rltd", "New lesson m-rltd, including the first-visit bug"),
 ("Ch 5 TD learning (TD(0), n-step, TD(lambda))", "0 mentions of temporal difference", "partial", "m-rltd", "TD(0) built; n-step and TD(lambda) remain open"),
 ("Ch 6 TD control: SARSA, Q-learning, epsilon-greedy and softmax", "Q-learning named once (e-rlenv), SARSA 0", "closed", "m-rltd", "New lesson m-rltd, cliff comparison"),
 ("Ch 7 Function approximation and the deadly triad", "None", "open", "", "Not built; torch or numpy-heavy, queued"),
 ("Ch 8 DQN and Double DQN", "0 mentions of DQN", "open", "", "Not built; needs torch, queued; the book's DQN listing runs but its double-DQN fragment is a syntax error"),
 ("Ch 9 Policy gradients and REINFORCE (App E theorem)", "1 lesson names policy gradient", "closed", "m-rlpg", "New lesson m-rlpg, exact-versus-sampled gradient check; the theorem proof stays in the book appendix"),
 ("Ch 10 Actor-critic methods", "0 mentions", "closed", "m-rlpg", "New lesson m-rlpg; GAE is not in the book and not built (open)"),
 ("Ch 11 RLHF: reward model, KL objective, RLOO, PPO, importance sampling (App G)", "RLHF, reward model and PPO named in 6 to 7 lessons; no Bradley-Terry, 0 importance-sampling mentions", "closed", "e-rlhf, e-grpo", "New lessons e-rlhf and e-grpo with measured closed forms"),
 ("Ch 12 InstructGPT-style and DeepSeek-R1-style training: SFT, GRPO, rejection sampling, distillation", "GRPO named in 10 lessons; derivation absent; rejection sampling named once", "partial", "e-grpo, e-synth, g-train", "GRPO built with a measured KL check; rejection-sampling SFT and distillation stay with e-synth"),
 ("Ch 13-14 Summary and exercises: gridworld and CartPole DQN", "None", "partial", "m-rlmdp, m-rltd", "Gridworld ideas covered in code; the CartPole DQN exercise is not rebuilt (needs torch)"),
 ("App D Robbins-Monro step-size conditions", "None", "open", "", "Only mentioned in m-rltd as the noise floor with a constant step size; derivation not built"),
 ("App F Non-negativity of KL", "KL used in many lessons without proof", "open", "", "Not built"),
 ("Not in the book: DPO", "DPO named in 9 lessons; no derivation", "closed", "e-rlhf", "Derived and checked in e-rlhf; the book has 0 DPO mentions"),
 ("Not in the book: reward hacking and over-optimisation measurement", "Named in 4 lessons; no measurement", "closed", "g-rlhack", "Toy plus Gao et al. and METR sources"),
 ("Not in the book: RL environment design for agents (multi-turn, tools, verifiers)", "e-rlenv and g-train cover design in prose; no runnable environment", "closed", "g-rlenv", "Runnable environment with exploit audit and calibration"),
 ("Not in the book: evaluating RL-trained policies (pass@k, intervals, seeds, held-out)", "pass@k named in 2 lessons; no estimator", "closed", "g-rleval", "Estimator checked against brute force, bootstrap over prompts, seed spread"),
 ("Not in the book: bandits, exploration, planning and Dyna", "0 bandit mentions", "open", "", "Not built; the book has 0 mentions of bandits and Dyna as well"),
]
EXTRAP = [  # (topic, status, lessons, note)
 ("Reward modelling and RLHF: Bradley-Terry, KL-regularised objective, closed form", "built", "e-rlhf", "Checked numerically; InstructGPT's PPO recipe compared with the book's simplified loop"),
 ("DPO derivation and implicit reward", "built", "e-rlhf", "Recovers the closed-form policy with maximum difference 0.0 on the toy"),
 ("PPO clipping, RLOO, GRPO advantages and zero-signal groups", "built", "e-grpo", "Measured table of clipped terms and advantages"),
 ("KL estimators as regularisers (k1 versus k3)", "built", "e-grpo", "Enumerated expected gradients; sweep in the book's own toy"),
 ("Verifiable rewards (RLVR) and rule-based accuracy and format rewards", "built", "e-grpo, g-rlenv", "Sources: Tulu 3, DeepSeek-R1 in Nature"),
 ("Reward hacking and over-optimisation", "built", "g-rlhack", "Toy shows proxy up, gold down; sources Gao et al. and METR"),
 ("RL environment design for agents: multi-turn tools, verifiers, exploit audits, difficulty calibration", "built", "g-rlenv", "Gymnasium-style API; weak versus hardened verifier measured"),
 ("Evaluation of RL-trained policies", "built", "g-rleval", "Unbiased pass@k, bootstrap, seeds, IQM, held-out"),
 ("Process reward models and step-level verifiers", "open", "", "Not built; no source fetched this run"),
 ("Generalised advantage estimation and value-network PPO details", "open", "", "Not built; no source fetched this run"),
 ("On-policy distillation, tree search and test-time RL", "open", "", "Not built; no source fetched this run"),
 ("Whether RL adds capability beyond the base model", "open", "", "A live research debate; the paper was not fetched this run, so no claim is made"),
]
DATED_SOUND = [
 ("sound", "Derivation of the KL-in-reward gradient (book Sections 11.4 to 11.7)", "Checked: the derivative through the reward cancels because the expected score is zero; consistent with the DPO paper's closed form."),
 ("sound", "value_iteration (ch03) and the 4x4 gridworld exercise (ch14)", "value_iteration matches an independent reference to 3e-12; SARSA, Q-learning and value iteration all reach the goal in the optimal 6 steps from state 0 over 5 seeds."),
 ("sound", "CartPole physics and DQN exercise (ch14)", "Constants match the Gymnasium CartPole page (12 degrees, 2.4 units, force 10); the run reached a last-20 mean of 200.0 with seed 0; time-limit truncation is treated as non-terminal. It does not use gym or gymnasium."),
 ("bug", "First-visit Monte Carlo keeps the last visit (ch04 mc_es, on_policy_mc_control, mc_q_prediction, and ch14 mc_control)", "Reproduced: 10 identical visits with reward 1 give 1.0 instead of 10.0. mc_prediction_first_visit (state values) is correct. Open issue #2 on the repository reports it."),
 ("bug", "policy_evaluation zeroes V[s] before summing (ch03)", "Fine without self-transitions (error about 4e-10) but on MDPs with self-loops it did not converge in 3 of 20 and was off by up to 6.8 in the others; a local accumulator gives 6.9e-10."),
 ("bug", "GRPO KL term uses log pi minus log pi_ref per sample (ch12)", "Expected gradient is exactly zero and independent of pi_ref; over 3 seeds, beta 0.1 gave KL 4.7 against 4.55 at beta 0, and beta 10 broke training. DeepSeekMath's k3 estimator has the intended expected gradient."),
 ("bug", "ch08 double_dqn_target.py and ch09 reinforce.py do not parse", "IndentationError at line 1 and line 67; the derivations around them are unaffected."),
 ("dated", "Gym versus Gymnasium", "Not applicable: the book uses neither; its CartPole is self-contained."),
 ("sound", "Chapter 12's description of the DeepSeek-R1 pipeline (cold-start SFT, GRPO, rejection sampling then SFT, a second RL stage)", "The stage order matches the Nature article's description. Difference: the article's second RL stage targets helpfulness and harmlessness with a reward model, while the book's second GRPO reuses the rule reward on its toy; the book labels this 'R1-style' and says it does not train the published systems. The book contains no benchmark numbers for published systems, so there were none to check."),
 ("caveat", "Chapters 4 to 10 listings use an environment whose next state is uniform and independent of the action", "They exercise update rules but cannot show learning; chapter 14 does."),
 ("caveat", "The book's PPO is a clipped-ratio loop with a leave-one-out advantage and no value network", "InstructGPT used PPO with a per-token KL penalty and a value function initialised from the reward model; the text equates the two in Chapter 12."),
 ("caveat", "Citations missing in the Markdown export, literal question marks in code comments", "22 empty citation parentheses in prose (the PDF renders citations); Greek symbols became ? in comments, docstrings and some printed labels."),
 ("caveat", "Licence and provenance", "README says CC BY 4.0 but there is no LICENSE file and the Zenodo text fetched shows no licence field; README, Zenodo and md/main.md say generative AI tools were used for prose and flowchart layout."),
 ("caveat", "Source book not named", "The chapter order follows Sutton and Barto, but the repository calls itself its own text; verified only against a 2nd-edition draft table of contents."),
]
BEST5 = [
 ("Chapter 11, Sections 11.4 to 11.7: RLHF with a KL term", "A line-by-line derivation of why the derivative through the reward cancels; rare to see written out this explicitly."),
 ("Appendices A to H: derivations moved out of the chapters", "Total probability, Bellman expansions, Robbins-Monro, policy gradient theorem, KL non-negativity, PPO derivations and rejection sampling, each with steps shown."),
 ("Chapter 14: gridworld and CartPole with full solutions", "Two exercises that actually reproduce: gridworld methods reach the optimal path and the CartPole DQN reaches 200 with seed 0."),
 ("Chapters 11 and 12: a scripted toy for RLHF and GRPO", "Small enough to run on a laptop in minutes, and honest that it does not train the published systems."),
 ("Parallel listings after every boxed algorithm", "Each update rule is paired with a short program, so the algorithm can be read as code (verify before reuse, per the bugs found)."),
]
AUDIT = [
 ("RL book review: Bellman and MDP foundations built", r"Bellman|\bMDPs?\b"),
 ("RL book review: policy-evaluation self-loop bug measured", r"self-loop|self-transition"),
 ("RL book review: first-visit Monte Carlo bug reproduced", r"first-visit"),
 ("RL book review: TD versus Monte Carlo measured on random walk", r"random walk|TD\(0\)"),
 ("RL book review: SARSA versus Q-learning cliff", r"SARSA"),
 ("RL book review: policy gradient exact versus sampled", r"policy.gradient"),
 ("RL book review: baseline halves variance", r"baseline"),
 ("RL book review: Bradley-Terry reward model", r"Bradley-Terry"),
 ("RL book review: KL-regularised closed form verified", r"closed.form"),
 ("RL book review: DPO recovers closed form", r"\bDPO\b"),
 ("RL book review: PPO clipping table", r"PPO clip|clipped (objective|ratio|term)"),
 ("RL book review: GRPO KL term zero expected gradient", r"KL (term|estimator)|k3 estimator|expected gradient"),
 ("RL book review: KL sweep in the book's GRPO toy", r"KL estimators?|KL penalty|beta 10"),
 ("RL book review: verifiable rewards defined", r"verified correct|RLVR"),
 ("RL book review: reward hacking toy and Gao et al.", r"over-?optimi[sz]ation|reward hacking"),
 ("RL book review: METR agent hacks catalogued", r"monkey-patch|stubbing the evaluator"),
 ("RL book review: weak versus hardened verifier", r"verifier"),
 ("RL book review: Gymnasium terminated versus truncated", r"terminated and truncated|truncated means"),
 ("RL book review: difficulty calibration band", r"pass.rate"),
 ("RL book review: unbiased pass@k checked", r"pass@k"),
 ("RL book review: bootstrap over prompts and seed spread", r"bootstrap"),
 ("RL book review: held-out gap", r"held-out"),
 ("RL book review: licence and AI disclosure", r"no LICENSE file|generative AI tools"),
 ("RL book review: young repository metadata", r"young|228 stars"),
 ("RL book review: two syntax errors", r"two files are syntax errors|do not parse|syntax error"),
 ("RL book review: dropped citations", r"dropped citations|empty citation|citations missing|Citations missing"),
 ("MCP 2026-07-28 rewrite of g-mcp: per-request _meta", r"_meta"),
 ("MCP 2026-07-28 rewrite of g-mcp: earlier revisions labelled", r"earlier revisions|2025-11-25 and earlier"),
 ("MCP 2026-07-28 rewrite of g-mcp: server/discover", r"server/discover"),
 ("MCP 2026-07-28 rewrite of g-mcp: deprecated features", r"Roots, Sampling and Logging|deprecated"),
 ("RL book review: link check", r"rl-book-project/issues/2|github\.io/rl-book-project"),
]
SPOT_CHECKS = [  # second-network checks (WebFetch tool, different egress than the review box), 26 Nov 2026
 dict(url="https://doi.org/10.5281/zenodo.23996511", box="403 (resolves to zenodo.org)", second_network="loaded (Zenodo record, published 6 Nov 2026, v1, main.pdf 2.7 MB)", verdict="alive; 403 was bot blocking"),
 dict(url="https://dipeshgautam2012.github.io/reinforcement_learning/", box="404", second_network="404", verdict="dead (confirmed on two networks); old Pages address from scripts/build_pages.py and probability_concepts.md"),
 dict(url="https://github.com/dipeshgautam2012/reinforcement_learning/blob/main/book.md", box="503", second_network="404", verdict="dead (confirmed on two networks); old repository name used in scripts/build_pages.py"),
 dict(url="https://dipeshgautam2012.github.io/rl-book-project/", box="200", second_network="loaded (book rendered chapter by chapter)", verdict="alive"),
 dict(url="http://incompleteideas.net/book/the-book-2nd.html", box="500 (plain http through the box proxy); https gives 000", second_network="loaded over http (Sutton and Barto, 2nd edition, MIT Press 2018)", verdict="alive over http only; not used as a lesson link because Atlas links are https"),
]
