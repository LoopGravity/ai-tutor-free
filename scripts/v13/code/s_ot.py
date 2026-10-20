# Operational transformation for Google Docs' example: "EASY AS 123" edited concurrently by John and Luiz
def apply(doc, op):
    kind, pos, arg = op
    return doc[:pos] + arg + doc[pos:] if kind == "ins" else doc[:pos] + doc[pos + arg:]
def transform(op, against):
    """Shift op so it applies after 'against' (only insert-vs-* shown; real OT handles every pair)."""
    kind, pos, arg = op; k2, p2, a2 = against
    if k2 == "ins" and p2 <= pos: return (kind, pos + len(a2), arg)
    if k2 == "del" and p2 < pos: return (kind, max(p2, pos - a2), arg)
    return op
start = "EASY AS 123"
john = ("del", 8, 3)                 # delete "123" (0-based index 8)
john2 = ("ins", 8, "ABC")            # insert "ABC"
luiz = ("ins", 0, "IT'S ")            # Luiz types at the start, unaware of John
luiz_doc = apply(start, luiz)
naive = apply(apply(luiz_doc, john), john2)
fixed = apply(apply(luiz_doc, transform(john, luiz)), transform(john2, luiz))
print("Luiz applies John's ops naively :", naive)
print("Luiz applies transformed ops    :", fixed)
john_doc = apply(apply(start, john), john2)
print("John applies Luiz's op          :", apply(john_doc, transform(luiz, john2)))
