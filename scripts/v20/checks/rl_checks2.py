"""Seeded behaviour checks of the book's gridworld exercise and toy RLHF / GRPO listings. argv[1]=clone dir, argv[2]=out json.
Run with /workspace/atlas-ml-venv/bin/python (CPU torch)."""
import json, os, random, sys, importlib.util, copy
import numpy as np, torch
CL, OUT = sys.argv[1], sys.argv[2]; R = {}
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(CL, path)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
gw = load("code/ch14/gridworld_solutions.py", "gw")
P = gw.build_P(); Vopt, pi_vi = gw.value_iteration(P)
# optimal action set from exact V*: argmax_a (r + gamma V*(s'))
def optimal_actions(s):
    sc = [sum(p * (r + 0.99 * Vopt[x]) for p, x, r in P[s][a]) for a in range(4)]
    return {a for a in range(4) if abs(sc[a] - max(sc)) < 1e-6}
def path_len(pi, start=0, cap=40):
    s, n = start, 0
    while s != gw.GOAL and n < cap: s = gw.step_logic(s, int(pi[s]))[0]; n += 1
    return n if s == gw.GOAL else None
def frac_optimal(pi): return sum(int(pi[s]) in optimal_actions(s) for s in range(16) if s != gw.GOAL) / 15
def mc_fixed(eps=0.1, gamma=0.99, episodes=8000):
    Q = np.zeros((16, 4)); N = np.zeros((16, 4))
    for _ in range(episodes):
        traj = gw.generate_episode(Q, eps); Gs = [0.0] * len(traj); G = 0.0
        for t in range(len(traj) - 1, -1, -1): G = traj[t][2] + gamma * G; Gs[t] = G
        seen = set()
        for t, (s, a, r) in enumerate(traj):
            if (s, a) in seen: continue
            seen.add((s, a)); N[s, a] += 1; Q[s, a] += (Gs[t] - Q[s, a]) / N[s, a]
    return Q, gw.greedy_pi(Q)
rows = {"value_iteration": [], "mc_book": [], "mc_fixed_first_occurrence": [], "sarsa": [], "q_learning": []}
for seed in range(5):
    for name, fn in (("mc_book", gw.mc_control), ("mc_fixed_first_occurrence", mc_fixed), ("sarsa", gw.sarsa), ("q_learning", gw.q_learning)):
        random.seed(seed); np.random.seed(seed); Q, pi = fn(); rows[name].append((frac_optimal(pi), path_len(pi)))
rows["value_iteration"].append((frac_optimal(pi_vi), path_len(pi_vi)))
R["gridworld_exercise"] = {k: dict(runs=len(v), mean_fraction_of_states_with_an_optimal_action=round(float(np.mean([a for a, _ in v])), 3), start_to_goal_steps=[b for _, b in v]) for k, v in rows.items()}
R["gridworld_exercise"]["note"] = "Optimal path length from state 0 to goal 15 is 6. Fraction = states whose greedy action is among the actions that are optimal under exact V*. 5 seeds each, default hyper-parameters of the listings."
# ---- toy RLHF listings, seeds 0..4
ns = load("code/ch11/rlhf_rloo.py", "rloo")
def run_variant(kind, seed):
    random.seed(seed); torch.manual_seed(seed); np.random.seed(seed)
    pi_ref = ns.make_h(); r = ns.train_reward_model(ns.PREFS)
    if kind == "rloo": h = ns.rlhf(pi_ref, r)
    else:
        g = dict(vars(ns)); exec(open(os.path.join(CL, "code/ch11/rlhf_ppo.py"), encoding="utf-8").read(), g); h = g["rlhf"](pi_ref, r)
    return ns.avg_answer_hits(pi_ref), ns.avg_answer_hits(h)
for kind in ("rloo", "ppo_clip_with_rloo_advantage"):
    res = [run_variant("rloo" if kind == "rloo" else "ppo", s) for s in range(5)]
    R["toy_rlhf_" + kind] = dict(seeds=5, mean_score_ref=round(float(np.mean([a for a, _ in res])), 3), mean_score_after=round(float(np.mean([b for _, b in res])), 3), per_seed=[(round(a, 3), round(b, 3)) for a, b in res],
        note="score = mean count of the answer token '4' per sampled 3-token reply (the listing's own 'human score'); pi_ref here is a randomly initialised network, not an SFT model")
# ---- toy GRPO listing: rule reward after SFT-less start, 3 seeds
sft = open(os.path.join(CL, "code/ch12/sft.py"), encoding="utf-8").read(); grpo = open(os.path.join(CL, "code/ch12/grpo.py"), encoding="utf-8").read()
def run_grpo(seed):
    random.seed(seed); torch.manual_seed(seed)
    g = dict(vars(ns)); exec(sft, g); exec(grpo, g)
    base = ns.make_h(); h = g["grpo"](base)
    mean_r = lambda m: float(np.mean([g["r_rule"](ns.sample_response(m, x)) for x in ns.PROMPTS for _ in range(200)]))
    return mean_r(base), mean_r(h)
res = [run_grpo(s) for s in range(3)]
R["toy_grpo"] = dict(seeds=3, per_seed_mean_rule_reward_before_after=[(round(a, 3), round(b, 3)) for a, b in res], max_possible=2.0)
json.dump(R, open(OUT, "w"), indent=1); print(json.dumps(R, indent=1))
