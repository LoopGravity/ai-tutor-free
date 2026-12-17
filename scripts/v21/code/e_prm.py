"""Outcome vs process reward for best-of-n selection on arithmetic chains. Pure Python, deterministic.
A 'solution' is a list of steps 'a op b = c'. An outcome reward checks only the final answer; a process reward checks every step.
Toy only: the published comparisons (Lightman et al. 2023, Uesato et al. 2022) use learned reward models on MATH and GSM8K."""
import random
rng = random.Random(0)

def make_problem():
    nums = [rng.randint(2, 9) for _ in range(4)]
    return nums, ((nums[0] + nums[1]) * nums[2]) - nums[3]

def sample_solution(nums, p_err=0.25):              # a sloppy solver: each step can be wrong; two errors can cancel
    a, b, c, d = nums; steps = []
    s1 = a + b + (rng.choice((-1, 1)) if rng.random() < p_err else 0); steps.append((a, "+", b, s1))
    s2 = s1 * c + (rng.choice((-c, c)) if rng.random() < p_err else 0); steps.append((s1, "*", c, s2))
    s3 = s2 - d + (rng.choice((-1, 1)) if rng.random() < p_err else 0); steps.append((s2, "-", d, s3))
    return steps

def correct_step(x, op, y, z): return {"+": x + y, "*": x * y, "-": x - y}[op] == z
def outcome_reward(steps, answer): return 1.0 if steps[-1][3] == answer else 0.0
def process_reward(steps, answer):                   # PRM-style: probability-like product over steps (here exact checks)
    score = 1.0
    for st in steps: score *= 1.0 if correct_step(*st) else 0.0
    return score * outcome_reward(steps, answer)

def best_of_n(nums, answer, n, scorer):
    cands = [sample_solution(nums) for _ in range(n)]
    return max(cands, key=lambda c: scorer(c, answer))

stats = {"outcome": [0, 0], "process": [0, 0]}         # [final answer right, every step right]
P = 300
for _ in range(P):
    nums, ans = make_problem()
    for name, sc in (("outcome", outcome_reward), ("process", process_reward)):
        sol = best_of_n(nums, ans, 8, sc)
        stats[name][0] += sol[-1][3] == ans; stats[name][1] += all(correct_step(*s) for s in sol)
for k, (fa, allok) in stats.items():
    print(f"best-of-8 with {k:7} reward: final answer right {fa}/{P}, all steps right {allok}/{P}")
# Lucky cancellations: right answer, wrong reasoning. Outcome reward cannot tell them apart.
lucky = 0
for _ in range(2000):
    nums, ans = make_problem(); s = sample_solution(nums)
    lucky += outcome_reward(s, ans) == 1.0 and not all(correct_step(*x) for x in s)
print(f"single samples with the right answer but a wrong step: {lucky}/2000")
assert stats["process"][1] >= stats["outcome"][1] and lucky > 0
