"""v15 checks for #/interview: nav entry, 17 modules, lesson links resolve, questions, refund drill, whiteboards, structure + deep-dive,
mock picker (global, per-module, weak-only), reveal, self-rating persisted in localStorage and weak-module marking, search, path,
overflow; screenshots 31 (desktop) and 32 (mobile mock) with --shots."""
import asyncio, sys, json
from playwright.async_api import async_playwright
URL="file:///workspace/ai-learning-atlas/index.html"; SS="/workspace/ai-learning-atlas/docs/screenshots/"
async def run(b,vp,label):
    ctx=await b.new_context(viewport=vp,is_mobile=label=="mobile",has_touch=label=="mobile"); pg=await ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.on("requestfailed",lambda r:errs.append("reqfail "+r.url))
    await pg.goto(URL+"#/"); await pg.wait_for_timeout(700); await pg.evaluate("localStorage.clear()")
    r={}
    r["nav_entry"]=await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/interview')")
    await pg.evaluate("location.hash='#/interview'"); await pg.wait_for_timeout(900)
    r["modules"]=await pg.evaluate("document.querySelectorAll('.iv-mod').length")
    r["questions"]=await pg.evaluate("document.querySelectorAll('.iv-all .iv-q').length")
    r["lesson_links"]=await pg.evaluate("document.querySelectorAll('.iv-mod a[href^=\"#/lesson/\"]').length")
    r["whiteboards"]=await pg.evaluate("document.querySelectorAll('.iv-mod .iv-wb').length")
    r["refund_drill"]=await pg.evaluate("[...document.querySelectorAll('.iv-qh')].some(x=>x.textContent.includes('refund policy'))")
    r["structure_stages"]=await pg.evaluate("document.querySelectorAll('#iv-structure li').length")
    r["deepdive_sections"]=await pg.evaluate("document.querySelectorAll('#iv-deepdive li').length")
    r["no_90pct_claim"]=await pg.evaluate("!/90 ?%/.test(document.getElementById('content').textContent)")
    r["overflow"]=await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg')).length")
    # mock: global pick
    await pg.click("#iv-pick"); await pg.wait_for_timeout(300)
    r["mock_pick"]=await pg.evaluate("!!document.querySelector('#iv-stage .iv-q')")
    await pg.click("#iv-stage .iv-ans summary"); await pg.wait_for_timeout(200)
    r["reveal"]=await pg.evaluate("document.querySelector('#iv-stage .iv-ans').open && document.querySelectorAll('#iv-stage .iv-cover li').length>=3")
    # per-module pick + rate Weak
    await pg.click("[data-iv-pickmod='iv-rag']"); await pg.wait_for_timeout(300)
    qid=await pg.evaluate("document.querySelector('#stage-iv-rag .iv-q').dataset.ivq")
    await pg.click(f"#stage-iv-rag [data-iv-rate='{qid}'][data-iv-val='1']"); await pg.wait_for_timeout(300)
    r["stored"]=await pg.evaluate(f"JSON.parse(localStorage.getItem('sapient-edge-atlas-v2')).iv['{qid}']")
    r["rag_marked_weak"]=await pg.evaluate("document.getElementById('iv-rag').classList.contains('is-weak') && document.querySelector('#iv-rag .iv-mh .iv-tag').textContent.startsWith('Needs work')")
    r["summary_lists_weak"]=await pg.evaluate("document.getElementById('iv-summary').textContent.includes('RAG')")
    await pg.reload(); await pg.wait_for_timeout(900)
    r["persists_after_reload"]=await pg.evaluate("document.getElementById('iv-rag').classList.contains('is-weak')")
    await pg.select_option("#iv-mod-sel","__weak"); await pg.click("#iv-pick"); await pg.wait_for_timeout(300)
    r["weak_only_pick"]=await pg.evaluate("document.querySelector('#iv-stage .muted').textContent.includes('RAG')")
    await pg.fill("#search","HNSW"); await pg.wait_for_timeout(400)
    r["search_hnsw_modules"]=await pg.evaluate("document.querySelectorAll('.iv-mod').length")
    await pg.fill("#search",""); await pg.wait_for_timeout(300)
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path"]=await pg.evaluate("document.getElementById('content').textContent.includes('AI Engineer Interview Prep')")
    print(label,json.dumps(r),"errors",errs[:5])
    if "--shots" in sys.argv:
        await pg.evaluate("localStorage.clear()"); await pg.reload(); await pg.wait_for_timeout(600)
        if label=="desktop":
            await pg.evaluate("location.hash='#/interview'"); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=SS+"31-desktop-interview-prep.png")
        else:
            await pg.evaluate("location.hash='#/interview'"); await pg.wait_for_timeout(1000)
            await pg.evaluate("document.querySelectorAll('#iv-mod-sel option')[0].selected=true")
            await pg.evaluate("Math.random=()=>0.5"); await pg.select_option("#iv-mod-sel","iv-rag"); await pg.click("#iv-pick"); await pg.wait_for_timeout(300)
            await pg.click("#iv-stage .iv-ans summary"); await pg.wait_for_timeout(200)
            q=await pg.evaluate("document.querySelector('#iv-stage .iv-q').dataset.ivq")
            await pg.click(f"#iv-stage [data-iv-rate='{q}'][data-iv-val='2']"); await pg.wait_for_timeout(300)
            await pg.evaluate("document.getElementById('iv-stage').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-150)"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=SS+"32-mobile-mock-interview.png")
    await ctx.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        await run(b,{"width":1440,"height":1000},"desktop"); await run(b,{"width":390,"height":844},"mobile"); await b.close()
asyncio.run(main())
