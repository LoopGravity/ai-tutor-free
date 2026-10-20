import sys, re, importlib
sys.path.insert(0, __import__("os").path.dirname(__file__))
for m in sys.argv[1:]:
    for s in importlib.import_module(m).S:
        L = s["lesson"]; bad = []
        for t in s["topics"]:
            n = len(t["explainer"].split())
            if not 60 <= n <= 150: bad.append(f"{t['id']}={n}")
        if "case" in L:
            k = len(re.findall(r"[.!?](\s|$)", L["case"]["summary"]))
            if not 2 <= k <= 5: bad.append(f"case sentences {k}")
        for r in s["resources"]:
            if len(r["why"]) <= 60: bad.append("why " + r["url"])
        if len(L["intuition"].split()) < 40: bad.append("intuition")
        if len(L["example"].split()) < 40: bad.append("example")
        if len(L["enterprise"].split()) < 25: bad.append("enterprise")
        if len(L["diagramAlt"]) <= 30: bad.append("alt")
        print(s["id"], "OK" if not bad else bad)
