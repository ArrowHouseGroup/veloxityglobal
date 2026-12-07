"""Social share images (1200x630) for www.veloxityglobal.com.

Writes tools/og/<name>.png: default.png for site pages, and one per white paper.
build.py copies them into site/og/. Run after changing a paper title or date:
    python3 tools/og.py            (all)
    python3 tools/og.py the-college-gm
"""
import os, sys, html, asyncio
sys.path.insert(0, os.path.dirname(__file__))
import build, papers
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "og")
LOGO = open(os.path.join(HERE, "brand", "logo-horizontal-white.svg")).read()
E = html.escape

COURT = """<svg class="court" viewBox="0 0 520 630" fill="none" stroke="#a38fae" stroke-width="2">
<rect x="40" y="40" width="460" height="550"/><line x1="40" y1="315" x2="500" y2="315"/>
<circle cx="270" cy="315" r="70"/><circle cx="270" cy="315" r="16" fill="#a38fae"/>
<rect x="190" y="40" width="160" height="130"/><path d="M190 170a80 80 0 0 0 160 0"/>
<rect x="190" y="460" width="160" height="130"/><path d="M190 460a80 80 0 0 1 160 0"/>
<path d="M90 40v60a180 180 0 0 0 360 0V40"/><path d="M90 590v-60a180 180 0 0 1 360 0v60"/></svg>"""

CSS = """*{margin:0;box-sizing:border-box}html,body{width:1200px;height:630px;background:#000;overflow:hidden}
.c{position:relative;width:1200px;height:630px;padding:64px 72px;display:flex;flex-direction:column;color:#fff;font-family:Inter,Arial,sans-serif}
.logo svg{height:30px;width:auto;display:block}
.court{position:absolute;right:-110px;top:0;height:630px;opacity:.28}
.c::before{content:'';position:absolute;inset:0;background:linear-gradient(90deg,#000 55%,rgba(0,0,0,.35) 85%,rgba(0,0,0,0));z-index:0}
.c>*:not(.court){position:relative;z-index:1}
.k{margin-top:auto;font:700 19px Inter;letter-spacing:.16em;text-transform:uppercase;color:#a38fae;display:flex;gap:16px;align-items:center}
.k i{display:block;width:46px;height:4px;background:#a38fae}
h1{font-family:"Archivo Black";font-weight:400;line-height:1.04;letter-spacing:-.005em;margin-top:22px;max-width:930px}
p{margin-top:22px;font:500 24px/1.4 Inter;color:#cfc9d3;max-width:820px}
.f{margin-top:34px;padding-top:20px;border-top:1px solid #333;display:flex;justify-content:space-between;font:600 19px Inter;color:#8f8a93;letter-spacing:.02em}
.f b{color:#fff;font-weight:600}"""

def card(kicker, title, sub, foot_left, maxfs=78):
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>%s</style></head><body data-max='%s'><div class='c'>%s"
            "<div class='logo'>%s</div><div class='k'><i></i>%s</div><h1>%s</h1>%s"
            "<div class='f'><span>%s</span><b>veloxityglobal.com</b></div></div></body></html>") % (
        CSS, maxfs, COURT, LOGO, E(kicker), E(title), "<p>%s</p>" % E(sub) if sub else "", E(foot_left))

def jobs():
    yield "default", card("Sports business consulting", "Strategy, research and revenue for the business of sport",
                          "For athletic directors, league commissioners, general managers and sports brands.",
                          "NIL · Women's sports · Fan engagement · Licensing", 58)
    for r in build.R:
        p = papers.PAPERS.get(r["slug"], {})
        t = r["title"][0].upper() + r["title"][1:]
        yield r["slug"], card("White paper" + (" · " + p["published"] if p.get("published") else ""), t, None,
                              "Complimentary research from Veloxity Global")

FIT = """() => {const h=document.querySelector('h1');let fs=document.body.dataset.max?+document.body.dataset.max:78;h.style.fontSize=fs+'px';
 const room=()=>document.querySelector('.f').getBoundingClientRect().bottom<=566+1 && h.getBoundingClientRect().height<=fs*1.04*3+2;
 while(!room()&&fs>34){fs-=2;h.style.fontSize=fs+'px'} return fs}"""

async def main(only):
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        for name, doc in jobs():
            if only and name not in only: continue
            await pg.set_content(doc); await pg.evaluate("document.fonts.ready")
            fs = await pg.evaluate(FIT)
            await pg.screenshot(path=os.path.join(OUT, name + ".png"))
            print("ok", name, fs)
        await b.close()

if __name__ == "__main__":
    asyncio.run(main(set(sys.argv[1:])))
