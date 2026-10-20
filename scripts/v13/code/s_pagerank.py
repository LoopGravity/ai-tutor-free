# PageRank by power iteration with damping d = 0.85 (the value Brin and Page report using)
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"], "D": ["C"], "E": ["C", "D"]}
pages = sorted(links); N = len(pages); d = 0.85
pr = {p: 1 / N for p in pages}
for it in range(50):
    new = {p: (1 - d) / N for p in pages}
    for p, outs in links.items():
        for q in outs: new[q] += d * pr[p] / len(outs)
    delta = sum(abs(new[p] - pr[p]) for p in pages); pr = new
    if delta < 1e-9: break
print(f"converged after {it+1} iterations")
print({p: round(v, 3) for p, v in sorted(pr.items(), key=lambda x: -x[1])})
# a query combines an IR score from the inverted index with PageRank
ir = {"A": 0.9, "C": 0.6, "D": 0.8}
blend = {p: round(0.7 * ir[p] + 0.3 * pr[p] / max(pr.values()), 3) for p in ir}
print("ranked results:", sorted(blend.items(), key=lambda x: -x[1]))
