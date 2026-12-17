"""Shared helpers for v21 lessons: same lesson bar and rotating quiz helper as v20, code read from scripts/v21/code."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v20"))
from common20 import R, Q, T, SUBJ, C  # noqa: F401
CODE = os.path.join(os.path.dirname(__file__), "code")
def code(name): return open(os.path.join(CODE, name)).read()
def L(intuition, how, example, codefile, mistakes, enterprise, takeaways, diagram, alt):
    return dict(intuition=intuition, how=how, example=example, mistakes=mistakes, enterprise=enterprise,
                takeaways=takeaways, diagram=diagram, diagramAlt=alt, lang="python", code=code(codefile))
ARX = lambda t, n, lvl, why, kind="paper": R(t, f"https://arxiv.org/abs/{n}", kind, lvl, why)
SB = R("Sutton and Barto, Reinforcement Learning: An Introduction, 2nd edition (course PDF hosted by CMU)", "https://www.andrew.cmu.edu/course/10-703/textbook/BartoSutton.pdf", "book", "intro",
       "The reference text. Chapter 2 covers bandits and the UCB rule (equation 2.10); chapter 11 has Baird's counterexample and the deadly triad, which the code in these lessons reproduces exactly.")
