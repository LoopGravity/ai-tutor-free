"""v21 ML track L6 (RL beyond tables) and Engineer track L7 (advantages, process rewards, distillation and search)."""
from common21 import R, Q, T, SUBJ, C, L, ARX, SB
S = []
# ------------------------------------------------------------------ m-rlapprox
sid = "m-rlapprox"
S.append(SUBJ(sid, "Function Approximation, the Deadly Triad and DQN",
 "Tables stop working once states are pixels, text or anything too large to enumerate, so real RL uses function approximation. Combined with bootstrapping and off-policy data, approximation can make value estimates blow up even on a seven-state problem. DQN is the set of engineering fixes that made deep Q-learning work in practice.",
 "With function approximation the value of a state is computed from a weight vector, so an update to one state moves the values of others. Sutton and Barto name the deadly triad: function approximation, bootstrapping and off-policy training. With all three, semi-gradient TD can diverge; with any two, it is usually stable. Baird's counterexample shows divergence with linear features, zero rewards and even exact expected updates. DQN adds experience replay, a periodically synced target network and epsilon-greedy exploration to Q-learning with a neural network.\n\nCommon mistake: blaming the learning rate. In Baird's counterexample the instability occurs for any positive step size.",
 "Drill: in the code, change the update distribution for Baird's counterexample from uniform to 6/7 upper states and 1/7 state 7 (the behaviour policy's distribution) and report max |w| after 1000 sweeps. Then explain, in two sentences, which element of the triad you would remove first in a real system and why.",
 [T(sid, "fa", "Why approximation changes everything",
   "In a table, updating V(s) touches only s. With a parameterised value function, for example linear features or a neural network, the update follows the gradient for s and shifts the estimates of every state that shares features. That generalisation is the point, since it lets an agent act sensibly in states it has never seen, but it also means errors can spread. Semi-gradient methods update toward a bootstrapped target without differentiating through that target, which is cheap and usually works, but has no convergence guarantee off-policy.",
   [("Features", "Baird's example uses 8 weights for 7 states: states 1 to 6 have value 2 w_i + w_8 and state 7 has w_7 + 2 w_8."),
    ("Semi-gradient", "The target r + gamma V(s', w) is treated as a constant when taking the gradient.")]),
  T(sid, "triad", "The deadly triad and Baird's counterexample",
   "Sutton and Barto, section 11.3: the danger of instability arises whenever function approximation, bootstrapping and off-policy training are combined, and if any two are present but not all three, instability can be avoided. Baird's counterexample has seven states, zero reward everywhere and gamma 0.99, so the true values are all zero and are exactly representable. Yet with step size 0.01 and initial weights (1, 1, 1, 1, 1, 1, 10, 1), expected semi-gradient updates under the uniform distribution diverge. The code reaches max |w| of 335 after 1000 sweeps, while the same updates under the on-policy distribution stay bounded.",
   [("Off-policy here means", "Updating states with a distribution other than the target policy's. The target policy only visits state 7."),
    ("Not a learning-rate bug", "The book notes divergence for any positive step size.")]),
  T(sid, "dqn", "DQN: replay, target networks and exploration",
   "DQN, introduced in 2013, trained a convolutional network with a variant of Q-learning from raw Atari pixels; on seven games it outperformed previous approaches on six and a human expert on three, per the arXiv abstract. Three pieces made it stable enough: an experience-replay buffer that breaks the correlation between consecutive samples, a target network whose weights are copied from the online network only periodically, and epsilon-greedy exploration. Double DQN later showed that Q-learning's max overestimates action values and fixed it by selecting with the online network and evaluating with the target.",
   [("Replay", "Sample random minibatches from past transitions instead of learning from the latest step only."),
    ("Target network", "Bootstrap from frozen weights so the target does not move with every update."),
    ("Overestimation", "max over noisy estimates is biased upward; Double DQN decouples selection from evaluation.")])],
 [Q("Which three elements make up the deadly triad?", ["Function approximation, bootstrapping, off-policy training", "Exploration, exploitation, discounting", "Replay, target network, epsilon-greedy", "Policy, value, model"], 0, "Sutton and Barto, section 11.3."),
  Q("In Baird's counterexample, does a smaller step size prevent divergence?", ["No, it diverges for any positive step size", "Yes, below 0.001", "Yes, with gamma 0.99", "Only with Monte Carlo targets"], 0, "The book states the instability occurs for any positive step size."),
  Q("What is the purpose of DQN's target network?", ["Give a bootstrap target that does not change with every update", "Store the replay buffer", "Choose exploratory actions", "Compute rewards"], 0, "Its weights are synced only periodically, so the target is stable between syncs."),
  Q("What problem does Double DQN address?", ["Overestimation of action values by the max in Q-learning", "Too little exploration", "Slow replay sampling", "Reward sparsity"], 0, "The Double DQN abstract shows DQN overestimates and that decoupling selection from evaluation reduces it.")],
 [SB,
  ARX("Playing Atari with Deep Reinforcement Learning (Mnih et al., 2013), arXiv 1312.5602 (DeepMind; study only)", "1312.5602", "intermediate", "Study only: the original DQN paper. A convolutional network trained with a Q-learning variant from raw pixels on seven Atari games, with experience replay; the six-of-seven and three-human-expert results are from its abstract."),
  ARX("Deep Reinforcement Learning with Double Q-learning (van Hasselt, Guez and Silver, 2015), arXiv 1509.06461 (DeepMind; study only)", "1509.06461", "advanced", "Study only: shows that DQN substantially overestimates action values in some Atari games and that a small change, selecting with the online network and evaluating with the target, reduces the overestimation and improves scores.")],
 L("Imagine estimating house prices from features like size and location instead of memorising each house. Learning that big houses are pricey changes your estimate for every big house at once. Now add guessing from your own guesses (bootstrapping) and studying houses that are not the ones you will be asked about (off-policy), and small errors can feed on each other until the estimates run away. That runaway is the deadly triad.",
   ["Represent values with weights and features, v(s) = w dot x(s), or with a network.",
    "Update with semi-gradient TD: w += alpha * (r + gamma v(s') - v(s)) * x(s).",
    "Check which triad elements you have: approximation, bootstrapping, off-policy data.",
    "For deep Q-learning, add a replay buffer, a target network synced every N steps and epsilon-greedy exploration.",
    "Watch weight norms and value estimates over time; divergence shows up there before it shows in returns."],
   "Part 1 of the code implements Baird's counterexample exactly as specified in section 11.2: step size 0.01, gamma 0.99, initial weights (1, 1, 1, 1, 1, 1, 10, 1). Under the uniform update distribution max |w| reaches 335.0 after 1000 sweeps; under the on-policy distribution it is 9.06 and the value of state 7 shrinks toward 0. Part 2 trains a small DQN on a six-state chain; mean steps to the goal fall from 6.9 to 6.0 (optimal 5, with 20% exploration).",
   "m_rlapprox.py",
   ["Treating divergence as a tuning problem and only lowering the learning rate.",
    "Bootstrapping from the online network instead of a target network.",
    "Learning from consecutive, correlated transitions with no replay.",
    "Reading Atari-style results as evidence for your problem without checking the triad in your setup."],
   "Illustrative scenario: a recommendations team trains a Q-function offline from logged user sessions, which is off-policy by construction. Weight norms grow every epoch. They switch to a target network with slow syncs and add a held-out on-policy check before any deployment.",
   ["Approximation plus bootstrapping plus off-policy data can diverge even on tiny problems.",
    "Baird's counterexample is the minimal proof, and the code reproduces it.",
    "DQN's replay, target network and exploration are stability tools, not decorations."],
   """flowchart TD
  FA["Function approximation"] --> D{"All three present?"}
  BS["Bootstrapping"] --> D
  OP["Off-policy training"] --> D
  D -- yes --> X["Risk of divergence: Baird max abs w 335 after 1000 sweeps"]
  D -- "two of three" --> OK["Usually stable"]
  X --> F["DQN fixes: replay buffer, target network, epsilon-greedy"]""",
   "Flowchart: function approximation, bootstrapping and off-policy training feed a check; with all three there is a risk of divergence, shown by Baird's counterexample reaching max absolute weight 335; with two of three it is usually stable; DQN's replay, target network and epsilon-greedy are the practical fixes.")))
