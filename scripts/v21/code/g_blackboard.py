"""Two ways for agents to coordinate: a shared blackboard with a controller, and private mailboxes. Pure Python, deterministic; the 'agents' are scripted functions."""
from collections import deque

class Blackboard:
    def __init__(self): self.facts, self.log = {}, []
    def post(self, who, key, value):
        if key in self.facts: self.log.append(f"{who}: '{key}' already posted by {self.facts[key][0]}, skipped"); return False
        self.facts[key] = (who, value); self.log.append(f"{who} posted {key}"); return True

# Knowledge sources: each declares what it needs and what it produces. The controller picks one that can run.
KS = [
    ("planner",   [],                       "subquestions", lambda f: ["pricing", "security"]),
    ("pricing",   ["subquestions"],         "pricing_notes", lambda f: "vendor X: $2/seat"),
    ("security",  ["subquestions"],         "security_notes", lambda f: "vendor X: SOC 2 report available"),
    ("critic",    ["pricing_notes", "security_notes"], "critique", lambda f: "ok" if "SOC 2" in f["security_notes"][1] else "missing security"),
    ("writer",    ["critique"],             "answer", lambda f: f"Recommend X ({f['pricing_notes'][1]}; {f['security_notes'][1]})"),
]
def run_blackboard(max_steps=10):
    bb = Blackboard()
    for step in range(max_steps):
        ready = [k for k in KS if k[2] not in bb.facts and all(n in bb.facts for n in k[1])]
        if not ready: break
        name, needs, out, fn = ready[0]                       # controller policy: first ready source (deterministic)
        bb.post(name, out, fn(bb.facts))
        if "answer" in bb.facts: break
    return bb, step + 1
bb, steps = run_blackboard()
print("blackboard answer:", bb.facts["answer"][1], f"({steps} controller steps)")
assert bb.post("pricing", "pricing_notes", "dup") is False         # write-once keys stop two agents clobbering each other

# Mailboxes: each agent only sees messages addressed to it; a router delivers. Good for privacy and clear ownership.
class Bus:
    def __init__(self): self.boxes, self.delivered = {}, 0
    def send(self, to, msg): self.boxes.setdefault(to, deque()).append(msg); self.delivered += 1
    def recv(self, who): return self.boxes.get(who, deque()).popleft() if self.boxes.get(who) else None
bus = Bus(); bus.send("pricing", {"from": "planner", "ask": "price of X"}); bus.send("security", {"from": "planner", "ask": "SOC 2 for X?"})
for who, reply in (("pricing", "$2/seat"), ("security", "SOC 2 available")):
    m = bus.recv(who); bus.send(m["from"], {"from": who, "answer": reply})
got = [bus.recv("planner") for _ in range(2)]
print("planner mailbox:", [g["answer"] for g in got], "| messages:", bus.delivered)
assert bus.recv("pricing") is None and len(got) == 2               # nobody can read another agent's box
# Cost model to reason about: a blackboard read is one shared context; N agents broadcasting to each other is N*(N-1) messages.
for n in (3, 5, 10): print(f"{n} agents all-to-all: {n*(n-1)} messages per round; via one blackboard: {n} writes + {n} reads")
