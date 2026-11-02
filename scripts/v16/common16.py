"""Shared helpers for the v16 Research Frontier track (DAIR.AI roundup, Oct 26 - Nov 1 2026)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v10"))
from helpers10 import R, Q, T, SUBJ, C  # noqa: F401
CODE = os.path.join(os.path.dirname(__file__), "code")
def code(name): return open(os.path.join(CODE, name)).read()

# Metadata checked against each paper's arXiv abstract page (see scripts/v16/verify_papers.py and docs/research_verification.json).
PAPERS = {
 "2610.34577": dict(title="Rethinking Verification in Agent Harnesses", authors="Zhengxin Zhang, Erkang Zhu, Yin Lin, Claire Cardie, Bolin Ding, Jingren Zhou", submitted="2026-10-25"),
 "2610.32813": dict(title="HarnessMM: Recursive Self-Improvement for Harness Token Efficiency", authors="Yuhua Jiang, Chang Xu, Feifei Gao, Li Zhao", submitted="2026-10-23"),
 "2610.35966": dict(title="EMMA: Structured Episodic Memory for Multi-Agent Workflow Synthesis", authors="Ruijia Niu, Kaiwen Liu, Rose Yu, Kristina Klinkner", submitted="2026-10-25"),
 "2610.35959": dict(title="AgentBaton: Efficient Model Collaboration in Agentic Tasks", authors="Junlong Li, Jindong Jiang, Yonggan Fu, Jiarui Yao, Hanrong Ye, Wonmin Byeon, Peter Belcak, Hao Zhang, Pavlo Molchanov", submitted="2026-10-25"),
 "2610.37741": dict(title="Agentic Backdoors via Pretraining Poisoning", authors="Xinyan Hu, Pingbang Hu, Chloe Loughridge, Xuanli He, Nicholas Carlini, Matthew Jagielski, Javier Rando, Yiming Zhang", submitted="2026-10-27"),
 "2610.36449": dict(title="A Heart Means Recursion: Exploring Visual Meaning and Communication in VLMs", authors="Alexa R. Tartaglini, Zhengxuan Wu, Thaddäus Wiedemer, Martin Wattenberg, Been Kim, Yuxuan Li", submitted="2026-10-27"),
 "2610.35868": dict(title="Retriever-Free Retrieval: Navigating Documents with Decision Models", authors="Chao Wan, Paul Jünger, Beixi Du, Bodong Liu, Navaneetha Krishnan, Kilian Q. Weinberger", submitted="2026-10-26"),
 "2610.32318": dict(title="System One models Are Not Better Rerankers", authors="Michael Dinzinger, Kanishka Ghosh Dastidar, Michael Granitzer", submitted="2026-10-23"),
 "2610.40564": dict(title="Training Foundation Models with a Single Algorithm", authors="Yuda Song, Alvin Zhang, Fahim Tajwar, Daman Arora, Jeff Schneider, Daniel Khashabi, Ruslan Salakhutdinov, J. Andrew Bagnell, Aarti Singh, Andrea Zanette", submitted="2026-10-29"),
 "2610.37364": dict(title="EmbeddingGemma 2: Unified and Efficient Multimodal Representations", authors="Henrique Schechter Vera, Sahil Dua, Jovan Andonov, and about 70 co-authors (73 listed on arXiv), ending with Mojtaba Seyedhosseini", submitted="2026-10-27"),
}
VERIFIED_ON = "2026-11-02"   # date the lessons were checked against arXiv
def abs_url(pid): return f"https://arxiv.org/abs/{pid}"
def html_url(pid, sec=None): return f"https://arxiv.org/html/{pid}" + (f"#{sec}" if sec else "")
def pdf_url(pid): return f"https://arxiv.org/pdf/{pid}"

def L(intuition, how, example, codefile, mistakes, enterprise, takeaways, diagram, alt):
    return dict(intuition=intuition, how=how, example=example, mistakes=mistakes, enterprise=enterprise, takeaways=takeaways,
                diagram=diagram, diagramAlt=alt, lang="python", code=code(codefile))

def RF(sid, pid, short, nick, status, notes, title, why, explainer, project, topics, quiz, resources, lesson, results, epi, club, related, study_only=False):
    """Build one research-lesson subject. `results` = [(text, section_anchor, [needles that must appear in that section of the paper])]."""
    p = PAPERS[pid]
    sub = SUBJ(sid, title, why, explainer, project, topics, quiz, resources, lesson)
    sub["lesson"].update(
        paper=dict(id=pid, title=p["title"], authors=p["authors"], submitted=p["submitted"], short=short, abs=abs_url(pid), html=html_url(pid), pdf=pdf_url(pid),
                   verification=status, notes=notes),
        results=[dict(t=t, sec=sec, url=html_url(pid, sec), needles=list(n)) for t, sec, n in results],
        epistemic=dict(established=epi[0], claimed=epi[1], opinion=epi[2]), club=club, related=list(related), research=True)
    if study_only: sub["lesson"]["studyOnly"] = True
    return sub
