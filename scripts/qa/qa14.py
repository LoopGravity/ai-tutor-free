"""v14 checks for the Library on #/free (groups, items, cost tags, label notes, lesson links, search, resources on lessons) + screenshot 30 (--shots)."""
import asyncio, sys
from playwright.async_api import async_playwright
URL="file:///workspace/ai-learning-atlas/index.html"; SS="/workspace/ai-learning-atlas/docs/screenshots/"
async def run(b,vp,label):
    pg=await b.new_page(viewport=vp,is_mobile=label=="mobile"); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.on("requestfailed",lambda r:errs.append("reqfail "+r.url))
    await pg.goto(URL+"#/free"); await pg.wait_for_timeout(900)
    r={}
    r["groups"]=await pg.evaluate("[...document.querySelectorAll('.library-group h3')].map(h=>h.textContent)")
    r["items"]=await pg.evaluate("document.querySelectorAll('.lib-item').length")
    r["free_tags"]=await pg.evaluate("document.querySelectorAll('.lib-item .cost-free').length")
    r["paid_tags"]=await pg.evaluate("document.querySelectorAll('.lib-item .cost-paid').length")
    r["label_notes"]=await pg.evaluate("document.querySelectorAll('.lib-item .label-note').length")
    r["items_without_lesson_links"]=await pg.evaluate("[...document.querySelectorAll('.lib-item')].filter(li=>!li.querySelector('a[href^=\"#/lesson/\"]')).length")
    r["free_courses_still"]=await pg.evaluate("document.querySelectorAll('.free-topic:not(.library-group)').length")
    r["overflow"]=await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg')).length")
    await pg.click("[data-free-jump='Library']")
    # v21: smooth scroll over ~8,000 px on a phone viewport takes longer than 900 ms; poll up to 4 s instead of a fixed wait
    r["jump_ok"]=False
    for _ in range(20):
        await pg.wait_for_timeout(200)
        if await pg.evaluate("Math.abs(document.getElementById('library').getBoundingClientRect().top)<400"): r["jump_ok"]=True; break
    await pg.fill("#search","Karpathy"); await pg.wait_for_timeout(500)
    r["search_karpathy_items"]=await pg.evaluate("document.querySelectorAll('.lib-item').length")
    await pg.fill("#search",""); await pg.wait_for_timeout(400)
    await pg.evaluate("location.hash='#/lesson/m-transformer'"); await pg.wait_for_timeout(1200)
    r["raschka_on_lesson"]=await pg.evaluate("document.getElementById('content').textContent.includes('Build a Large Language Model (From Scratch)')")
    await pg.evaluate("location.hash='#/lesson/m-ship'"); await pg.wait_for_timeout(1200)
    r["dmls_on_mship"]=await pg.evaluate("!!document.querySelector('#content a[href=\"https://github.com/chiphuyen/dmls-book\"]')")
    print(label,r,"errors",errs[:5])
    if "--shots" in sys.argv and label=="desktop":
        await pg.evaluate("localStorage.clear()"); await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(1200)
        await pg.evaluate("document.getElementById('library').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-20)"); await pg.wait_for_timeout(500)
        await pg.screenshot(path=SS+"30-desktop-library.png")
    await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        await run(b,{"width":1440,"height":1000},"desktop"); await run(b,{"width":390,"height":844},"mobile"); await b.close()
asyncio.run(main())
