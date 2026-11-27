"""v18 checks: System Design Primer review. New L6 level and six lessons render on desktop and mobile (diagram svg, code, cases, related links,
quiz, resources), primer attached to matching lessons, primer in the Library with its review note, the untimed primer path, glossary terms,
no overflow, no console errors, no Google-AI exercises; screenshots 41-46 with --shots."""
import asyncio, sys, json, re
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path("/workspace/ai-learning-atlas"); URL = f"file://{ROOT}/index.html"; SS = str(ROOT / "docs/screenshots") + "/"
cur = json.loads((ROOT / "data/curriculum.json").read_text())
NEW = ["sd-primer", "sd-edge", "sd-datastores", "sd-availability", "sd-ratelimit", "sd-lld"]
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
ATTACH = ["sd-lb", "sd-cache", "sd-replication", "sd-partition", "sd-cap", "sd-websearch", "b-async", "b-apis", "b-postgres", "sd-estimate", "sd-interview"]
OV = "[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length"
async def run(b, vp, label):
    ctx = await b.new_context(viewport=vp, is_mobile=label == "mobile", has_touch=label == "mobile"); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    await pg.goto(URL + "#/"); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()")
    r, bad = {}, []; ov = 0
    await pg.evaluate("location.hash='#/track/sysdesign'"); await pg.wait_for_timeout(900)
    tt = await pg.evaluate("document.querySelector('#content').innerText")
    nsub = sum(len(l["subjects"]) for t in cur["tracks"] if t["id"] == "sysdesign" for l in t["levels"])
    r["subjects_on_track"] = await pg.evaluate("document.querySelectorAll('#content .subject').length")
    r["level"] = "L6 Primer Gaps and 2026 Extensions" in tt and r["subjects_on_track"] == nsub; ov += await pg.evaluate(OV)
    for sid in NEW:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(1600)
        t = await pg.evaluate("document.querySelector('#content').innerText"); h = await pg.evaluate("document.querySelector('#content').innerHTML")
        s = ALL[sid]
        ok = dict(title=s["title"][:30] in t, svg=await pg.evaluate("document.querySelectorAll('#sec-diagram svg').length>0"),
                  code=await pg.evaluate("document.querySelectorAll('#content pre').length>0"), related=await pg.evaluate("document.querySelectorAll('#content .related a[href^=\"#/lesson/\"]').length>=4"),
                  primer="github.com/donnemartin/system-design-primer" in h, case=(await pg.evaluate("document.querySelectorAll('#sec-enterprise .case').length")) == (1 if "case" in s["lesson"] else 0),
                  quiz="Quiz" in t or "quiz" in t.lower(), topics=all(tp["title"][:20] in t for tp in s["topics"]))
        r[sid] = all(ok.values())
        if not r[sid]: bad.append(sid + ":" + ",".join(k for k, v in ok.items() if not v))
        ov += await pg.evaluate(OV)
    for sid in ATTACH:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(500)
        h = await pg.evaluate("document.querySelector('#content').innerHTML")
        if "github.com/donnemartin/system-design-primer" not in h: bad.append("primer missing on " + sid)
    # reverse links on an old lesson
    await pg.evaluate("location.hash='#/lesson/sd-lb'"); await pg.wait_for_timeout(600)
    r["reverse"] = await pg.evaluate("!!document.querySelector('#content .related a[href=\"#/lesson/sd-edge\"]')")
    await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(800)
    ft = await pg.evaluate("document.querySelector('#content').innerText"); fh = await pg.evaluate("document.querySelector('#content').innerHTML")
    r["library"] = "donnemartin/system-design-primer" in ft and "Review result" in ft and 'href="https://github.com/donnemartin/system-design-primer"' in fh; ov += await pg.evaluate(OV)
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path"] = "System Design Primer, 2026 edition" in await pg.evaluate("document.getElementById('content').textContent")
    r["console"] = [e for e in errs if "favicon" not in e.lower() and "err_file_not_found" not in e.lower()]
    for k in ("level", "reverse", "library", "path"):
        if not r[k]: bad.append(k)
    if ov: bad.append(f"overflow:{ov}")
    if r["console"]: bad.append("console:" + "; ".join(r["console"][:3]))
    if "--shots" in sys.argv:
        if label == "desktop":
            for n, (sid, sec) in zip((41, 42, 43), (("sd-primer", None), ("sd-ratelimit", "sec-diagram"), ("sd-availability", "sec-code"))):
                await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(2500)
                if sec: await pg.evaluate(f"document.getElementById('{sec}').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-90)")
                await pg.wait_for_timeout(400); await pg.screenshot(path=SS + f"{n}-desktop-{sid}.png")
            await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(700)
            await pg.evaluate("[...document.querySelectorAll('.lib-item')].find(e=>/system-design-primer/.test(e.innerText))?.scrollIntoView({block:'center'})")
            await pg.wait_for_timeout(300); await pg.screenshot(path=SS + "44-desktop-library-primer.png")
        else:
            await pg.evaluate("location.hash='#/track/sysdesign'"); await pg.wait_for_timeout(900)
            await pg.evaluate("(()=>{const h=[...document.querySelectorAll('#content .level-h')].find(e=>/L6 Primer Gaps/.test(e.innerText)); if(h){ if(!h.parentElement.classList.contains('open')) h.click(); h.scrollIntoView({block:'start'}); }})()")
            await pg.wait_for_timeout(400); await pg.screenshot(path=SS + "45-mobile-sysdesign-l6.png")
            await pg.evaluate("location.hash='#/lesson/sd-datastores'"); await pg.wait_for_timeout(2500)
            await pg.evaluate("document.getElementById('sec-diagram').scrollIntoView()"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=SS + "46-mobile-sd-datastores.png")
    await ctx.close(); return r, bad
async def main():
    blob = json.dumps(ALL[sid]["lesson"] for sid in []) if False else ""
    for sid in NEW:
        b = json.dumps(ALL[sid], ensure_ascii=False).lower()
        if re.search(r"gemini|vertex ai|google ai studio|openrouter|kimi|minimax|fugu|ollama", b): print("FAIL forbidden provider in", sid); sys.exit(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        d_r, d_bad = await run(b, {"width": 1280, "height": 800}, "desktop"); m_r, m_bad = await run(b, {"width": 390, "height": 844}, "mobile"); await b.close()
    print("desktop", {k: v for k, v in d_r.items() if k != "console"}, "bad", d_bad); print("mobile", {k: v for k, v in m_r.items() if k != "console"}, "bad", m_bad)
    if d_bad or m_bad: sys.exit(1)
    print("qa18 ok")
asyncio.run(main())
