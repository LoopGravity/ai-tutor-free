"""Shared helpers for the v19 'Agentic AI from Scratch' review lessons."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v10"))
from helpers10 import R, Q, T, SUBJ, C  # noqa: F401
CODE = os.path.join(os.path.dirname(__file__), "code")
def code(name): return open(os.path.join(CODE, name)).read()
def L(intuition, how, example, codefile, mistakes, enterprise, takeaways, diagram, alt):
    d = dict(intuition=intuition, how=how, example=example, mistakes=mistakes, enterprise=enterprise,
             takeaways=takeaways, diagram=diagram, diagramAlt=alt)
    d.update(lang="python", code=code(codefile))
    return d
AAFS_URL = "https://github.com/Ramakm/agentic-ai-from-scratch"
AAFS = R("Agentic AI from Scratch (Ramakrushna Mohapatra), MIT licence", AAFS_URL, "repo", "intro",
         "Free, MIT-licensed course that builds agents with the standard library and a scripted model; 137 lessons are live with offline tests, 26 are still planned. The Atlas v19 review explains what to trust and what to double-check.")
