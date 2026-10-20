"""v13 checks for the System Design track (nav, art, case lessons, related links, concept cards, Neo Kim path) + v13 screenshots (--shots)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL="file:///workspace/ai-learning-atlas/index.html"; SS="/workspace/ai-learning-atlas/docs/screenshots/"
async def run(b,vp,label):
    pg=await b.new_page(viewport=vp,is_mobile=label=="mobile"); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.on("requestfailed",lambda r:errs.append("reqfail "+r.url))
    await pg.goto(URL+"#/"); await pg.wait_for_timeout(800)
    r={}
    r["nav_sysdesign"]=await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/track/sysdesign')")
    await pg.evaluate("location.hash='#/track/sysdesign'"); await pg.wait_for_timeout(900)
    r["art_loaded"]=await pg.evaluate("[...document.querySelectorAll('#content img')].filter(i=>i.complete&&i.naturalWidth>0&&/sysdesign/.test(i.src)).length")
    r["art_broken"]=await pg.evaluate("[...document.querySelectorAll('#content img')].filter(i=>/sysdesign/.test(i.src)&&!(i.complete&&i.naturalWidth>0)).length")
    r["subjects"]=await pg.evaluate("document.querySelectorAll('#content .subject').length")
    r["track_overflow"]=await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg')).length")
    rel=0; svgs=0; cases=0
    for sid in ["sd-cap","sd-kafka","sd-chat","sd-feeds","sd-payments","sd-ai-rag","sd-interview"]:
        await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(1500)
        rel+=await pg.evaluate("document.querySelectorAll('#content .related a[href^=\"#/lesson/\"]').length")
        svgs+=await pg.evaluate("document.querySelectorAll('#sec-diagram svg').length>0?1:0")
        cases+=await pg.evaluate("document.querySelectorAll('#sec-enterprise .case').length")
    r["related_links"]=rel; r["diagrams_rendered_of_7"]=svgs; r["real_cases_of_7"]=cases
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path_neo"]=await pg.evaluate("document.getElementById('content').textContent.includes('System Design (Neo Kim case studies)')")
    await pg.evaluate("location.hash='#/concepts'"); await pg.wait_for_timeout(800)
    r["concept_cards"]=await pg.evaluate("['CAP and PACELC','Fan-out on write vs fan-out on read'].filter(t=>document.getElementById('content').textContent.includes(t)).length")
    await pg.evaluate("location.hash='#/capstones'"); await pg.wait_for_timeout(600)
    r["capstone"]=await pg.evaluate("document.getElementById('content').textContent.includes('Load-Tested URL Shortener')")
    print(label,r,"errors",errs[:5])
    if "--shots" in sys.argv:
        await pg.evaluate("localStorage.clear()")
        if label=="desktop":
            await pg.evaluate("location.hash='#/lesson/sd-chat'"); await pg.wait_for_timeout(3000)
            await pg.evaluate("document.getElementById('sec-diagram').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-90)"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=SS+"28-desktop-system-design-lesson.png")
        else:
            await pg.evaluate("location.hash='#/track/sysdesign'"); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=SS+"29-mobile-system-design-track.png")
    await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        await run(b,{"width":1440,"height":1000},"desktop"); await run(b,{"width":390,"height":844},"mobile"); await b.close()
asyncio.run(main())
