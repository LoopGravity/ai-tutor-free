"""Shared helpers for the v18 System Design Primer review lessons."""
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
PRIMER = R("The System Design Primer (Donne Martin)", "https://github.com/donnemartin/system-design-primer", "guide", "intro",
           "Free, widely read guide with building blocks, back-of-the-envelope tables, eight worked designs and Anki decks; the Atlas v18 review explains what is still sound and what is dated.")
WAF = R("Azure Well-Architected Framework: define reliability targets", "https://learn.microsoft.com/en-us/azure/well-architected/reliability/metrics", "docs", "intermediate",
        "Microsoft's guidance on SLOs versus SLAs, composite targets as a product of dependencies, and which components belong in the calculation; directly usable for Azure design reviews.")
DDIA = R("Designing Data-Intensive Applications (Martin Kleppmann) — book site", "https://dataintensive.net/", "book", "intermediate",
         "The standard text on replication, partitioning, transactions, consistency and stream processing; most chapters of this track map onto one of its chapters.")
