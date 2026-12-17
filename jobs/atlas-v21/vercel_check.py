import asyncio, json, sys
from playwright.async_api import async_playwright
BASE = "https://ai-learning-atlas-alpha.vercel.app/"; SS = "/workspace/ai-learning-atlas/docs/screenshots/"
LESSONS = ["g-terminal", "g-maf", "m-rlapprox", "e-prm", "sd-tenancy", "d-lakehouse", "g-browser", "g-mcp"]
async def main():
    res = {}; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for label, vp in (("desktop", {"width": 1280, "height": 800}), ("mobile", {"width": 390, "height": 844})):
            pg = await (await b.new_context(viewport=vp)).new_page()
            pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text + " " + str((m.location or {}).get("url", ""))) if m.type == "error" else None)
            resp = await pg.goto(BASE); res[label + "_home"] = resp.status
            for sid in LESSONS:
                await pg.evaluate(f"location.hash='#/lesson/{sid}'"); await pg.wait_for_timeout(2200)
                t = await pg.evaluate("document.querySelector('#content').innerText")
                svg = await pg.evaluate("(()=>{const v=[...document.querySelectorAll('#sec-diagram svg')]; return v.length>0 && !v.some(s=>/Syntax error/i.test(s.textContent))})()")
                ov = await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length")
                res[f"{label}:{sid}"] = dict(len=len(t), diagram_ok=svg, quiz="quiz" in t.lower(), overflow=ov)
                if label == "desktop" and sid == "g-terminal": await pg.screenshot(path=SS + "67-vercel-desktop-g-terminal.png")
                if label == "desktop" and sid == "d-lakehouse":
                    await pg.evaluate("document.getElementById('sec-diagram').scrollIntoView()"); await pg.wait_for_timeout(300); await pg.screenshot(path=SS + "68-vercel-desktop-d-lakehouse-diagram.png")
                if label == "mobile" and sid == "sd-tenancy": await pg.screenshot(path=SS + "69-vercel-mobile-sd-tenancy.png")
        await b.close()
    res["console_errors"] = [e for e in errs if "favicon" not in e.lower()]
    json.dump(res, open("/workspace/ai-learning-atlas/docs/vercel_v21_check.json", "w"), indent=1)
    print(json.dumps(res, indent=1))
asyncio.run(main())