# ------------------------------------------------------------------ m-bandits
sid = "m-bandits"
S.append(SUBJ(sid, "Multi-Armed Bandits: Exploration, Regret and UCB",
 "Every A/B test, recommendation slot and model-routing decision is a bandit: you must choose among options while still learning which is best. Bandits isolate the exploration problem from the rest of RL, and the trade-off they teach shows up again in RL fine-tuning, agent tool choice and online evaluation.",
 "A K-armed bandit gives a random reward for each pull of arm a, with unknown mean. Regret is how much you lose compared with always pulling the best arm. A greedy strategy can lock onto a lucky early arm forever. Epsilon-greedy explores a fixed fraction of the time. Upper confidence bound methods add a bonus that shrinks as an arm is pulled: Sutton and Barto's equation 2.10 picks argmax Q(a) + c sqrt(ln t / N(a)), and Auer, Cesa-Bianchi and Fischer's UCB1 uses the mean plus sqrt(2 ln n / n_j) after playing each arm once.\n\nCommon mistake: comparing strategies on one run or one horizon. The ranking changes with both.",
 "Drill: add Thompson sampling with Beta(1, 1) priors to the code. Report mean regret and the number of runs stuck on a wrong arm at T = 1000 and T = 10000, and say whether it beats UCB1 on this problem at each horizon.",
 [T(sid, "setup", "Rewards, regret and the greedy trap",
   "In the code, five Bernoulli arms have means 0.1, 0.5, 0.8, 0.4 and 0.75, so the best arm (0.8) has a close rival (0.75). Regret adds up the gap between the best mean and the mean of the arm chosen at each step. Pure greedy pulls each arm once and then always the arm with the best average. Over 100 seeded runs, 42 of them spend most pulls on a wrong arm, at both horizons: once greedy is wrong it never collects the evidence to change its mind. Its median regret looks tiny, while its mean is the worst at 10,000 steps.",
   [("Mean versus median", "Greedy's median regret is 5.0 but its mean is 699.0 at T = 10000, because a minority of runs fail badly."),
    ("Expected regret", "Using the true means instead of sampled rewards removes reward noise from the comparison.")]),
  T(sid, "ucb", "Optimism under uncertainty: UCB",
   "UCB adds an uncertainty bonus to each arm's average. The bonus grows slowly with the total number of pulls and shrinks as that arm is pulled, so rarely tried arms get revisited but with decreasing frequency. Auer, Cesa-Bianchi and Fischer (2002) proved UCB1 has logarithmic regret uniformly over time for rewards in [0, 1]. Logarithmic regret is an asymptotic statement: at short horizons UCB1 still pays for exploration, which is why in the code it has more mean regret than epsilon-greedy at T = 1000 and the least at T = 10000.",
   [("Index", "UCB1: mean_j + sqrt(2 ln n / n_j), with every arm played once first."),
    ("Constant c", "Sutton and Barto's form uses a tunable c; larger c explores more.")]),
  T(sid, "practice", "Bandits in AI engineering",
   "Bandit thinking appears wherever you choose under uncertainty with feedback: routing traffic among prompts or models, choosing which retrieved document to show, picking a tool. Contextual bandits condition the choice on features of the request. The practical lessons transfer directly: never stop exploring completely while the world can change, report the distribution of outcomes and not only the mean, and pick the horizon that matches the decision you are making.",
   [("Non-stationary", "If arm values drift, sample averages lag; use a constant step size or a windowed estimate."),
    ("Safety", "Exploration has a cost to real users; cap it and exclude options that are known to be unsafe.")])],
 [Q("Over 100 runs, why does greedy have a small median regret but a large mean regret?", ["Most runs find the best arm, but a minority lock onto a wrong arm and never recover", "Greedy explores too much", "The median ignores the best arm", "Regret is measured in log space"], 0, "42 of 100 greedy runs stay mostly on a wrong arm at both horizons."),
  Q("What is the UCB1 index from Auer, Cesa-Bianchi and Fischer?", ["Average reward plus sqrt(2 ln n / n_j)", "Average reward minus the standard deviation", "Probability of being best under a Beta prior", "Average reward times epsilon"], 0, "Figure 1 of the 2002 paper: play machine j maximising x_j + sqrt(2 ln n / n_j)."),
  Q("In the code, which strategy has the lowest mean regret at T = 1000?", ["Epsilon-greedy with 0.1", "UCB1", "Greedy", "They are equal"], 0, "Epsilon-greedy 43.1, UCB1 67.6 and greedy 73.5 at T = 1000; at T = 10000 UCB1 is lowest."),
  Q("What does the 'c' in Sutton and Barto's UCB rule control?", ["How much the method explores", "The discount factor", "The number of arms", "The learning rate"], 0, "Equation 2.10: c greater than 0 controls the degree of exploration.")],
 [SB,
  R("Auer, Cesa-Bianchi and Fischer: Finite-time Analysis of the Multiarmed Bandit Problem (Machine Learning, 2002)", "https://homes.di.unimi.it/~cesabian/Pubblicazioni/ml-02.pdf", "paper", "advanced", "The UCB1 paper, hosted by a co-author: the index policy in figure 1, the logarithmic regret bound in Theorem 1, and the analysis of an epsilon-greedy variant. The UCB1 rule in the code is copied from figure 1."),
  R("Lattimore and Szepesvari: Bandit Algorithms (free PDF from the authors)", "https://tor-lattimore.com/downloads/book/book.pdf", "book", "advanced", "A complete modern treatment of stochastic, adversarial and contextual bandits with proofs. Use it after this lesson for Thompson sampling, lower bounds and contextual methods."),
  ARX("A Tutorial on Thompson Sampling (Russo et al.), arXiv 1707.02038", "1707.02038", "intermediate", "Explains Thompson sampling with worked examples, the alternative to UCB that the drill asks you to add.")],
 L("You move to a new town with five cafes. Going to the first decent one every day is greedy: you may never find the great one round the corner. Trying a random cafe one day in ten is epsilon-greedy. UCB says: give extra credit to cafes you have rarely tried, because they might be better than you think, and stop giving that credit once you know them well.",
   ["Keep a count n_a and a running average Q_a for every arm.",
    "Pull each arm once to initialise.",
    "Choose with a rule: greedy, epsilon-greedy, or UCB1's mean plus sqrt(2 ln t / n_a).",
    "Update the chosen arm's average incrementally: Q += (r - Q) / n.",
    "Evaluate over many seeds and at the horizon you care about, reporting mean, median and failure counts."],
   "The code runs 100 seeded runs per strategy. At T = 1000: greedy mean regret 73.5 (median 5.0, 42 runs mostly on a wrong arm), epsilon-greedy 43.1 (25 stuck), UCB1 67.6 (14 stuck). At T = 10000: greedy 699.0 (still 42 stuck), epsilon-greedy 323.2 (4 stuck), UCB1 200.4 (0 stuck). Both assertions check the horizon effect and greedy's permanent failures.",
   "m_rlbandit.py",
   ["Reporting one run, or only the mean, for a strategy whose failures are rare but severe.",
    "Declaring a winner at one horizon and deploying at another.",
    "Turning exploration off entirely in a system whose options change over time.",
    "Exploring with options that are unsafe for real users."],
   "Illustrative scenario: a support team routes each new ticket to one of three answer templates and records whether the customer marks it solved. A UCB router explores early, settles on the best template, and keeps a small exploration rate because the product changes every release.",
   ["Exploration is the price of learning which option is best.",
    "Greedy can fail permanently; UCB's bonus shrinks as evidence grows.",
    "Rankings depend on the horizon and on looking at the whole distribution of runs."],
   """flowchart TD
  S["Pull each arm once"] --> C{"Choose rule"}
  C -- "greedy" --> G["Best average"]
  C -- "epsilon-greedy" --> E["Random with prob 0.1, else best"]
  C -- "UCB1" --> U["Average plus sqrt of 2 ln t over n_a"]
  G --> P["Pull arm, observe reward"]
  E --> P
  U --> P
  P --> Q["Update count and average"]
  Q --> C""",
   "Flowchart: after pulling each arm once, choose by greedy, epsilon-greedy or UCB1, pull the arm, observe the reward, update the count and average, and repeat.")))
