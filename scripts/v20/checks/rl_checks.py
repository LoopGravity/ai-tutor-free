"""Measured checks of dipeshgautam2012/rl-book-project (clone given as argv[1]); writes JSON to argv[2].
Run with /workspace/atlas-ml-venv/bin/python (numpy + torch CPU). No network, no paid API."""
import json, math, os, py_compile, random, re, sys, tempfile, itertools
import numpy as np
CL = sys.argv[1]; OUT = sys.argv[2]; R = {}
def src(p): return open(os.path.join(CL, p), encoding="utf-8").read()
# ---- A. first-visit Monte Carlo: the book's backward loop with a `seen` set keeps the LAST visit (issue #2 in the repo)
def run_mc(fn_name, files, G_env, fix=False):
    ns = {"random": random}
    for f in files: exec(src(f), {**ns, "__name__": "x"}, ns) if False else exec(src(f).split('if __name__')[0], ns)
    ns["STATES"], ns["ACTIONS"] = ["S"], [0]
    ns["generate_episode"] = lambda pi: [("S", 0, 1.0)] * G_env   # 10 identical visits, reward 1 each
    random.seed(0)
    Q, _ = ns[fn_name]({"S": 0}, gamma=1.0, max_episodes=1)
    return Q["S"][0]
# Q after one episode = (G - Q0)/1 + Q0 = G whatever Q0 was, so Q is exactly the return that was used
R["mc_first_visit_bug"] = dict(
    expected_return_at_first_visit=10.0,
    book_mc_q_prediction_first_visit=run_mc("mc_q_prediction_first_visit", ["code/ch04/mc_q_prediction.py"], 10),
    book_mc_q_prediction_every_visit_one_episode_mean=run_mc("mc_q_prediction_every_visit", ["code/ch04/mc_q_prediction.py"], 10),
    note="With 10 identical visits, reward +1 and gamma=1 the first-visit return is 10. The listing returns 1 (the return from the last visit); every-visit gives the mean of 10..1 = 5.5.")
# same loop shape appears in mc_es and on_policy_mc_control
def seen_loop_returns(episode, gamma):
    G, seen, out = 0.0, set(), {}
    for t in range(len(episode) - 1, -1, -1):
        s, a, r = episode[t]; G = r + gamma * G
        if (s, a) in seen: continue
        seen.add((s, a)); out[(s, a)] = G
    return out
def fixed_first_visit(episode, gamma):
    Gs, G = [0.0] * len(episode), 0.0
    for t in range(len(episode) - 1, -1, -1): G = episode[t][2] + gamma * G; Gs[t] = G
    out = {}
    for t, (s, a, r) in enumerate(episode): out.setdefault((s, a), Gs[t])
    return out
ep = [("S", 0, 1.0)] * 10
R["mc_first_visit_bug"]["seen_loop_value"] = seen_loop_returns(ep, 1.0)[("S", 0)]
R["mc_first_visit_bug"]["fixed_forward_first_occurrence_value"] = fixed_first_visit(ep, 1.0)[("S", 0)]
for f in ("code/ch04/mc_es.py", "code/ch04/on_policy_mc_control.py", "code/ch04/mc_q_prediction.py"):
    R["mc_first_visit_bug"].setdefault("files_with_seen_pattern_in_backward_loop", []).append(f) if "seen = set()" in src(f) and "range(len(episode) - 1, -1, -1)" in src(f) else None
