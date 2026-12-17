import sys, re, importlib, os
sys.path.insert(0, os.path.dirname(__file__))
ok = True
for m in sys.argv[1:]:
    for s in importlib.import_module(m).S:
        L = s["lesson"]; bad = []
        for t in s["topics"]:
            n = len(t["explainer"].split())
            if not 60 <= n <= 150: bad.append(f"{t['id']}={n}")
            if sum(1 for x in t["subtopics"] if x.get("text")) < 2: bad.append("subs " + t["id"])
        if "case" in L:
            k = len(re.findall(r"[.!?](\s|$)", L["case"]["summary"]))
            if not 2 <= k <= 5: bad.append(f"case sentences {k}")
        else:
            if not L["enterprise"].startswith("Illustrative scenario"): bad.append("illustrative")
        for r in s["resources"]:
            if len(r["why"]) <= 60: bad.append("why " + r["url"])
            if not r["url"].startswith("https://"): bad.append("url " + r["url"])
        if len({r["url"] for r in s["resources"]}) != len(s["resources"]): bad.append("dup resource")
        if len(s["topics"]) < 3: bad.append("topics<3")
        if len(s["quiz"]) < 3: bad.append("quiz<3")
        for q in s["quiz"]:
            if not q.get("why") or q["answer"] not in range(len(q["choices"])): bad.append("quiz " + q["q"][:30])
        if len(s["resources"]) < 3: bad.append("res<3")
        if len(L["how"]) < 3 or len(L["mistakes"]) < 3 or len(L["takeaways"]) < 3: bad.append("lists")
        if len(L["intuition"].split()) < 40: bad.append("intuition")
        if len(L["example"].split()) < 40: bad.append("example")
        if len(L["enterprise"].split()) < 25: bad.append("enterprise")
        if len(L["diagramAlt"]) <= 30: bad.append("alt")
        if not L["diagram"].startswith(("flowchart", "sequenceDiagram", "graph", "stateDiagram")): bad.append("diagram")
        if L.get("lang") != "python" or not L.get("code"): bad.append("code")
        blob = str(s).lower()
        for w in ("gemini", "vertex", "google ai studio", "openrouter", "kimi", "minimax", "fugu", "ollama", "cursor"):
            if w in blob: bad.append("forbidden " + w)
        print(s["id"], "OK" if not bad else bad); ok &= not bad
sys.exit(0 if ok else 1)