# ------------------------------------------------------------------ e-gae
sid = "e-gae"
S.append(SUBJ(sid, "Generalized Advantage Estimation: The Bias-Variance Dial Inside PPO",
 "Policy-gradient fine-tuning, including PPO in RLHF, does not push on raw rewards; it pushes on advantages, an estimate of how much better an action was than expected. GAE is the standard way to compute them, and its lambda parameter is a dial between a biased low-variance estimate and an unbiased noisy one.",
 "Define the TD residual delta_t = r_t + gamma V(s_{t+1}) - V(s_t). Schulman et al. define GAE as the exponentially weighted sum of future residuals, A_t = sum over l of (gamma lambda)^l delta_{t+l}. With lambda = 0 it is just delta_t, which is low variance but biased whenever V is wrong. With lambda = 1 it is the discounted return minus V(s_t), which is unbiased but high variance. In practice it is computed backwards in one pass: A_t = delta_t + gamma lambda A_{t+1}, resetting at episode ends.\n\nCommon mistake: forgetting the done mask, so advantages bootstrap across the boundary into the next episode.",
 "Drill: in the code, replace the half-trained critic with a critic that is exact everywhere, and rerun the lambda sweep. Report the mean and standard deviation of A_0 for each lambda and explain, using the paper's statement about when lambda introduces bias, why the mean errors change.",
 [T(sid, "def", "From TD residuals to GAE",
   "An advantage answers: was this action better or worse than the critic expected? The one-step residual delta_t is a cheap answer that leans entirely on the critic's estimate of the next state. Summing more residuals uses more real rewards and less critic. GAE weights the residual l steps ahead by (gamma lambda)^l. The paper's equations 17 and 18 give the two ends: lambda = 0 is the one-step residual and lambda = 1 is the Monte Carlo return minus the baseline. The code asserts both identities exactly.",
   [("Backward recursion", "One reverse pass over the rollout computes every advantage in linear time."),
    ("Returns for the critic", "Value targets are often A_t + V(s_t), so the same pass also trains the critic.")]),
  T(sid, "bias", "Bias, variance and the critic",
   "The paper notes that lambda below 1 introduces bias only when the value function is inaccurate, and that empirically the best lambda is much lower than the best gamma. The code makes this concrete with a critic that is right at the first step and half the true value elsewhere. With lambda = 0 the mean of A_0 is -3.70 although the true advantage is 0; with lambda = 1 it is +0.02. The price is variance: the standard deviation rises from 0.50 to 1.53. Values around 0.95 trade between the two.",
   [("Good critic", "With an accurate critic, a lower lambda gives low variance at little bias."),
    ("Bad critic", "Early in training, a higher lambda leans less on wrong value estimates.")]),
  T(sid, "ppo", "Where GAE sits in PPO",
   "The PPO paper describes advantage estimators that use a learned state-value function, for example generalized advantage estimation, and uses a truncated version of GAE over fixed-length segments of T timesteps. Each PPO iteration collects rollouts, computes advantages with GAE, normalises them, then runs several epochs of clipped-objective minibatch updates. In RLHF the rewards come from a reward model, often only at the final token, so GAE is what spreads that single score back across the tokens of the response.",
   [("Truncation", "Rollouts end at a fixed horizon; the critic's value of the last state bootstraps the tail."),
    ("Alternatives", "GRPO drops the critic and uses group-relative rewards as advantages, which removes GAE entirely.")])],
 [Q("What is GAE with lambda = 0?", ["The one-step TD residual r + gamma V(s') - V(s)", "The Monte Carlo return minus V(s)", "Zero", "The reward only"], 0, "Equation 17 of Schulman et al."),
  Q("According to the GAE paper, when does lambda below 1 introduce bias?", ["Only when the value function is inaccurate", "Always, by a fixed amount", "Never", "Only when gamma equals 1"], 0, "The paper states lambda < 1 introduces bias only when the value function is inaccurate."),
  Q("In the code's sweep with a half-trained critic, what happens as lambda goes from 0 to 1?", ["Mean bias shrinks toward 0 and the standard deviation grows", "Both bias and variance shrink", "Both grow", "Nothing changes"], 0, "Mean A_0 moves from -3.70 to +0.02 while the std rises from 0.50 to 1.53."),
  Q("Why multiply by (1 - done) in the backward recursion?", ["To stop bootstrapping across an episode boundary", "To discount rewards", "To normalise advantages", "To clip the policy ratio"], 0, "Without the mask, the next episode's value leaks into the last step of the previous one.")],
 [ARX("High-Dimensional Continuous Control Using Generalized Advantage Estimation (Schulman et al., ICLR 2016), arXiv 1506.02438", "1506.02438", "advanced", "The GAE paper. Equations 16 to 18 define the estimator and its two limits, and section 3 explains why lambda adds bias only through an inaccurate critic; the code checks these identities."),
  ARX("Proximal Policy Optimization Algorithms (Schulman et al., 2017), arXiv 1707.06347", "1707.06347", "intermediate", "PPO, the algorithm where most engineers meet GAE: its section on the algorithm uses a truncated version of generalized advantage estimation over fixed-length segments."),
  R("OpenAI Spinning Up: Vanilla Policy Gradient", "https://spinningup.openai.com/en/latest/algorithms/vpg.html", "tutorial", "intermediate", "A clear walkthrough of advantage-based policy gradients with pseudocode and a reference implementation that computes GAE-lambda advantages; good for connecting the math to a training loop.")],
 L("A coach watching a match can judge a pass by the very next touch (quick, but depends on the coach's guess about what happens next) or by whether the team eventually scored (honest, but noisy because so much else happened). GAE blends the two: mostly trust the next few moments, and fade out the far future. Lambda sets how quickly that trust fades.",
   ["Run the policy to collect rewards, values and done flags for a rollout.",
    "Compute residuals delta_t = r_t + gamma (1 - done_t) V(s_{t+1}) - V(s_t).",
    "Sweep backward: A_t = delta_t + gamma lambda (1 - done_t) A_{t+1}.",
    "Form value targets A_t + V(s_t) and normalise advantages before the policy update.",
    "Tune lambda with gamma; start near 0.95 and lower it as the critic improves."],
   "The code computes GAE for a four-step rollout and asserts lambda = 0 equals the residuals and lambda = 1 equals returns minus values. A done flag in a two-episode rollout gives [1.855, 1.0], with no leakage. Then 2,000 noisy episodes with a half-trained critic give mean A_0 of -3.698, -3.452, -1.504 and +0.015 for lambda 0, 0.5, 0.95 and 1, with standard deviations 0.500, 0.566, 1.153 and 1.528.",
   "e_gae.py",
   ["Bootstrapping across episode boundaries by forgetting the done mask.",
    "Using a very low lambda early in training when the critic is still poor.",
    "Not normalising advantages, so the step size depends on reward scale.",
    "Treating gamma and lambda as the same knob."],
   "Illustrative scenario: an RLHF team sees PPO training stall while its value loss stays high. Raising lambda from 0.9 to 0.97 reduces their reliance on the critic until it catches up, and they track value-loss and advantage statistics on the same dashboard as reward.",
   ["Advantages, not rewards, drive policy-gradient updates.",
    "Lambda trades bias from an imperfect critic against variance from real returns.",
    "Compute GAE in one backward pass with a done mask."],
   """flowchart TD
  R["Rollout: rewards, values, done flags"] --> D["delta_t equals r plus gamma V next minus V"]
  D --> B["Backward pass: A_t equals delta_t plus gamma lambda A next"]
  B --> L{"lambda"}
  L -- "0" --> LB["Low variance, biased if critic is wrong"]
  L -- "1" --> HV["Unbiased, high variance"]
  B --> P["Normalise, then PPO clipped update"]""",
   "Flowchart: a rollout gives rewards, values and done flags; TD residuals are computed and summed in a backward pass into GAE advantages; lambda 0 gives low variance but bias from a wrong critic, lambda 1 gives unbiased but high-variance estimates; advantages are normalised and fed to the PPO update.")))
