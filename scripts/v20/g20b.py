"""v20 Engineer track, Level 6: RL for language models (reward models and DPO; PPO clipping, RLOO, GRPO and verifiable rewards)."""
from common20 import R, Q, T, SUBJ, C, L, RLB, SB, IGPT, DPO, RLOO, DSM, TULU, DRG, TRLG, NATR1
S = []
# ------------------------------------------------------------------ e-rlhf
sid = "e-rlhf"
S.append(SUBJ(sid, "From Preferences to Policy: Reward Models, the KL-Regularised Objective and DPO",
 "RLHF and DPO are usually explained as recipes. Underneath they are three small pieces of maths: a Bradley-Terry reward model, a KL-regularised objective with a closed-form optimum, and the observation that the reward can be rewritten in terms of the policy. You can check all three numerically in a few lines.",
 "A reward model is trained on pairs where a human preferred one answer over another, with the Bradley-Terry assumption that the chance of preferring i over j is the sigmoid of the reward difference. The policy is then trained to maximise reward minus beta times its KL divergence from a reference model. That objective has a closed-form optimum: the reference policy times exp(reward / beta), normalised. DPO rearranges it so the reward is beta times the log ratio of policy to reference, and trains the policy directly on the preferences.\n\nCommon mistake: calling any reward model score absolute; it is only defined up to a constant.\n\nVerify the closed form by gradient ascent.",
 "On a 5-response toy, train a reward model from simulated preferences, find the KL-regularised optimum by gradient ascent, check it equals the closed form, then train with the DPO loss and compare.",
 [T(sid, "bt", "The reward model and Bradley-Terry",
   "A reward model scores an answer with one number. It is trained on comparisons: given a winner w and a loser l for the same prompt, minimise minus the log sigmoid of r(w) minus r(l). This is the Bradley-Terry model, in which only differences of reward matter, so adding a constant to every score changes nothing and the learned scores are pinned arbitrarily. The code below simulates 3,000 noisy comparisons from true rewards 0.0 to 2.0 and learns 0.0, 0.54, 0.8, 1.41 and 1.91: close, not exact, because preferences are noisy and the data is finite.",
   [("Loss", "-log sigmoid(r_w - r_l). Its gradient pushes the winner up and the loser down by the same amount."),
    ("Constants", "Compare reward models by ranking accuracy or by score differences, not by raw scores."),
    ("Noise", "A reward model is a fitted proxy. How far it can be trusted under optimisation is the subject of the reward-hacking lesson.")]),
  T(sid, "kl", "The KL-regularised objective and its closed form",
   "Maximising expected reward alone would push the policy toward whatever the reward model likes best, however odd. So RLHF maximises E[r] minus beta times KL(policy || reference), where the reference is the supervised model. For a single response this has an exact solution: pi*(y) = pi_ref(y) exp(r(y) / beta) / Z, with Z the sum of pi_ref times exp(r / beta). In the toy, the reference is [0.4, 0.3, 0.15, 0.1, 0.05] and beta is 1; gradient ascent from the reference lands on the closed form to four decimals, and expected true reward goes from 0.55 to 0.975.",
   [("Role of beta", "A large beta keeps the policy near the reference; a small beta lets reward dominate. It is the dial between safe and greedy."),
    ("Per-token versus sequence", "InstructGPT applied a per-token KL penalty to the reward during PPO. The closed form above is for one choice among a few, a teaching case."),
    ("Z is hard", "Z sums over all possible responses, which is why practical methods sample instead of using the closed form.")]),
  T(sid, "dpo", "DPO and where PPO fits",
   "Turn the closed form around and the reward is beta times the log ratio of the optimal policy to the reference, plus beta log Z, a term that depends only on the prompt. Because Bradley-Terry uses reward differences, Z cancels, and the preference loss can be written directly in terms of the policy: minus log sigmoid of beta times the difference of the two log ratios. The DPO paper presents this as removing the separate reward model and sampling during fine-tuning. The check below trains on the exact preference probabilities and recovers pi* with maximum difference 0.0. InstructGPT instead used PPO with a reward model and a value function.",
   [("Implicit reward", "beta log(pi*/pi_ref) differs from the true reward by one constant, -0.7514 in the toy, which is -log Z."),
    ("What changes", "DPO trains offline on a fixed preference set; PPO-style RLHF samples from the current policy at every step."),
    ("Simpler online methods", "A REINFORCE-style method with a leave-one-out baseline (RLOO) has been reported to match or beat PPO and DPO on its authors' benchmarks.")])],
 [Q("In the Bradley-Terry model, what happens if you add 5 to every reward score?", ["Preference probabilities do not change", "The winner flips", "All probabilities go to 0.5", "The model needs retraining"], 0, "Only differences between scores enter the sigmoid."),
  Q("What is the closed-form optimum of maximising E[r] - beta KL(pi || pi_ref)?", ["pi_ref(y) exp(r(y)/beta) normalised", "The argmax of r with probability 1", "pi_ref itself", "A uniform distribution"], 0, "The KL term tilts the reference toward high reward by an exponential factor."),
  Q("In the toy, the implicit reward beta log(pi*/pi_ref) minus the true reward was one constant. Which quantity is it?", ["Minus beta log Z", "Zero", "The KL divergence", "The learning rate"], 0, "r = beta log(pi*/pi_ref) + beta log Z, so the difference is -beta log Z, which cancels in preference differences."),
  Q("What does DPO remove compared with PPO-based RLHF?", ["The separate reward model and sampling from the policy during fine-tuning", "The reference model", "Preference data", "The KL term"], 0, "DPO keeps the reference through the log ratio and still needs preference pairs.")],
 [IGPT, DPO, RLOO, RLB("Chapter 11 derives the RLHF objective and shows that the derivative through the reward cancels (E of the score is zero); the Atlas review checked that derivation. It is a good derivations-first companion, though the book does not cover DPO.")],
 L("RLHF has two learned pieces and one tether. The reward model turns human comparisons into a score. The policy is trained to raise that score while a KL term tethers it to a reference model so it does not drift into nonsense. The tether has a closed form, and DPO is that closed form turned into a loss, which is why it can skip the reward model. Checking the three pieces numerically on five responses makes each of them concrete.",
   ["Simulate preferences from a hidden reward with the Bradley-Terry rule and fit a reward model by gradient descent.",
    "Write the KL-regularised objective for a reference policy and run gradient ascent on logits.",
    "Compute pi_ref times exp(r/beta), normalise, and check it equals the ascent result.",
    "Write the DPO loss on the same preferences and minimise it; compare the policy with the closed form.",
    "Compute beta log(pi*/pi_ref) minus r and confirm it is one constant."],
   "The reward model learns [0.0, 0.54, 0.8, 1.41, 1.91] from 3,000 noisy comparisons of true rewards [0.0, 0.5, 1.0, 1.5, 2.0]. With beta 1 and reference [0.4, 0.3, 0.15, 0.1, 0.05], both gradient ascent and the closed form give [0.1887, 0.2333, 0.1923, 0.2114, 0.1743]; expected true reward rises from 0.55 to 0.975. DPO on the exact preferences reproduces that policy, and the implicit reward differs from the true reward by -0.7514 everywhere.",
   "e_rlhf.py",
   ["Treating reward model scores as absolute numbers instead of differences.", "Setting beta by habit, without checking how far the policy moves from the reference.", "Assuming DPO and PPO-based RLHF see the same data: one is offline, the other samples from the policy."],
   "Illustrative scenario: a team fine-tunes a support-bot with preference pairs. Before running anything large, an engineer reproduces the closed form on five canned replies and shows that the policy with beta 1 moves expected reward from 0.55 to 0.975. The team then picks beta by watching KL on held-out prompts, not by copying a number from a paper.",
   ["A reward model learns score differences from comparisons.", "The KL-regularised optimum is the reference times exp(r/beta), normalised.", "DPO writes the reward as beta times a log ratio, so the log-partition term cancels.", "Check each identity numerically on a tiny case."],
   """flowchart TD
  H["Human comparisons: winner and loser"] --> RM["Reward model: minimise minus log sigmoid of r_w minus r_l"]
  RM --> OBJ["Objective: E of r minus beta times KL to the reference"]
  REF["Reference policy from supervised fine-tuning"] --> OBJ
  OBJ --> PPO["RLHF with PPO or RLOO: sample, score, update"]
  OBJ -->|"closed form: reference times exp of r over beta"| DPO["DPO: same preferences, policy log ratios, no reward model"]""",
   "Flowchart of RLHF: human comparisons train a reward model, the objective combines reward with a KL tether to the reference policy, and it is optimised either with sampling-based RL such as PPO or RLOO or with DPO, which uses the closed form to skip the reward model.")))

