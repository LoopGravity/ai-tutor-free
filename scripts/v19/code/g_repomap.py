# A repository map: signatures (not bodies) of the files that matter most for THIS task, inside a token budget.
# Parse with ast, link "uses" to "defines", rank with personalised PageRank, render until the budget is spent.
import ast, re

REPO = {
 "shop/models.py":   "class Item:\n    def __init__(self, price): self.price = price\nclass Cart:\n    def add(self, item): ...\n    def items(self): ...\n",
 "shop/pricing.py":  "from shop.models import Cart\ndef subtotal(cart: Cart) -> float: ...\ndef apply_discount(amount: float, code: str) -> float: ...\n",
 "shop/tax.py":      "def add_tax(amount: float, rate: float = 0.08) -> float: ...\n",
 "shop/checkout.py": "from shop import pricing, tax\ndef checkout_total(cart, code=''):\n    t = tax.add_tax(pricing.subtotal(cart))\n    return pricing.apply_discount(t, code)\n",
 "shop/api.py":      "from shop.checkout import checkout_total\ndef post_checkout(request): return checkout_total(request.cart)\n",
 "shop/auth.py":     "def login(user, password): ...\ndef logout(session): ...\n",
 "shop/legacy.py":   "def broken(:\n",                                   # does not parse: skipped, not fatal
}

def sig(n):
    if isinstance(n, ast.FunctionDef): return f"def {n.name}({ast.unparse(n.args)})" + (f" -> {ast.unparse(n.returns)}" if n.returns else "")
    return f"class {n.name}"

def parse(repo):
    defs, uses, skipped = {}, {}, []
    for path, src in repo.items():
        try: tree = ast.parse(src)
        except SyntaxError: skipped.append(path); continue
        defs[path] = [(sig(n), n.name) for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))]
        uses[path] = {x.id for x in ast.walk(tree) if isinstance(x, ast.Name)} | {x.attr for x in ast.walk(tree) if isinstance(x, ast.Attribute)}
    return defs, uses, skipped

def words(text): return {w.lower() for w in re.findall(r"[A-Za-z][a-z]+|[A-Z]+(?![a-z])", text.replace("_", " "))}

def rank(defs, uses, task, d=0.85, rounds=60):
    owner = {name: p for p, ds in defs.items() for _, name in ds}
    edges = {p: [owner[u] for u in uses[p] if u in owner and owner[u] != p] for p in defs}
    bias = {p: 1 + 10 * len(words(task) & (words(p) | {w for _, n in defs[p] for w in words(n)})) for p in defs}
    tot = sum(bias.values()); bias = {p: b / tot for p, b in bias.items()}; score = dict(bias)
    for _ in range(rounds):
        nxt = {p: (1 - d) * bias[p] for p in defs}
        for p, out in edges.items():
            for t in out: nxt[t] += d * score[p] / len(out)
        score = nxt
    return sorted(score.items(), key=lambda kv: -kv[1])

def render(defs, ranked, budget):
    out, used = [], 0
    for p, _ in ranked:
        block = p + ":\n" + "\n".join("  " + s for s, _ in defs[p]); cost = len(block) // 4        # ~4 characters per token: an estimate
        if used + cost > budget: continue
        out.append(block); used += cost
    return "\n".join(out), used

defs, uses, skipped = parse(REPO)
for task in ("The discount code is applied after tax in checkout totals", "Users get logged out after login with a long password"):
    ranked = rank(defs, uses, task); z = sum(v for _, v in ranked)
    print("task:", task); print("  ranking:", ", ".join(f"{p.split('/')[1]} {v / z:.2f}" for p, v in ranked[:4]))
    text, used = render(defs, ranked, budget=60); print(f"  map: ~{used} of 60 tokens, shown: {[b.split(':')[0] for b in text.split(chr(10)) if b.endswith(':')]}")
print("\nthe map for task 1:\n" + render(defs, rank(defs, uses, "discount after tax in checkout"), 60)[0]); print("\nskipped (did not parse):", skipped)
