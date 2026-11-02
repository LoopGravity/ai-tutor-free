# Hierarchical navigation with a MOCK decision model: pure Python, no model, no network.
# "DecisionRAG" idea: judge ALL candidates of one level together (one shared context -> one probability per
# candidate), keep the top-k, expand only their children, repeat. Pruning is irreversible, so budgets lean to recall.
# The mock judge scores word overlap; it only exists so the control flow and the latency formula can be tested.
# To go live, `judge` would call your own Claude, Codex (OpenAI) or Grok client once per LEVEL, all candidates in one prompt.
import math, re

TREE = {  # topic -> {document -> [passages]}
 "films":   {"Memento (film)": ["Leonard Shelby cannot form new memories.", "The story is told in reverse order."],
             "Gladiator (2000 film)": ["Maximus becomes a gladiator.", "The film won five Academy Awards."]},
 "science": {"Photosynthesis": ["Plants convert light into chemical energy."], "Gravity": ["Mass attracts mass."]},
}
DESCRIPTION = {"films": "films movies Memento Gladiator", "science": "science physics plants"}   # what the judge reads per topic

def words(s): return set(re.findall(r"[a-z0-9]+", s.lower()))

def judge(query, items):
    """items: {id: text}. One shared context: every score is relative to the best candidate in the same call."""
    raw = {i: len(words(query) & words(t)) for i, t in items.items()}
    best = max(raw.values()) or 1
    return {i: raw[i] / best for i in items}

def navigate(query, k_topics=1, k_docs=1, r=2):
    calls = 0
    s = judge(query, DESCRIPTION); calls += 1                              # level 1: topics
    topics = sorted(s, key=lambda t: -s[t])[:k_topics]
    docs = {d: d for t in topics for d in TREE[t]}
    s = judge(query, docs); calls += 1                                     # level 2: documents
    keep = sorted(s, key=lambda d: -s[d])[:k_docs]
    passages = {p: p for t in topics for d in keep for p in TREE[t].get(d, [])}
    s = judge(query, passages); calls += 1                                 # level 3: passages
    return sorted(s, key=lambda p: -s[p])[:r], calls

top, calls = navigate("which film has Leonard Shelby in Memento")
print(top, "| judge calls:", calls)
assert top[0].startswith("Leonard") and calls == 3                          # 3 levels -> 3 sequential calls, not one per passage

# Pruning is irreversible: with a budget of one topic, a gold passage under the other topic is gone.
wrong, _ = navigate("plants convert light", k_topics=1)
assert wrong[0].startswith("Plants")
lost, _ = navigate("Mass attracts mass in films", k_topics=1)                # query words pull the judge to 'films'
print("irreversible pruning example ->", lost[:1], "(the gravity passage was never judged)")

# Latency model, paper Eq. 4: T(N) ~ t_req * ceil(log_b N), b children per node, t_req ~ 0.2 s per sequential decision
def latency(n_passages, b=100, t_req=0.2):
    levels = math.ceil(math.log(n_passages, b) - 1e-9)
    return levels, round(levels * t_req, 2)
print("10^9 passages:", latency(10**9), "| 10^6 passages:", latency(10**6))
assert latency(10**9) == (5, 1.0)
print("ok")