# ------------------------------------------------------------------ e-grpo
sid = "e-grpo"
S.append(SUBJ(sid, "PPO Clipping, RLOO, GRPO and Verifiable Rewards",
 "Most reasoning models are now trained with a group-relative policy-gradient method and a checkable reward. The algorithm is short, but details such as which KL estimator you use, whether you divide by the group's standard deviation and how you average over tokens change what it does. One open textbook's GRPO listing shows how easily a KL term ends up doing nothing.",
 "PPO reuses each batch of samples for several updates and clips the probability ratio so the policy cannot move too far in one step. GRPO and RLOO drop the learned value function: they sample a group of answers to one prompt and use the group's mean reward as the baseline. With a verifiable reward, such as a correct final answer, no reward model is needed. A KL term to a reference model keeps the policy tethered, and the estimator you choose for it matters.\n\nCommon mistake: adding a log-ratio term as the KL penalty and assuming it regularises.\n\nTest a regulariser by measuring KL, not by reading the loss.",
 "Compute group advantages for three groups, print the PPO clipped term at three ratios, then enumerate a 3-outcome distribution to see which KL estimator has a non-zero expected gradient toward the reference.",
 [T(sid, "ppo", "PPO's clipped objective",
   "After sampling, PPO takes several gradient steps on the same batch. The ratio rho is the new probability divided by the old. The clipped term is min(rho times A, clip(rho, 1-eps, 1+eps) times A): once the ratio has moved beyond 1+eps for a positive advantage, or below 1-eps for a negative one, the term goes flat and the gradient is zero, so the sample stops pulling. The code prints it at rho 0.7, 1.0 and 1.3. The min is pessimistic: with a negative advantage and a ratio above 1+eps, the unclipped value is kept, so a bad update can still be undone.",
   [("Why reuse samples", "Generating text is the expensive part, so using each batch for multiple steps saves compute; clipping keeps those steps safe."),
    ("Epsilon", "The code here uses 0.2; treat it as a hyperparameter and check the clip fraction in your logs."),
    ("Not the whole of PPO", "InstructGPT's PPO also had a value function and a per-token KL penalty in the reward. Dropping them is a design choice, not PPO.")]),
  T(sid, "group", "Group-relative and leave-one-out advantages",
   "For one prompt, sample G answers and score them. GRPO's advantage is (r - mean) / (std + small number). RLOO's advantage is r minus the mean of the other G - 1 rewards. Both need no value network, which saves a large model's memory. If every answer is right, or every one is wrong, all advantages are zero and the prompt teaches nothing; the code prints this. That is why the environment lesson calibrates pass rates. Dr. GRPO reports that dividing by the standard deviation and by answer length biases optimisation, and TRL exposes switches for both.",
   [("Zero signal", "A group with identical rewards has zero advantage. Filter or reweight prompts so most groups have a spread."),
    ("Std scaling", "Dr. GRPO reports that std scaling may cause a question-level difficulty bias; TRL can disable it with scale_rewards=False, which also removes variance normalisation."),
    ("Length normalisation", "Dr. GRPO reports a length bias from averaging each answer's loss by its length. Check which loss_type your trainer uses.")]),
  T(sid, "kl", "KL estimators and verifiable rewards",
   "To regularise toward the reference, add a KL penalty to the loss. Which per-sample estimator you use matters. The simple log(pi) - log(pi_ref) has expected gradient exactly zero when samples come from pi: on a 3-outcome example the code prints [0, 0, 0] and the term never mentions pi_ref's pull. The estimator r - log r - 1 with r = pi_ref / pi, used in DeepSeekMath and TRL, has expected gradient equal to the gradient of KL(pi_ref || pi). RLVR rewards only completions verified correct. DeepSeek-R1 used rule-based accuracy and format rewards, and says such rewards are hard to build for writing.",
   [("Measured on a toy", "Atlas measured a book's toy GRPO over 3 seeds: beta 0.1 with the log-ratio term gave KL 4.7 against 4.55 with beta 0; beta 10 broke training. A sequence-level k3 term at beta 10 held KL at 0.004."),
    ("Verifiable rewards", "Exact-match math answers, unit tests and format checks are verifiable. Style and helpfulness are not, and need a model-based reward."),
    ("Check", "Always log KL to the reference during training and look at it; a regulariser that does not change KL is not regularising.")])],
 [Q("A group of 8 sampled answers all receive reward 1. What are the GRPO advantages?", ["All zero, so that prompt gives no learning signal", "All +1", "All -1", "Undefined, the run crashes"], 0, "The mean equals each reward, so every advantage is zero."),
  Q("For a positive advantage, what is PPO's clipped term once the ratio is above 1 + epsilon?", ["Flat at (1 + epsilon) times A, so the gradient is zero", "It keeps growing", "It becomes negative", "It is reset to 1"], 0, "The clip bounds the term and removes the gradient beyond the trust region."),
  Q("On the 3-outcome example, what was the expected gradient of the simple log(pi) - log(pi_ref) per-sample term?", ["Exactly zero", "Equal to the gradient of KL(pi_ref || pi)", "Equal to the gradient of the reward", "Infinite"], 0, "E over y of (e_y - pi) is zero, and the term does not pull toward pi_ref in expectation."),
  Q("What does RLVR mean?", ["Reinforcement learning where reward is given only when a completion is verified correct", "Reward learning with variable rates", "Reinforcement learning with a value-ranked buffer", "A reward model trained on verbal feedback"], 0, "Tulu 3 defines RLVR as rewarding only completions that a verifier confirms are correct.")],
 [DSM, DRG, TULU, TRLG, NATR1, RLB("Chapters 11 and 12 and Appendices F and G walk through RLOO, PPO and GRPO with a runnable toy that checks answers; the Atlas review measured that the GRPO listing's KL term has zero expected gradient and does not hold the policy near the reference.")],
 L("GRPO and RLOO are policy gradients where the baseline is the average of a group of sampled answers instead of a learned critic, and the reward comes from a checker instead of a person. PPO's clip limits how far one batch can move the policy. A KL term tethers the policy to a reference. All of these are a few lines each, and each has a detail, the estimator, the normalisation, the zero-signal group, where an implementation can look right and do nothing.",
   ["Sample G answers per prompt and score them with a verifier.",
    "Turn scores into advantages: subtract the group mean, optionally divide by the std, or use leave-one-out.",
    "Apply the PPO clipped ratio so several updates on the same batch stay close to the sampling policy.",
    "Add a KL penalty with an estimator whose expected gradient actually points to the reference.",
    "Log KL, clip fraction, reward spread and fraction of zero-advantage groups every step."],
   "Three groups of 8: one with two correct answers gets GRPO advantages +1.73 and -0.58, one all correct and one all wrong get zeros. PPO terms at rho 0.7, 1.0 and 1.3 with A=+1 are 0.70, 1.00, 1.20. On a 3-outcome distribution, the simple log-ratio estimator has expected gradient [0, 0, 0], while the r - log r - 1 estimator matches the gradient of KL(pi_ref || pi): [0.00555, -0.33484, 0.3293].",
   "e_grpo.py",
   ["Adding log(pi) - log(pi_ref) as a loss term and assuming it pulls toward the reference.", "Training on prompts the model always or never solves, which gives zero-advantage groups.", "Copying the std and length normalisation without checking which variant the paper or trainer uses."],
   "Illustrative scenario: a team trains a code model with unit-test rewards. A weekly dashboard shows the share of prompts with zero advantage rising to 60 percent as the model improves, and KL to the reference flat at zero despite a non-zero beta. They find their KL term has no expected pull, switch to the k3 estimator, and drop saturated prompts.",
   ["GRPO and RLOO replace the critic with a group baseline.", "Clipping removes gradient once the ratio leaves [1 - eps, 1 + eps] in the helpful direction.", "Zero-variance groups teach nothing.", "A KL estimator must have an expected gradient toward the reference; measure KL to confirm."],
   """flowchart TD
  P["Prompt"] --> G["Sample G answers"]
  G --> V["Verifier: reward per answer"]
  V --> A["Advantages: minus group mean, optionally over std"]
  A --> C["PPO clip: min of rho A and clipped rho A"]
  REF["Reference policy"] --> K["KL estimator k3"]
  K --> U["Policy update"]
  C --> U
  U -->|"next batch"| P""",
   "Flowchart of a GRPO step: sample a group of answers to a prompt, verify each for reward, compute group-relative advantages, apply the PPO clipped objective together with a KL estimator to the reference policy, update the policy and repeat.")))