# ------------------------------------------------------------------ e-prm
sid = "e-prm"
S.append(SUBJ(sid, "Process Reward Models: Rewarding Steps, Not Just Answers",
 "Reasoning models are trained and selected with reward signals. If the signal only checks the final answer, a solution with a lucky wrong step scores the same as a sound one. Process reward models score each step, which matters when the reasoning itself is what users rely on.",
 "Outcome supervision gives feedback on the final result; process supervision gives feedback on each intermediate step. A process reward model (PRM) is trained on step-level labels and scores a solution, for example by combining per-step probabilities of correctness. PRMs are used to rank sampled solutions (best-of-n), to guide search over partial solutions, and as a reward in RL. Lightman et al. found process supervision significantly outperformed outcome supervision on MATH; Uesato et al. found similar final-answer error on GSM8K but far fewer reasoning errors with process-based feedback.\n\nCommon mistake: judging a reward model only by final-answer accuracy, which hides wrong reasoning.",
 "Drill: in the code, raise the step error rate from 0.25 to 0.4 and rerun. Report final-answer accuracy and all-steps-right accuracy for both rewards, and the lucky-sample count. Does the gap between the two rewards grow or shrink?",
 [T(sid, "two", "Outcome versus process supervision",
   "Both approaches start from sampled step-by-step solutions. Outcome supervision labels each solution as right or wrong by its final answer, which is cheap and can be automated when answers are checkable. Process supervision labels every step, which is expensive and usually needs people or a strong checker. Uesato et al., working on GSM8K, report that pure outcome supervision gives similar final-answer error with less labelling, but that correct reasoning steps needed process-based supervision or a learned reward model that emulates it.",
   [("Reasoning error", "A final-answer-correct solution with at least one wrong step."),
    ("Cost", "Step labels cost more per solution; active learning can choose which solutions to label.")]),
  T(sid, "prm", "Training and using a PRM",
   "Lightman et al. collected PRM800K, 800,000 step-level human labels, trained a PRM on them, and used it to choose among many sampled solutions. Their process-supervised model solved 78% of problems from a representative subset of the MATH test set, and active learning improved the efficiency of process supervision. At inference time a PRM can rank complete solutions, prune bad partial solutions during search, or stop generation early when a step scores low.",
   [("Best-of-n", "Sample n solutions and keep the one the reward model scores highest."),
    ("Search", "Score partial solutions and expand only the promising ones, as in beam or tree search.")]),
  T(sid, "pitfalls", "Pitfalls and the toy's limits",
   "A reward model is a learned proxy, so optimising hard against it invites reward hacking: solutions that score well without being right. Step granularity is a design choice and changes what gets rewarded. The code here uses exact arithmetic checks as a stand-in for a learned PRM, so it shows the selection effect cleanly but cannot show learned-model errors. In it, outcome-based best-of-8 picked 297 of 300 right final answers but only 283 with every step right, because 43 of 2,000 single samples got the right answer through two errors that cancel.",
   [("Proxy risk", "Measure on held-out human-checked solutions, not only with the reward model itself."),
    ("Verifiers", "Where answers can be executed, such as code with tests, a verifier is a strong outcome signal.")])],
 [Q("What does a process reward model score?", ["Each intermediate reasoning step", "Only the final answer", "The length of the response", "The user's satisfaction"], 0, "Process supervision provides feedback for each intermediate step."),
  Q("On GSM8K, what did Uesato et al. find about pure outcome supervision?", ["Similar final-answer error with less labelling, but more reasoning errors", "Much worse final-answer error", "No reasoning errors", "It needs more labels than process supervision"], 0, "From the abstract: similar final-answer error with less label supervision; correct reasoning needed process-based feedback."),
  Q("What is PRM800K?", ["800,000 step-level human feedback labels released by Lightman et al.", "800,000 math problems", "A model with 800K parameters", "A GSM8K variant"], 0, "The abstract describes it as the complete dataset of 800,000 step-level labels."),
  Q("In the code, why does outcome-based selection pick more right answers than fully correct solutions?", ["Some samples reach the right answer through errors that cancel", "The outcome reward is random", "Process reward rejects right answers", "Best-of-8 is too small"], 0, "43 of 2,000 samples had the right answer with a wrong step; outcome reward cannot see that.")],
 [ARX("Let's Verify Step by Step (Lightman et al., 2023), arXiv 2305.20050", "2305.20050", "advanced", "OpenAI's comparison of process and outcome supervision on MATH: process supervision wins, the process-supervised model solves 78% of a representative MATH test subset, and the PRM800K dataset is released."),
  ARX("Solving math word problems with process- and outcome-based feedback (Uesato et al., 2022), arXiv 2211.14275 (DeepMind; study only)", "2211.14275", "advanced", "Study only: the first comprehensive comparison on GSM8K. Final-answer error 16.8% to 12.7% and reasoning error 14.0% to 3.4% among final-answer-correct solutions."),
  R("openai/prm800k on GitHub", "https://github.com/openai/prm800k", "dataset", "advanced", "The released step-level labels with the data format and grading code, useful for seeing what a process label actually looks like before designing your own.")],
 L("A maths teacher who only checks the boxed answer will give full marks to a student who made two mistakes that happened to cancel. A teacher who marks every line catches it. Process reward models are the line-by-line teacher for a model's reasoning: more expensive to build, but they reward the reasoning you actually want to see, not just lucky answers.",
   ["Sample several step-by-step solutions per problem from the model.",
    "Label steps as correct or not, by people, a checker or a stronger model, and train a PRM on those labels.",
    "Score a solution by combining its step scores, for example their product or minimum.",
    "Use the PRM to rank best-of-n samples, prune search, or as an RL reward.",
    "Audit selections on held-out, human-checked solutions for both answer and reasoning correctness."],
   "The code generates 300 arithmetic problems and a sloppy solver whose steps are wrong 25% of the time. Choosing the best of 8 samples with an outcome reward gives 297 right answers but only 283 fully correct solutions; with a process reward it gives 295 right answers, all 295 fully correct. Separately, 43 of 2,000 single samples reach the right answer through a wrong step.",
   "e_prm.py",
   ["Measuring only final-answer accuracy and missing reasoning errors.",
    "Optimising hard against a learned reward model without held-out human checks.",
    "Choosing step boundaries arbitrarily, so the PRM rewards formatting instead of reasoning.",
    "Treating a toy with exact checks as evidence about learned PRMs."],
   "Illustrative scenario: a tutoring product shows students worked solutions. The team adds a step-level checker before display and finds that a few percent of right-answer solutions contain a wrong step, which they now regenerate instead of showing.",
   ["Outcome rewards cannot see lucky wrong reasoning; process rewards can.",
    "PRMs rank samples, guide search and serve as RL rewards.",
    "Any learned reward is a proxy and needs independent checks."],
   """flowchart TD
  P["Problem"] --> S["Sample n step-by-step solutions"]
  S --> O["Outcome reward: final answer only"]
  S --> R["Process reward: score every step"]
  O --> B1["Best-of-n may keep lucky wrong steps"]
  R --> B2["Best-of-n keeps sound solutions"]
  B2 --> U["Rank, guide search, or reward RL"]""",
   "Flowchart: from a problem, n step-by-step solutions are sampled; an outcome reward checks only the final answer and may select solutions with lucky wrong steps, while a process reward scores every step and selects sound solutions for ranking, search or RL reward."),
 case=C("OpenAI", "Let's Verify Step by Step", "https://arxiv.org/abs/2305.20050",
   "OpenAI researchers compared outcome and process supervision for training reward models on the MATH dataset. Process supervision significantly outperformed outcome supervision, and their process-supervised model solved 78% of problems from a representative subset of the MATH test set. They released PRM800K, 800,000 step-level human feedback labels.", sid)))
