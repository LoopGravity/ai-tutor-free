"""v17 checks for the Kirisando Library / #/free update: new items render, study-only badge on the
Google Cloud repo, AutoGen archived + Agent Framework wording, Claude Academy in #/free, no affiliate
tracking URLs, addenda disclosure, lesson resource attachments, overflow and console errors;
screenshots 37-40 with --shots."""
import asyncio, sys, json
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path("/workspace/ai-learning-atlas")
URL = f"file://{ROOT}/index.html"
SS = str(ROOT / "docs/screenshots") + "/"
cur = json.loads((ROOT / "data/curriculum.json").read_text())
AFF = ("imp.i384100.net", "ojrq.net", "irclickid", "irgwc=")
NEEDLE_ITEMS = [
    "anthropics/prompt-eng-interactive-tutorial",
    "anthropics/claude-cookbooks",
    "microsoft/generative-ai-for-beginners",
    "openai/openai-cookbook",
    "karpathy/nn-zero-to-hero",
    "crewAIInc/crewAI",
    "microsoft/autogen",
    "Shubhamsaboo/awesome-llm-apps",
    "GoogleCloudPlatform/generative-ai",
    "Claude Academy (official course catalog)",
    "Microsoft Agent Framework overview",
    "Claude Code: Software Engineering with Generative AI Agents",
]
FREE_NEEDLES = [
    "Claude Academy course catalog",
    "Building with the Claude API",
    "Model Context Protocol: Advanced topics",
    "Claude Code 101",
    "DeepLearning.AI Short Courses catalog",
]

