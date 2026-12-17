"""v21 checks: five new levels and sixteen lessons render on desktop and mobile (diagram svg without Syntax error, code, related links, quiz, topics, resources),
reverse and orphan links, IR-book DOI fallback, moved vLLM URL, pip labels, reel courses on the Free page, the new path, no overflow, no console errors,
no forbidden names; screenshots 60-66 with --shots."""
import asyncio, sys, json, re
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path("/workspace/ai-learning-atlas"); URL = f"file://{ROOT}/index.html"; SS = str(ROOT / "docs/screenshots") + "/"
sys.path.insert(0, str(ROOT / "scripts/v21")); import extras21 as X
cur = json.loads((ROOT / "data/curriculum.json").read_text())
NEW = X.NEW_IDS
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
REV = [("g-multi", "g-blackboard"), ("m-rltd", "m-rlapprox"), ("e-rlhf", "e-gae"), ("sd-ratelimit", "sd-tenancy"), ("d-quality", "d-pipeline"), ("a-mlsys", "a-plat"), ("g-org", "a-org")]
OV = "[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length"
async def run(b, vp, label):
    ctx = await b.new_context(viewport=vp, is_mobile=label == "mobile", has_touch=label == "mobile"); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    await pg.goto(URL + "#/"); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()")
    r, bad = {}, []; ov = 0
    for tid, lid, lname, ids in X.LEVELS:
        await pg.evaluate(f"location.hash='#/track/{tid}'"); await pg.wait_for_timeout(900)
        tt = await pg.evaluate("document.querySelector('#content').innerText"); nsub = sum(len(l["subjects"]) for t in cur["tracks"] if t["id"] == tid for l in t["levels"])
        n = await pg.evaluate("document.querySelectorAll('#content .subject').length")
        r["level_" + tid] = lname.split(":")[0] in tt and n == nsub; ov += await pg.evaluate(OV)
        if not r["level_" + tid]: bad.append(f"level {tid} n={n}/{nsub}")
    for sid in NEW:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(1600)
        t = await pg.evaluate("document.querySelector('#content').innerText"); s = ALL[sid]
        ok = dict(title=s["title"][:30] in t, svg=await pg.evaluate("(()=>{const v=[...document.querySelectorAll('#sec-diagram svg')]; return v.length>0 && !v.some(s=>/Syntax error/i.test(s.textContent))})()"),
                  code=await pg.evaluate("document.querySelectorAll('#content pre').length>0"), related=await pg.evaluate("document.querySelectorAll('#content .related a[href^=\"#/lesson/\"]').length>=4"),
                  case=(await pg.evaluate("document.querySelectorAll('#sec-enterprise .case').length")) == (1 if "case" in s["lesson"] else 0),
                  quiz="quiz" in t.lower(), topics=all(tp["title"][:20] in t for tp in s["topics"]), resources=all(x["title"][:25] in t for x in s["resources"]))
        r[sid] = all(ok.values())
        if not r[sid]: bad.append(sid + ":" + ",".join(k for k, v in ok.items() if not v))
        ov += await pg.evaluate(OV)
    for old, new in REV:
        await pg.evaluate(f"location.hash='#/lesson/{old}'"); await pg.wait_for_timeout(600)
        if not await pg.evaluate(f"!!document.querySelector('#content .related a[href=\"#/lesson/{new}\"]')"): bad.append(f"reverse {old}->{new}")
    for sid, needle in (("sd-searchidx", "doi.org/10.1017/CBO9780511809071"), ("f-econ", "docs.vllm.ai/en/latest/benchmarking/cli/"), ("m-transformer", "pip install torch")):
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(700)
        if needle not in await pg.evaluate("document.querySelector('#content').innerHTML"): bad.append(f"{sid} missing {needle}")
    await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(800)
    ft = await pg.evaluate("document.querySelector('#content').innerText")
    miss = [c["title"] for c in X.COURSES if c["title"][:28] not in ft]; r["courses"] = not miss
    if miss: bad.append("courses missing: " + "; ".join(miss[:4]))
    ov += await pg.evaluate(OV)
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path"] = X.PATH["title"] in await pg.evaluate("document.getElementById('content').textContent")
    if not r["path"]: bad.append("path")
    r["console"] = [e for e in errs if "favicon" not in e.lower() and "err_file_not_found" not in e.lower()]
    if ov: bad.append(f"overflow:{ov}")
    if r["console"]: bad.append("console:" + "; ".join(r["console"][:3]))
    if "--shots" in sys.argv:
        if label == "desktop":
            for n, (sid, sec) in zip((60, 61, 62, 63), (("g-terminal", None), ("g-maf", "sec-diagram"), ("m-rlapprox", "sec-code"), ("d-lakehouse", "sec-enterprise"))):
                await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(2500)
                if sec: await pg.evaluate(f"document.getElementById('{sec}').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-90)")
                await pg.wait_for_timeout(400); await pg.screenshot(path=SS + f"{n}-desktop-{sid}.png")
            await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(700)
            await pg.evaluate("[...document.querySelectorAll('#content *')].find(e=>e.children.length<4&&/Learn RAG From Scratch/.test(e.innerText))?.scrollIntoView({block:'center'})")
            await pg.wait_for_timeout(300); await pg.screenshot(path=SS + "64-desktop-free-reel-courses.png")
        else:
            await pg.evaluate("location.hash='#/track/agentic'"); await pg.wait_for_timeout(900)
            await pg.evaluate("(()=>{const h=[...document.querySelectorAll('#content .level-h')].find(e=>/L8 Planning/.test(e.innerText)); if(h){ if(!h.parentElement.classList.contains('open')) h.click(); h.scrollIntoView({block:'start'}); window.scrollBy(0,-70); }})()")
            await pg.wait_for_timeout(400); await pg.screenshot(path=SS + "65-mobile-agentic-l8.png")
            await pg.evaluate("location.hash='#/lesson/sd-tenancy'"); await pg.wait_for_timeout(2500)
            await pg.evaluate("document.getElementById('sec-diagram').scrollIntoView()"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=SS + "66-mobile-sd-tenancy-diagram.png")
    await ctx.close(); return r, bad
async def main():
    for sid in NEW:
        b = json.dumps(ALL[sid], ensure_ascii=False).lower()
        if re.search(r"gemini|vertex ai|google ai studio|openrouter|kimi|minimax|fugu|ollama|cursor", b): print("FAIL forbidden name in", sid); sys.exit(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        d_r, d_bad = await run(b, {"width": 1280, "height": 800}, "desktop"); m_r, m_bad = await run(b, {"width": 390, "height": 844}, "mobile"); await b.close()
    print("desktop bad", d_bad); print("mobile bad", m_bad)
    (ROOT / "docs/qa21_report.json").write_text(json.dumps(dict(desktop=d_r, mobile=m_r, desktop_bad=d_bad, mobile_bad=m_bad), indent=1))
    if d_bad or m_bad: sys.exit(1)
    print("qa21 ok")
asyncio.run(main())
