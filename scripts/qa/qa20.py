"""v20 checks: RL book review. New levels (ml L5, engineer L6, agentic L7) and eight lessons render on desktop and mobile (diagram svg, code, related links, quiz, resources),
the repository attached to matching lessons, in the Library with its review note, the untimed path, the rewritten g-mcp lesson (2026-07-28: per-request _meta, server/discover,
initialize only as an earlier-revision label), no overflow, no console errors, no forbidden provider names; screenshots 53-59 with --shots."""
import asyncio, sys, json, re
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path("/workspace/ai-learning-atlas"); URL = f"file://{ROOT}/index.html"; SS = str(ROOT / "docs/screenshots") + "/"
cur = json.loads((ROOT / "data/curriculum.json").read_text())
NEW = ["m-rlmdp", "m-rltd", "m-rlpg", "e-rlhf", "e-grpo", "g-rlenv", "g-rlhack", "g-rleval"]
LEVELS = [("ml", "L5 RL Foundations"), ("engineer", "L6 RL for Language Models"), ("agentic", "L7 RL for Agents")]
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
RLB = "github.com/dipeshgautam2012/rl-book-project"; ATTACH = ["e-rlenv", "g-train", "e-post", "e-reasoning", "m-math"]
REV = [("e-post", "e-rlhf"), ("g-eval", "g-rleval"), ("m-math", "m-rlmdp"), ("e-rlenv", "g-rlenv")]
MARK = ("earlier revision", "2025-11-25", "2025-06-18", "revisions up to", "removed", "no initialize", "legacy", "history")
OV = "[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length"
async def run(b, vp, label):
    ctx = await b.new_context(viewport=vp, is_mobile=label == "mobile", has_touch=label == "mobile"); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    await pg.goto(URL + "#/"); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()")
    r, bad = {}, []; ov = 0
    for tid, lname in LEVELS:
        await pg.evaluate(f"location.hash='#/track/{tid}'"); await pg.wait_for_timeout(900)
        tt = await pg.evaluate("document.querySelector('#content').innerText"); nsub = sum(len(l["subjects"]) for t in cur["tracks"] if t["id"] == tid for l in t["levels"])
        n = await pg.evaluate("document.querySelectorAll('#content .subject').length")
        r["level_" + tid] = lname in tt and n == nsub; ov += await pg.evaluate(OV)
        if not r["level_" + tid]: bad.append(f"level {tid}")
    for sid in NEW:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(1600)
        t = await pg.evaluate("document.querySelector('#content').innerText"); h = await pg.evaluate("document.querySelector('#content').innerHTML"); s = ALL[sid]
        has_rlb = any(RLB in x["url"] for x in s["resources"])
        ok = dict(title=s["title"][:30] in t, svg=await pg.evaluate("(()=>{const v=[...document.querySelectorAll('#sec-diagram svg')]; return v.length>0 && !v.some(s=>/Syntax error/i.test(s.textContent))})()"),
                  code=await pg.evaluate("document.querySelectorAll('#content pre').length>0"), related=await pg.evaluate("document.querySelectorAll('#content .related a[href^=\"#/lesson/\"]').length>=4"),
                  src=(RLB in h) == has_rlb, case=(await pg.evaluate("document.querySelectorAll('#sec-enterprise .case').length")) == 0,
                  quiz="quiz" in t.lower(), topics=all(tp["title"][:20] in t for tp in s["topics"]), numbers=all(x in t for x in re.findall(r"\b\d\.\d{3,4}\b", s["lesson"]["example"])[:3]))
        r[sid] = all(ok.values())
        if not r[sid]: bad.append(sid + ":" + ",".join(k for k, v in ok.items() if not v))
        ov += await pg.evaluate(OV)
    for sid in ATTACH:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(500)
        if RLB not in await pg.evaluate("document.querySelector('#content').innerHTML"): bad.append("repo missing on " + sid)
    for old, new in REV:
        await pg.evaluate(f"location.hash='#/lesson/{old}'"); await pg.wait_for_timeout(600)
        if not await pg.evaluate(f"!!document.querySelector('#content .related a[href=\"#/lesson/{new}\"]')"): bad.append(f"reverse {old}->{new}")
    # g-mcp rewrite: visible text outside the quiz never teaches initialize as current
    await pg.evaluate("location.hash='#/lesson/g-mcp'"); await pg.wait_for_timeout(2200)
    full = await pg.evaluate("document.querySelector('#content').innerText")
    body = await pg.evaluate("(()=>{const c=document.querySelector('#content').cloneNode(true); c.querySelectorAll('#sec-quiz,#sec-resources').forEach(e=>e.remove()); return c.innerText})()")
    svgtxt = await pg.evaluate("[...document.querySelectorAll('#sec-diagram svg')].map(s=>s.textContent).join(' ')")
    lines = [l for l in body.split("\n") if re.search(r"\binitialize\b|notifications/initialized", l)]; unlabeled = [l[:90] for l in lines if not any(m in l.lower() for m in MARK)]
    r["gmcp"] = dict(meta="io.modelcontextprotocol/protocolVersion" in body, discover="server/discover" in body and "server/discover" in svgtxt, rev="2026-07-28" in body, svg_note="Earlier revisions" in svgtxt,
                     initialize_lines=len(lines), unlabeled=unlabeled, no_old_example='"protocolVersion":"2025-06-18"' not in body, quiz_new="how does a client tell the server which protocol version" in full)
    if unlabeled or not all(v for k, v in r["gmcp"].items() if k not in ("initialize_lines", "unlabeled")): bad.append(f"g-mcp {r['gmcp']}")
    await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(800)
    ft = await pg.evaluate("document.querySelector('#content').innerText"); fh = await pg.evaluate("document.querySelector('#content').innerHTML")
    r["library"] = "dipeshgautam2012/rl-book-project" in ft and "Review result" in ft and f'href="https://{RLB}"' in fh; ov += await pg.evaluate(OV)
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path"] = "Reinforcement learning, from MDPs to agents" in await pg.evaluate("document.getElementById('content').textContent")
    r["console"] = [e for e in errs if "favicon" not in e.lower() and "err_file_not_found" not in e.lower()]
    for k in ("library", "path"):
        if not r[k]: bad.append(k)
    if ov: bad.append(f"overflow:{ov}")
    if r["console"]: bad.append("console:" + "; ".join(r["console"][:3]))
    if "--shots" in sys.argv:
        if label == "desktop":
            for n, (sid, sec) in zip((53, 54, 55, 56), (("m-rlmdp", None), ("e-grpo", "sec-diagram"), ("g-rlenv", "sec-code"), ("g-mcp", "sec-example"))):
                await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(2500)
                if sec: await pg.evaluate(f"document.getElementById('{sec}').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-90)")
                await pg.wait_for_timeout(400); await pg.screenshot(path=SS + f"{n}-desktop-{sid}.png")
            await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(700)
            await pg.evaluate("[...document.querySelectorAll('.lib-item')].find(e=>/rl-book-project/.test(e.innerText))?.scrollIntoView({block:'center'})")
            await pg.wait_for_timeout(300); await pg.screenshot(path=SS + "57-desktop-library-rlbook.png")
        else:
            await pg.evaluate("location.hash='#/track/engineer'"); await pg.wait_for_timeout(900)
            await pg.evaluate("(()=>{const h=[...document.querySelectorAll('#content .level-h')].find(e=>/L6 RL for Language/.test(e.innerText)); if(h){ if(!h.parentElement.classList.contains('open')) h.click(); h.scrollIntoView({block:'start'}); window.scrollBy(0,-70); }})()")
            await pg.wait_for_timeout(400); await pg.screenshot(path=SS + "58-mobile-engineer-l6.png")
            await pg.evaluate("location.hash='#/lesson/g-mcp'"); await pg.wait_for_timeout(2500)
            await pg.evaluate("document.getElementById('sec-diagram').scrollIntoView()"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=SS + "59-mobile-g-mcp-diagram.png")
    await ctx.close(); return r, bad
async def main():
    for sid in NEW + ["g-mcp"]:
        b = json.dumps(ALL[sid], ensure_ascii=False).lower()
        if re.search(r"gemini|vertex ai|google ai studio|openrouter|kimi|minimax|fugu|ollama", b): print("FAIL forbidden provider in", sid); sys.exit(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        d_r, d_bad = await run(b, {"width": 1280, "height": 800}, "desktop"); m_r, m_bad = await run(b, {"width": 390, "height": 844}, "mobile"); await b.close()
    print("desktop", {k: v for k, v in d_r.items() if k != "console"}, "bad", d_bad); print("mobile", {k: v for k, v in m_r.items() if k != "console"}, "bad", m_bad)
    if d_bad or m_bad: sys.exit(1)
    print("qa20 ok")
asyncio.run(main())