# ---- B. the GRPO KL term: gradient of (1/G) sum [log pi_theta(y_i) - log pi_ref(y_i)] on FIXED samples
def softmax(z): m = max(z); e = [math.exp(v - m) for v in z]; s = sum(e); return [v / s for v in e]
def kl(p, q): return sum(pi * math.log(pi / qi) for pi, qi in zip(p, q))
theta = [0.4, -0.2, 0.9]; ref = softmax([0.0, 0.5, -0.3]); pi = softmax(theta); n = len(theta)
def score(y): return [(1.0 if j == y else 0.0) - pi[j] for j in range(n)]          # grad_theta log pi(y)
exp_k1 = [sum(pi[y] * score(y)[j] for y in range(n)) for j in range(n)]              # E_{y~pi}[grad of book's per-sample term]
exp_k3 = [sum(pi[y] * (1 - ref[y] / pi[y]) * score(y)[j] for y in range(n)) for j in range(n)]   # k3 = r - 1 - log r, r = ref/pi
def num_grad(f, th, h=1e-6):
    g = []
    for j in range(len(th)):
        a = list(th); b = list(th); a[j] += h; b[j] -= h; g.append((f(a) - f(b)) / (2 * h))
    return g
true_fwd = num_grad(lambda t: kl(softmax(t), ref), theta)      # grad KL(pi_theta || pi_ref)
true_rev = num_grad(lambda t: kl(ref, softmax(t)), theta)      # grad KL(pi_ref || pi_theta)
r4 = lambda v: [round(x, 6) for x in v]
R["grpo_kl_term"] = dict(pi=r4(pi), pi_ref=r4(ref), true_grad_KL_pi_to_ref=r4(true_fwd), true_grad_KL_ref_to_pi=r4(true_rev),
    expected_grad_book_term_k1_fixed_samples=r4(exp_k1), expected_grad_k3_fixed_samples=r4(exp_k3),
    note="Exact enumeration over 3 outcomes. The book's per-sample term log pi_theta(y)-log pi_ref(y), differentiated with the samples held fixed, has expected gradient 0 at theta=theta_old and never depends on pi_ref; the k3 term (pi_ref/pi - log(pi_ref/pi) - 1) has an expected gradient equal to the gradient of KL(pi_ref||pi_theta), not of KL(pi_theta||pi_ref).")
# ---- C. DP code vs an independent reference on random MDPs, with and without self-transitions
import importlib.util
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(CL, path)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
vi = load("code/ch03/value_iteration.py", "vi"); pim = load("code/ch03/policy_iteration.py", "pim")
class NoConv(Exception): pass
def pi_limited(P, nS, nA, term, gamma, limit=60):
    n = {"k": 0}; orig = pim.policy_improvement
    def wrap(*a, **k):
        n["k"] += 1
        if n["k"] > limit: raise NoConv()
        return orig(*a, **k)
    pim.policy_improvement = wrap
    try: return pim.policy_iteration(P, nS, nA, term, gamma=gamma, eps=1e-10)[0]
    except NoConv: return None
    finally: pim.policy_improvement = orig
def make_mdp(rng, self_loops):
    nS, nA = 6, 3; term = {5}; P = {s: {a: [] for a in range(nA)} for s in range(nS)}
    for s in range(nS):
        for a in range(nA):
            if s in term: P[s][a] = [(1.0, s, 0.0)]; continue
            pool = [x for x in range(nS) if self_loops or x != s]
            probs = rng.dirichlet(np.ones(3)); nxt = rng.choice(pool, size=3, replace=False)
            P[s][a] = [(float(p), int(x), float(rng.normal())) for p, x in zip(probs, nxt)]
    return nS, nA, term, P
def ref_vi(nS, nA, term, P, gamma):
    V = np.zeros(nS)
    for _ in range(20000):
        Vn = V.copy()
        for s in range(nS):
            if s in term: continue
            Vn[s] = max(sum(p * (r + gamma * V[x]) for p, x, r in P[s][a]) for a in range(nA))
        if np.max(abs(Vn - V)) < 1e-13: break
        V = Vn
    return V
def fixed_policy_evaluation(P, policy, V, nS, term, gamma, eps):
    while True:
        d = 0.0
        for s in range(nS):
            if s in term: continue
            v = V[s]; a = policy[s]
            V[s] = sum(p * (r + gamma * V[x]) for p, x, r in P[s][a]); d = max(d, abs(v - V[s]))
        if d < eps: break
    return V
