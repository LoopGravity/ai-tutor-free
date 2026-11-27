# A tiny MDP, solved three ways: exact linear solve, iterative policy evaluation, value iteration.
# It also shows a classic implementation bug: zeroing V[s] before summing makes a self-loop read half-built values.
S = [0, 1]; GAMMA = 0.9          # state 2 is terminal with value 0
# P[s][a] = list of (probability, next_state, reward). State 0 can stay put: a self-loop.
P = {0: {"wait": [(0.5, 0, 0.0), (0.5, 1, 0.0)], "go": [(0.2, 0, 0.0), (0.8, 1, 1.0)]},
     1: {"wait": [(1.0, 1, 0.5)],                "go": [(1.0, 2, 2.0)]}}
def val(V, s): return V.get(s, 0.0)       # terminal state 2 is missing from V, so it reads as 0

def q(V, s, a): return sum(p * (r + GAMMA * val(V, s2)) for p, s2, r in P[s][a])

def evaluate_correct(pi, sweeps=400):
    V = {s: 0.0 for s in S}
    for _ in range(sweeps):
        for s in S:
            new = q(V, s, pi[s])          # accumulate into a local first ...
            V[s] = new                    # ... then write once
    return V

def evaluate_buggy(pi, sweeps=400):
    V = {s: 0.0 for s in S}
    for _ in range(sweeps):
        for s in S:
            V[s] = 0.0                    # BUG: erases the old value that a self-loop is about to read
            for p, s2, r in P[s][pi[s]]: V[s] += p * (r + GAMMA * val(V, s2))
    return V

def exact(pi):
    """Solve V = r_pi + gamma * P_pi V directly (2x2 system, Cramer's rule): the ground truth."""
    A = [[1.0, 0.0], [0.0, 1.0]]; b = [0.0, 0.0]
    for s in S:
        for p, s2, r in P[s][pi[s]]:
            b[s] += p * r
            if s2 in S: A[s][s2] -= GAMMA * p
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return {0: (b[0] * A[1][1] - A[0][1] * b[1]) / det, 1: (A[0][0] * b[1] - b[0] * A[1][0]) / det}

def value_iteration(sweeps=400):
    V = {s: 0.0 for s in S}
    for _ in range(sweeps): V = {s: max(q(V, s, a) for a in P[s]) for s in S}
    pi = {s: max(P[s], key=lambda a: q(V, s, a)) for s in S}
    resid = max(abs(V[s] - max(q(V, s, a) for a in P[s])) for s in S)    # Bellman optimality residual
    return V, pi, resid

pi = {0: "go", 1: "go"}
print("exact V^pi        ", {s: round(v, 6) for s, v in exact(pi).items()})
print("correct iteration ", {s: round(v, 6) for s, v in evaluate_correct(pi).items()})
print("buggy iteration   ", {s: round(v, 6) for s, v in evaluate_buggy(pi).items()}, " <- wrong because state 0 has a self-loop")
V, best, resid = value_iteration()
print("optimal V*        ", {s: round(v, 6) for s, v in V.items()}, "policy", best, "Bellman residual", f"{resid:.1e}")
err = max(abs(evaluate_correct(pi)[s] - exact(pi)[s]) for s in S); assert err < 1e-9, err
assert max(abs(evaluate_buggy(pi)[s] - exact(pi)[s]) for s in S) > 0.1       # the bug is visible, not subtle
assert resid < 1e-9 and best == {0: "go", 1: "wait"} and abs(V[1] - 0.5 / (1 - GAMMA)) < 1e-9   # waiting forever at 0.5 beats leaving for 2.0
