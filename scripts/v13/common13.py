"""Shared helpers for the v13 System Design & Distributed Systems track."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v10"))
from helpers10 import R, Q, T, SUBJ, C  # noqa: F401
CODE = os.path.join(os.path.dirname(__file__), "code")
def code(name): return open(os.path.join(CODE, name)).read()
def L(intuition, how, example, codefile, mistakes, enterprise, takeaways, diagram, alt, widget=None):
    d = dict(intuition=intuition, how=how, example=example, mistakes=mistakes, enterprise=enterprise,
             takeaways=takeaways, diagram=diagram, diagramAlt=alt)
    if codefile: d.update(lang="python", code=code(codefile))
    else: d["conceptual"] = True
    if widget: d["widget"] = widget
    return d
# frequently reused, verified resources
DDIA = R("Designing Data-Intensive Applications (Martin Kleppmann) — book site", "https://dataintensive.net/", "book", "intermediate", "The standard text on replication, partitioning, transactions, consistency and stream processing; most chapters of this track map onto one of its chapters.")
PRIMER = R("The System Design Primer (Donne Martin)", "https://github.com/donnemartin/system-design-primer", "guide", "intro", "Free, community-maintained guide with building blocks, back-of-the-envelope tables and worked interview-style designs; a good map before going deeper.")
NEO = R("System Design Newsletter (Neo Kim)", "https://newsletter.systemdesign.one/", "newsletter", "intermediate", "Neo Kim's newsletter of real-world case studies (Kafka, Google Docs, WhatsApp, Uber and more); the source of this track's case-study list.")