dp = {}
for label, sl in (("no_self_transitions", False), ("with_self_transitions", True)):
    rng = np.random.default_rng(1); trials = 20; e_vi = []; e_pi = []; nonconv = 0; e_fix = []
    for _ in range(trials):
        nS, nA, term, P = make_mdp(rng, sl); gamma = 0.9; V = ref_vi(nS, nA, term, P, gamma)
        e_vi.append(float(np.max(abs(vi.value_iteration(P, nS, nA, term, gamma=gamma, eps=1e-12)[0] - V))))
        v2 = pi_limited(P, nS, nA, term, gamma)
        if v2 is None: nonconv += 1
        else: e_pi.append(float(np.max(abs(np.asarray(v2) - V))))
        orig_eval = pim.policy_evaluation; pim.policy_evaluation = fixed_policy_evaluation_wrapper = (lambda P_, pol, V_, nS_, t_, g_=gamma, e_=1e-10: fixed_policy_evaluation(P_, pol, V_, nS_, t_, g_, e_))
        try: v3 = pim.policy_iteration(P, nS, nA, term, gamma=gamma, eps=1e-10)[0]; e_fix.append(float(np.max(abs(np.asarray(v3) - V))))
        finally: pim.policy_evaluation = orig_eval
    dp[label] = dict(trials=trials, value_iteration_max_abs_err=max(e_vi), policy_iteration_book_non_converged=nonconv, policy_iteration_book_max_abs_err_when_converged=(max(e_pi) if e_pi else None), policy_iteration_with_local_accumulator_max_abs_err=max(e_fix))
R["dp_vs_reference"] = dict(by_family=dp, cause="policy_evaluation sets V[s] = 0.0 and then accumulates into V[s]; when a transition leads back to s the backup reads the half-built value instead of the old V[s]. Self-transitions on non-terminal states are common (a gridworld wall), the book's 3-state toy has none.",
    method="random 6-state 3-action MDPs, gamma 0.9, terminal state 5; reference = independent value iteration to 1e-13; 'non_converged' = more than 60 improvement rounds")
# ---- D. syntax check of every code file
bad = []
for root, _, fs in os.walk(os.path.join(CL, "code")):
    for f in fs:
        if f.endswith(".py"):
            try: py_compile.compile(os.path.join(root, f), cfile=os.path.join(tempfile.gettempdir(), "x.pyc"), doraise=True)
            except py_compile.PyCompileError as e: bad.append(os.path.relpath(os.path.join(root, f), CL) + ": " + str(e).strip().splitlines()[-1][:120])
R["python_syntax_errors"] = sorted(bad)
q_files = [os.path.relpath(os.path.join(r, f), CL) for r, _, fs in os.walk(os.path.join(CL, "code")) for f in fs if f.endswith(".py") and re.search(r"\w ?\?[ =]", open(os.path.join(r, f), encoding="utf-8").read())]
R["files_with_literal_question_marks_where_symbols_were_lost"] = sorted(q_files)
# ---- E. markdown citation holes: '()' or '( ; see also ; )' where a citation key was dropped
holes = 0; hole_files = {}
for r, _, fs in os.walk(os.path.join(CL, "md")):
    for f in fs:
        if f.endswith(".md"):
            t = open(os.path.join(r, f), encoding="utf-8").read(); k = len(re.findall(r"\(\s*(?:;\s*see also\s*;?\s*)?\)", t)) + len(re.findall(r"\(\s*;[^)]*\)", t))
            if k: hole_files[os.path.relpath(os.path.join(r, f), CL)] = k; holes += k
R["markdown_empty_citation_parentheses"] = dict(total=holes, by_file=hole_files)
json.dump(R, open(OUT, "w"), indent=1, ensure_ascii=False); print(json.dumps(R, indent=1, ensure_ascii=False)[:3500])