async def run(b, vp, label):
    ctx = await b.new_context(viewport=vp, is_mobile=label == "mobile", has_touch=label == "mobile")
    pg = await ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    await pg.goto(URL + "#/"); await pg.wait_for_timeout(500); await pg.evaluate("localStorage.clear()")
    r, bad = {}, []
    r["nav_free"] = await pg.evaluate("[...document.querySelectorAll('a.nav-btn')].some(a=>a.getAttribute('href')=='#/free')")
    await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(800)
    text = await pg.evaluate("document.querySelector('#content').innerText")
    html = await pg.evaluate("document.querySelector('#content').innerHTML")
    r["addenda"] = "affiliate" in text.lower() and "unverified paraphrase" in text.lower() and "academy.claude.com" in text.lower()
    r["items"] = all(n in text for n in NEEDLE_ITEMS)
    r["free"] = all(n in text for n in FREE_NEEDLES)
    r["study"] = "Study only: Gemini/Vertex-specific" in text
    r["archived"] = "Archived — superseded by Microsoft Agent Framework" in text or "Archived (read-only)" in text
    r["no_affiliate_href"] = await pg.evaluate("""() => {
          const hrefs = [...document.querySelectorAll('a[href]')].map(a => (a.getAttribute('href')||'').toLowerCase());
          return !hrefs.some(h => h.includes('imp.i384100.net') || h.includes('ojrq.net') || h.includes('irclickid'));
        }""")
    r["paid_claude"] = "Paid (Coursera certificate)" in text and "coursera.org/learn/claude-code" in html
    r["overflow_free"] = await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length")
    # framework lesson
    await pg.evaluate("location.hash='#/lesson/g-frameworks'"); await pg.wait_for_timeout(800)
    ft = await pg.evaluate("document.querySelector('#content').innerText")
    fh = await pg.evaluate("document.querySelector('#content').innerHTML")
    r["fw_archived"] = "archived" in ft.lower() and "Agent Framework" in ft
    r["fw_not_old"] = "CrewAI and AutoGen (role-based and conversational multi-agent)" not in ft
    r["fw_resource"] = "learn.microsoft.com/en-us/agent-framework/overview" in fh
    r["fw_sub"] = "Microsoft Agent Framework (AutoGen successor)" in ft
    r["overflow_fw"] = await pg.evaluate("[...document.querySelectorAll('#content *')].filter(e=>e.getBoundingClientRect().right>window.innerWidth+2&&!e.closest('pre,svg,.mermaid-wrap')).length")
    # e-prompt has cookbook + tutorial
    await pg.evaluate("location.hash='#/lesson/e-prompt'"); await pg.wait_for_timeout(700)
    eh = await pg.evaluate("document.querySelector('#content').innerHTML")
    r["prompt_res"] = "prompt-eng-interactive-tutorial" in eh and "claude-cookbooks" in eh
    r["console"] = [e for e in errs if "favicon" not in e.lower() and "err_file_not_found" not in e.lower()]
    r["overflow"] = r["overflow_free"] + r["overflow_fw"]
    keys = ["nav_free", "addenda", "items", "free", "study", "archived", "no_affiliate_href", "paid_claude",
            "fw_archived", "fw_not_old", "fw_resource", "fw_sub", "prompt_res"]
    for k in keys:
        if not r[k]:
            bad.append(k)
    if r["overflow"]:
        bad.append("overflow:" + str(r["overflow"]))
    if r["console"]:
        bad.append("console:" + "; ".join(r["console"][:3]))
    if label == "desktop" and "--shots" in sys.argv:
        await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(600)
        await pg.evaluate("""() => {
          const el = [...document.querySelectorAll('.lib-item,.free-topic,h3')].find(e => /Claude Academy course catalog/.test(e.innerText));
          if (el) el.scrollIntoView({block:'center'});
        }""")
        await pg.screenshot(path=SS + "38-desktop-free-academy.png", full_page=False)
        await pg.evaluate("""() => {
          const el = [...document.querySelectorAll('.lib-item')].find(e => /GoogleCloudPlatform\\/generative-ai/.test(e.innerText));
          if (el) el.scrollIntoView({block:'center'});
        }""")
        await pg.screenshot(path=SS + "37-desktop-library-study-only.png", full_page=False)
        await pg.evaluate("location.hash='#/lesson/g-frameworks'"); await pg.wait_for_timeout(700)
        await pg.evaluate("""() => {
          const el = [...document.querySelectorAll('h3,p,li,.ltopic')].find(e => /Agent Framework \\(AutoGen successor\\)|AutoGen's GitHub/.test(e.innerText));
          if (el) el.scrollIntoView({block:'center'});
        }""")
        await pg.screenshot(path=SS + "39-desktop-frameworks-autogen.png", full_page=False)
    if label == "mobile" and "--shots" in sys.argv:
        await pg.evaluate("location.hash='#/free'"); await pg.wait_for_timeout(600)
        await pg.evaluate("""() => {
          const el = document.querySelector('.library-intro') || document.querySelector('#library');
          if (el) el.scrollIntoView({block:'start'});
        }""")
        await pg.screenshot(path=SS + "40-mobile-library.png", full_page=False)
    await ctx.close()
    return r, bad

async def main():
    # static checks first
    blob = (ROOT / "data/curriculum.json").read_text() + (ROOT / "index.html").read_text()
    href_hits = [n for n in AFF if n in blob and n != ""]
    # affiliate host may appear in addenda disclosure text, but never as a URL/href
    html = (ROOT / "index.html").read_text()
    if any(x in html for x in ("href=\"https://imp.i384100.net", "href=\"http://imp.i384100.net", "ojrq.net", "irclickid")):
        print("FAIL affiliate href in index.html"); sys.exit(1)
    urls = [i["url"] for i in cur["library"]["items"]] + [f["url"] for f in cur["freeCourses"]]
    if any(any(n in u for n in AFF) for u in urls):
        print("FAIL affiliate url in catalog"); sys.exit(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        d_r, d_bad = await run(b, {"width": 1280, "height": 800}, "desktop")
        m_r, m_bad = await run(b, {"width": 390, "height": 844}, "mobile")
        await b.close()
    print("desktop", {k: d_r[k] for k in d_r if k != "console"}, "bad", d_bad)
    print("mobile", {k: m_r[k] for k in m_r if k != "console"}, "bad", m_bad)
    if d_bad or m_bad:
        sys.exit(1)
    print("qa17 ok")

asyncio.run(main())
