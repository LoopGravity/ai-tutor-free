"""v12 checks for the new views (ML track, Free courses, glossary defs) + v12 screenshots (--shots)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL="file:///workspace/ai-learning-atlas/index.html"; SS="/workspace/ai-learning-atlas/docs/screenshots/"
async def run(b,vp,label):
    pg=await b.new_page(viewport=vp,is_mobile=label=="mobile"); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.on("requestfailed",lambda r:errs.append("reqfail "+r.url))
    await pg.goto(URL+"#/"); await pg.wait_for_timeout(800)
    r={}
    r["nav_ml"]=await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/track/ml')")
    r["nav_free"]=await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/free')")
    await pg.evaluate("location.hash='#/track/ml'"); await pg.wait_for_timeout(800)
    r["ml_hero_ok"]=await pg.evaluate("[...document.querySelectorAll('#content img')].filter(i=>i.complete&&i.naturalWidth>0&&/ml/.test(i.src)).length")
    await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(600)
    r["free_items"]=await pg.evaluate("document.querySelectorAll('#content .free-topic li').length")
    r["free_lesson_links"]=await pg.evaluate("document.querySelectorAll('#content .free-topic a[href^=\"#/lesson/\"]').length")
    r["free_overflow"]=await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg')).length")
    await pg.evaluate("location.hash='#/glossary'"); await pg.wait_for_timeout(600)
    r["glossary_undefined"]=await pg.evaluate("[...document.querySelectorAll('.gl-item dd')].filter(d=>d.textContent.trim()==='undefined'||!d.textContent.trim()).length")
    await pg.evaluate("location.hash='#/paths'"); await pg.wait_for_timeout(600)
    r["path_aie"]=await pg.evaluate("document.getElementById('content').textContent.includes('Dhanush N roadmap')")
    print(label,r,"errors",errs[:5])
    if "--shots" in sys.argv:
        if label=="desktop":
            await pg.evaluate("localStorage.clear()"); await pg.evaluate("location.hash='#/lesson/m-transformer'"); await pg.wait_for_timeout(3000)
            await pg.evaluate("document.getElementById('sec-widget')?.scrollIntoView()"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=SS+"26-desktop-ml-lesson-transformer.png")
        else:
            await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(1000)
            await pg.screenshot(path=SS+"27-mobile-free-courses.png")
    await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        await run(b,{"width":1440,"height":1000},"desktop"); await run(b,{"width":390,"height":844},"mobile"); await b.close()
asyncio.run(main())
