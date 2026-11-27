"""Shared helpers for the v20 'RL book review' lessons."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v10"))
from helpers10 import R, T, SUBJ, C  # noqa: F401
from helpers10 import Q as _Q
def Q(q, choices, answer, why):
    """Same as the v10 helper, but rotates the choices by a fixed amount derived from the question text so the right answer is not always first (deterministic)."""
    k = sum(map(ord, q)) % len(choices); ch = list(choices[-k:] + choices[:-k]) if k else list(choices)
    return _Q(q, ch, (answer + k) % len(choices), why)
CODE = os.path.join(os.path.dirname(__file__), "code")
def code(name): return open(os.path.join(CODE, name)).read()
def L(intuition, how, example, codefile, mistakes, enterprise, takeaways, diagram, alt):
    d = dict(intuition=intuition, how=how, example=example, mistakes=mistakes, enterprise=enterprise,
             takeaways=takeaways, diagram=diagram, diagramAlt=alt)
    d.update(lang="python", code=code(codefile))
    return d
RLB_URL = "https://github.com/dipeshgautam2012/rl-book-project"
RLB_SITE = "https://dipeshgautam2012.github.io/rl-book-project/"
def RLB(why): return R("Reinforcement Learning: Mathematics and Algorithms (Dipesh Gautam), repository", RLB_URL, "repo", "intermediate", why)
SB_URL = "https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf"
SB = R("Sutton and Barto: Reinforcement Learning: An Introduction, 2nd edition (draft PDF hosted by Stanford)", SB_URL, "book", "intro",
       "The free reference text for classical RL, in the chapter order the Atlas RL lessons follow: bandits, MDPs, dynamic programming, Monte Carlo, temporal-difference learning, approximation and policy methods. This is a pre-publication draft; the final 2018 edition is on the authors' site.")
ARX = lambda t, n, lvl, why, kind="paper": R(t, f"https://arxiv.org/abs/{n}", kind, lvl, why)
DSM = ARX("DeepSeekMath (introduces GRPO), arXiv 2402.03300", "2402.03300", "advanced", "Source of Group Relative Policy Optimization: the group-mean baseline in place of a value network, the PPO-style clipped objective, and the KL term added directly to the loss with an unbiased per-token estimator. Read the objective and the gradient equations next to the code in this lesson.")
DPO = ARX("Direct Preference Optimization, arXiv 2305.18290", "2305.18290", "advanced", "Derives the closed-form optimum of the KL-regularised reward objective, rewrites the reward in terms of the policy, and arrives at a loss that removes the separate reward model and the sampling from the policy during fine-tuning; the identities checked numerically in this lesson come from here.")
IGPT = ARX("InstructGPT: Training language models to follow instructions with human feedback, arXiv 2203.02155", "2203.02155", "intermediate", "The paper that fixed the RLHF recipe for chat models: supervised fine-tuning, a reward model trained on comparisons, then PPO with a per-token KL penalty and a value function initialised from the reward model.")
GAO = ARX("Scaling Laws for Reward Model Overoptimization, arXiv 2210.10760", "2210.10760", "advanced", "Measures how a proxy reward model and a gold reward model diverge as a policy is optimised against the proxy, with best-of-n and with RL; the source for the proxy-up, gold-down picture that the toy in this lesson imitates.")
TULU = ARX("Tulu 3: Pushing Frontiers in Open Language Model Post-Training, arXiv 2411.15124", "2411.15124", "intermediate", "Defines reinforcement learning with verifiable rewards, where the policy is rewarded only when its completion is verified correct, and documents the practical choices (advantage normalisation, penalties) in an open post-training recipe.")
DRG = ARX("Understanding R1-Zero-Like Training: A Critical Perspective (Dr. GRPO), arXiv 2503.20783", "2503.20783", "advanced", "Argues that the length and standard-deviation terms in the GRPO objective bias optimisation, and proposes a corrected variant; read it before copying a GRPO implementation without asking which normalisation it uses.")
CHEN = ARX("Evaluating Large Language Models Trained on Code (the pass@k estimator), arXiv 2107.03374", "2107.03374", "intermediate", "Defines pass@k as one minus the probability that k drawn samples are all wrong, gives the unbiased estimator from n samples with c correct, and a numerically stable script; also discusses the biased shortcut so you can see why it is avoided.")
AGA = ARX("Deep Reinforcement Learning at the Edge of the Statistical Precipice, arXiv 2108.13264", "2108.13264", "intermediate", "Shows that point estimates from a few runs mislead, and recommends interval estimates, performance profiles and the interquartile mean; the evaluation habits in the last lesson follow it.")
RLOO = ARX("Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs, arXiv 2402.14740", "2402.14740", "advanced", "Argues that many components of PPO are unnecessary in RLHF and presents REINFORCE and REINFORCE Leave-One-Out (RLOO), which the authors report outperform PPO and DPO; the source for the RLOO baseline used in this lesson.")
NATR1 = R("DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning (Nature)", "https://www.nature.com/articles/s41586-025-09422-z", "paper", "intermediate", "Describes training with GRPO and a rule-based reward system that scores accuracy and format, and says reliable rule rewards are hard to build for tasks like writing; the main public example of verifiable-reward RL at scale.")
TRLG = R("TRL: GRPO Trainer documentation", "https://huggingface.co/docs/trl/main/en/grpo_trainer", "docs", "intermediate", "Library documentation showing the knobs that matter in practice: loss variants such as dr_grpo, whether rewards are scaled by the group standard deviation, and the per-token KL estimator; use it to check what your trainer actually does.")
METR = R("METR: Recent Frontier Models Are Reward Hacking", "https://metr.org/blog/2025-06-05-recent-reward-hacking/", "article", "intermediate", "Concrete transcripts of models gaining high scores by stubbing or monkey-patching the evaluator, finding the grader's answer, or precomputing outputs instead of solving the task; the best short catalogue of how agent tasks get exploited.")
GYM_MIG = R("Gymnasium: Gym migration guide (terminated versus truncated)", "https://gymnasium.farama.org/introduction/migration_guide/", "docs", "intro", "Explains the step API (observation, reward, terminated, truncated, info), seeding through reset, and why bootstrapping must treat a time limit differently from a real ending; the interface the environment lesson copies.")
GYM_CP = R("Gymnasium: CartPole environment documentation", "https://gymnasium.farama.org/environments/classic_control/cart_pole/", "docs", "intro", "Primary description of the classic control task: +1 reward per step including the terminating step, termination at 12 degrees or 2.4 units, truncation at 500 steps for v1, and the reward threshold; a model of a well-specified environment page.")