# ------------------------------------------------------------------ e-distill
sid = "e-distill"
S.append(SUBJ(sid, "Distillation and Tree Search: Making Small Models Act Like Big Ones",
 "Many production models are distilled: a small student is trained to imitate a large teacher so it is cheaper to serve. Tree search is the complementary trick at inference time, spending more compute on a hard decision. Together they explain how reasoning systems trade training cost, serving cost and accuracy.",
 "Hinton, Vinyals and Dean train a student on the teacher's softened output distribution, using a temperature above 1 so that the probabilities of wrong classes carry information. For language models, the divergence matters: forward KL from teacher to student makes the student cover every mode, while reverse KL makes it commit to one. GKD trains the student on its own generated sequences with teacher feedback and allows alternative divergences. Monte Carlo tree search builds a search tree by selecting with a bandit rule (UCT), expanding, simulating and backing up results; AlphaZero combined search with a learned network.\n\nCommon mistake: distilling only on teacher-written text, so the student never learns to recover from its own mistakes.",
 "Drill: in the code, set the student's width in the forward-KL fit to 1.0 instead of 2.5 and report where the best mean lands and the KL value. Then change LEAF_P so that R's children pay 0.6 and 0.65 and report whether UCT still picks M after 2,000 simulations.",
 [T(sid, "kd", "Soft targets and temperature",
   "A classifier's output for one image might put most probability on 'dog' and a little on 'wolf' and almost none on 'car'. Those small numbers say a lot about how the teacher sees similarity, but at temperature 1 they are tiny. Dividing logits by a temperature T greater than 1 before the softmax spreads the distribution, and the student is trained to match it, usually mixed with the normal loss on true labels. In the code, logits [2, 1, 0.1] give probabilities [0.659, 0.242, 0.099] at T = 1 and [0.502, 0.304, 0.194] at T = 2.",
   [("Why it works", "The student learns the teacher's similarity structure, not just its top answer."),
    ("Ensembles", "Hinton et al. distil an ensemble into a single deployable model.")]),
  T(sid, "kl", "Which divergence, and whose samples",
   "When the teacher's distribution has several modes and the student cannot represent them all, the choice of divergence decides what the student learns. Minimising forward KL(teacher || student) punishes the student for missing any teacher mode, so it spreads between them; reverse KL(student || teacher) punishes it for putting mass where the teacher has none, so it picks one mode. The code shows a forward-KL student centred at 4.5, between modes, and a reverse-KL student at 1.5, on one mode. GKD's paper argues that training on fixed teacher outputs causes a train-inference mismatch and trains on the student's own samples instead.",
   [("Mode covering", "Forward KL: broad, may put mass in low-quality regions between modes."),
    ("Mode seeking", "Reverse KL: sharp, may ignore valid alternatives.")]),
  T(sid, "mcts", "Tree search at inference time",
   "Monte Carlo tree search repeats four steps: select a path from the root using UCT, which is the UCB1 bandit rule applied at each node; expand an unvisited child; simulate an outcome; and back the result up the path. Visit counts concentrate on the best moves. In the code a tiny game tree has a first move M whose average over random play is only 0.5, but whose best continuation pays 0.9; after 2,000 simulations M has 1,909 of the root's visits. AlphaZero used search guided by a network trained by self-play and reached superhuman play in chess, shogi and Go within 24 hours of training.",
   [("UCT", "Mean value plus c sqrt(ln N(parent) / N(child)), the same idea as UCB1."),
    ("Search plus learning", "A learned model proposes and evaluates; search refines its choice.")])],
 [Q("Why use a temperature above 1 when distilling a classifier?", ["To soften the teacher's distribution so small probabilities carry information", "To speed up training", "To make the student larger", "To remove wrong classes"], 0, "Hinton et al. use soft targets at a raised temperature."),
  Q("A student that cannot represent both teacher modes is trained with reverse KL. What does it tend to do?", ["Commit to one mode", "Spread between both modes", "Copy the teacher exactly", "Output uniform probabilities"], 0, "Reverse KL is mode seeking; the code's reverse-KL student sits at 1.5, on one mode."),
  Q("What problem does GKD target in sequence distillation?", ["Mismatch between sequences seen in training and those the student generates", "Teacher models being too small", "Lack of labelled data", "Slow tokenisers"], 0, "The GKD abstract describes the distribution mismatch and training on self-generated sequences."),
  Q("What rule does UCT use to select children during tree search?", ["A UCB1-style mean plus exploration bonus", "Always the most recent child", "Random choice", "The child with the fewest visits only"], 0, "UCT applies the UCB1 bandit idea at each node.")],
 [ARX("Distilling the Knowledge in a Neural Network (Hinton, Vinyals and Dean, 2015), arXiv 1503.02531 (Google; study only)", "1503.02531", "intermediate", "Study only: the paper that popularised soft-target distillation with temperature, including distilling an ensemble into one model and specialist models for confusable classes."),
  ARX("On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes (Agarwal et al., GKD), arXiv 2306.13649 (Google DeepMind; study only)", "2306.13649", "advanced", "Study only: Generalized Knowledge Distillation trains the student on its own outputs with teacher feedback and supports alternative divergences, addressing train-inference mismatch for autoregressive models."),
  ARX("Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm (Silver et al., AlphaZero), arXiv 1712.01815 (DeepMind; study only)", "1712.01815", "advanced", "Study only: tree search guided by a network trained by self-play, reaching superhuman play in chess, shogi and Go within 24 hours; the clearest example of search plus learning."),
  R("Hugging Face TRL: GKD Trainer documentation", "https://huggingface.co/docs/trl/main/en/gkd_trainer", "docs", "advanced", "An open-source implementation of on-policy distillation with configurable divergence and student-sample ratio, useful for trying the idea on your own models.")],
 L("An apprentice who only reads the master's finished work learns less than one who tries the job and gets corrected. Distillation is the apprenticeship: the small model imitates the large one, ideally on its own attempts. Tree search is the chess player's habit of thinking several moves ahead before a hard move, spending more effort exactly where it pays.",
   ["Pick a teacher and a smaller student; collect prompts that match your traffic.",
    "Train the student to match the teacher's softened distribution, with a temperature and the normal label loss.",
    "Choose the divergence deliberately and, for generation, include the student's own samples with teacher feedback.",
    "At inference, add search for hard decisions: select with UCT, expand, simulate, back up.",
    "Compare cost and accuracy: distilled model alone, with search, and the teacher."],
   "Part 1 fits a single-bump student to a two-bump teacher: forward KL puts its mean at 4.5, between the modes, and reverse KL at 1.5, on one mode; raising temperature from 1 to 2 lifts the smallest class probability from 0.099 to 0.194. Part 2 runs 2,000 UCT simulations on a tiny tree: root visits are L 33, M 1,909 and R 58, so search picks M, whose best child pays 0.9.",
   "e_distill.py",
   ["Distilling only on teacher-written text, so the student never sees its own errors.",
    "Ignoring which divergence is used when the student is much smaller than the teacher.",
    "Adding search without a budget, so latency explodes on easy inputs.",
    "Evaluating the student only on the teacher's outputs instead of on the real task."],
   "Illustrative scenario: a support team distils a large model's ticket classifications into a small model for every request, and keeps the large model with a short search only for tickets where the student's confidence is low.",
   ["Distillation transfers a teacher's behaviour into a cheaper student.",
    "Divergence and whose samples you train on change what the student learns.",
    "Tree search spends inference compute on hard decisions, guided by a bandit rule."],
   """flowchart TD
  T["Teacher model"] --> S["Soft targets at temperature T"]
  ST["Student samples"] --> F["Teacher feedback on student outputs"]
  S --> D["Train student with chosen divergence"]
  F --> D
  D --> M["Small model in production"]
  M --> H{"Hard decision?"}
  H -- yes --> X["Tree search: select by UCT, expand, simulate, back up"]
  H -- no --> A["Answer directly"]""",
   "Flowchart: a teacher's soft targets and teacher feedback on the student's own samples train the student with a chosen divergence; the small model serves production, answering directly on easy inputs and using UCT tree search on hard decisions.")))
