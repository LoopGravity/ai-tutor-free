"""v16 checks for the Research Frontier: nav entries (#/research and the track), the page (warning, 8-step critical-reading guide, 10 paper cards with
verification status, study-only tag on card 10 only, verification log, path link, hero art), the track (10 lessons tagged), every lesson (paper header with
abs/HTML/PDF links, verification status, >=5 results each linking to an arXiv section, established/claimed/opinion box, paper-club drill, mermaid svg,
code, quiz, TOC entries, related links), reverse links from existing lessons, the untimed path, the concept card, search, overflow and console errors;
screenshots 33-36 with --shots."""
import asyncio, sys, json
from pathlib import Path
from playwright.async_api import async_playwright
ROOT = Path("/workspace/ai-learning-atlas"); URL = f"file://{ROOT}/index.html"; SS = str(ROOT / "docs/screenshots") + "/"
cur = json.loads((ROOT / "data/curriculum.json").read_text())
RF = [s for s in next(t for t in cur["tracks"] if t["id"] == "research")["levels"][0]["subjects"]]
ALL = {s["id"]: s for s in cur["shared_core"]["subjects"]}; ALL.update({s["id"]: s for t in cur["tracks"] for l in t["levels"] for s in l["subjects"]})
async def run(b, vp, label):
    ctx = await b.new_context(viewport=vp, is_mobile=label == "mobile", has_touch=label == "mobile"); pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("requestfailed", lambda r: errs.append("reqfail " + r.url))
    await pg.goto(URL + "#/"); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear()")
    r = {}; bad = []
    r["nav_research"] = await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/research'&&a.textContent.includes('Research Frontier'))")
    r["nav_track"] = await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/track/research')")
    await pg.evaluate("location.hash='#/research'"); await pg.wait_for_timeout(900)
    r["warning"] = await pg.evaluate("document.querySelector('.rf-warn').textContent.includes('Active research, not established practice')")
    r["guide_steps"] = await pg.evaluate("document.querySelectorAll('#rf-guide .rf-how li').length")
    r["paper_cards"] = await pg.evaluate("document.querySelectorAll('.rf-paper').length")
    r["status_chips"] = await pg.evaluate("[...document.querySelectorAll('.rf-paper .vchip')].filter(x=>x.textContent.startsWith('Confirmed')).length")
    r["study_only_cards"] = await pg.evaluate("[...document.querySelectorAll('.rf-paper')].filter(c=>c.querySelector('.rtag-study')).map(c=>c.id)")
    r["card_links"] = await pg.evaluate("[...document.querySelectorAll('.rf-paper')].every(c=>c.querySelector('a[href^=\"#/lesson/\"]')&&c.querySelector('a[href^=\"https://arxiv.org/abs/\"]')&&c.querySelector('a[href^=\"https://arxiv.org/pdf/\"]'))")
    r["order"] = await pg.evaluate("[...document.querySelectorAll('.rf-paper')].map(c=>c.id.replace('paper-','')).join(',')")
    r["log_items"] = await pg.evaluate("document.querySelectorAll('#rf-log .rf-log li').length")
    r["log_has_mismatch"] = await pg.evaluate("document.getElementById('rf-log').textContent.includes('MISMATCH in the source pack')")
    r["hero_loaded"] = await pg.evaluate("[...document.querySelectorAll('img.svg-hero')].every(i=>i.complete&&i.naturalWidth>0)")
    r["overflow_page"] = await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg')).length")
    await pg.fill("#search", "EmbeddingGemma"); await pg.wait_for_timeout(300)
    r["research_search"] = await pg.evaluate("document.querySelectorAll('.rf-paper').length")
    await pg.fill("#search", ""); await pg.wait_for_timeout(200)
    # track page
    await pg.evaluate("location.hash='#/track/research'"); await pg.wait_for_timeout(700)
    r["track_subjects"] = await pg.evaluate("document.querySelectorAll('.subject').length"); r["track_tags"] = await pg.evaluate("document.querySelectorAll('.subject .rtag').length")
    r["track_level_art"] = await pg.evaluate("[...document.querySelectorAll('img.lvl-art')].every(i=>i.complete&&i.naturalWidth>0)")
    # lessons
    for s in RF:
        sid = s["id"]; L = s["lesson"]; P = L["paper"]
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(250)
        try: await pg.wait_for_selector(".mermaid-wrap svg", timeout=6000)
        except Exception: bad.append((sid, "mermaid svg not rendered"))
        d = await pg.evaluate("""()=>{const q=s=>document.querySelectorAll(s);const t=document.getElementById('content');return {
          paperbox:!!document.querySelector('.paperbox'), abs:!!document.querySelector('.paperbox a[href^="https://arxiv.org/abs/"]'), html:!!document.querySelector('.paperbox a[href^="https://arxiv.org/html/"]'), pdf:!!document.querySelector('.paperbox a[href^="https://arxiv.org/pdf/"]'),
          vchip:(document.querySelector('.paperbox .vchip')||{}).textContent||'', active:document.querySelector('.paperbox .rtag').textContent.includes('ACTIVE RESEARCH'), study:!!document.querySelector('.paperbox .rtag-study'),
          vnote:(document.querySelector('.vstatus')||{}).textContent||'',
          results:q('.rf-results li').length, secLinks:[...q('.rf-results li a.rf-sec')].filter(a=>/^https:\\/\\/arxiv\\.org\\/html\\/2610\\.\\d+#[SA]\\d/.test(a.href)).length,
          epi:q('.rf-epi .rf-col').length, epiItems:[...q('.rf-epi .rf-col')].every(c=>c.querySelectorAll('li').length>=2), club:!!document.getElementById('sec-club')&&document.querySelector('#sec-club p').textContent.length>80,
          diagram:q('.mermaid-wrap svg').length, code:!!document.querySelector('pre.code code')&&document.querySelector('pre.code code').textContent.trim().endsWith('print("ok")'), quiz:q('#sec-quiz .qitem').length,
          illus:!!document.querySelector('.badge.illus'), toc:[...q('.toc a')].map(a=>a.textContent), related:[...q('.related a')].map(a=>a.getAttribute('href')),
          res:q('#sec-resources .res li').length, topics:q('.ltopic').length, overflow:[...q('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length,
          sections:[...q('article section')].map(s=>s.id)}}""")
        ok = (d["paperbox"] and d["abs"] and d["html"] and d["pdf"] and d["vchip"].startswith("Confirmed") and d["active"] and len(d["vnote"]) > 60 and d["results"] >= 5 and d["secLinks"] == d["results"]
              and d["epi"] == 3 and d["epiItems"] and d["club"] and d["diagram"] >= 1 and d["code"] and d["illus"] and "Real results" in d["toc"] and "Paper club" in d["toc"]
              and d["study"] == bool(L.get("studyOnly")) and d["res"] >= 4 and d["quiz"] >= 3 and d["topics"] >= 2 and d["overflow"] == 0
              and all(x in d["sections"] for x in ("sec-intuition", "sec-how", "sec-diagram", "sec-example", "sec-code", "sec-mistakes", "sec-results", "sec-epistemic", "sec-takeaways", "sec-quiz", "sec-resources", "sec-club")))
        rel_ok = all(f"#/lesson/{x}" in d["related"] for x in L["related"])
        if not ok or not rel_ok: bad.append((sid, {k: v for k, v in d.items() if k not in ("toc", "related", "sections", "vnote")}, "related ok" if rel_ok else "related missing"))
    r["lessons_checked"] = len(RF); r["lesson_problems"] = bad
    # study-only label on lesson 10 only
    await pg.evaluate("location.hash='#/lesson/rf-embgemma'"); await pg.wait_for_timeout(300)
    r["study_only_lesson10"] = await pg.evaluate("document.querySelector('.paperbox').textContent.includes('STUDY ONLY') && document.getElementById('lt').textContent.startsWith('Study only')")
    r["lesson10_code_no_model"] = await pg.evaluate("document.querySelector('pre.code code').textContent.includes('NO embedding model and NO Google model')")
    # reverse links from existing lessons (only on desktop: the same DOM)
    miss = []
    if label == "desktop":
        for s in RF:
            for ex in s["lesson"]["related"]:
                if ex in ALL and ex not in {x["id"] for x in RF}:
                    await pg.evaluate(f"location.hash='#/lesson/{ex}'"); await pg.wait_for_timeout(60)
                    if not await pg.evaluate(f"!![...document.querySelectorAll('.related a')].find(a=>a.getAttribute('href')=='#/lesson/{s['id']}')"): miss.append((ex, s["id"]))
    r["reverse_links_missing"] = miss
    # path, concept, search
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path"] = await pg.evaluate("document.getElementById('content').textContent.includes('Research Frontier (DAIR.AI Oct 26 – Nov 1 2026)')")
    r["path_research_steps"] = await pg.evaluate("document.querySelectorAll('#content [data-jump-subject^=\"rf-\"]').length")
    await pg.evaluate("location.hash='#/concepts'"); await pg.wait_for_timeout(600)
    r["concept"] = await pg.evaluate("document.getElementById('content').textContent.includes('Reading an AI paper critically')")
    await pg.evaluate("location.hash='#/'"); await pg.wait_for_timeout(300); await pg.fill("#search", "completion gate"); await pg.wait_for_timeout(500)
    r["search_lesson"] = await pg.evaluate("document.getElementById('content').textContent.includes('Verification in Agent Harnesses')"); await pg.fill("#search", ""); await pg.wait_for_timeout(200)
    print(label, json.dumps(r, ensure_ascii=False), "errors", errs[:6])
    if "--shots" in sys.argv:
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(600)
        async def go(h, sel=None, dy=0):
            await pg.evaluate(f"location.hash='{h}'"); await pg.wait_for_timeout(1300)
            if sel: await pg.evaluate(f"document.querySelector('{sel}').scrollIntoView()"); await pg.evaluate(f"window.scrollBy(0,{dy})"); await pg.wait_for_timeout(500)
        if label == "desktop":
            await go("#/research"); await pg.screenshot(path=SS + "33-desktop-research-frontier.png")
            await go("#/lesson/rf-sysone", "#sec-results", -90); await pg.screenshot(path=SS + "34-desktop-research-lesson-results.png")
        else:
            await go("#/research", "#rf-papers", -60); await pg.screenshot(path=SS + "35-mobile-research-papers.png")
            await go("#/lesson/rf-embgemma"); await pg.screenshot(path=SS + "36-mobile-research-study-only.png")
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        await run(b, {"width": 1440, "height": 1000}, "desktop"); await run(b, {"width": 390, "height": 844}, "mobile"); await b.close()
asyncio.run(main())
