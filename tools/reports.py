#!/usr/bin/env python3
"""Renders one branded white-paper PDF per research piece into out/site/reports/."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from playwright.sync_api import sync_playwright

E = html.escape
HI = {"svc-strategy": 0, "svc-bespoke": 2, "svc-fans": 4, "svc-nil": 6, "svc-womens": 8, "svc-retail": 10, "svc-risk": 0, "svc-research": 2}

CSS = """
@page{size:Letter;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font:10.5pt/1.55 Inter,Arial,sans-serif;color:#000;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:8.5in;height:11in;position:relative;overflow:hidden;page-break-after:always;padding:.7in .75in}
.pg:last-child{page-break-after:auto}
.blk{background:#000;color:#fff}
.stn{background:#ebeaeb}
.d{font-family:"Archivo Black",Inter,sans-serif;font-weight:400;letter-spacing:-.01em;line-height:1.02}
.top{display:flex;justify-content:space-between;align-items:center;font-size:9pt}
.logo{display:flex;align-items:center;gap:8px;font-family:"Archivo Black";font-size:12pt;letter-spacing:.06em}
.logo i{display:block;width:20px;height:9px;background:#a38fae;transform:skewX(-24deg)}
.cat{color:#a38fae;font-weight:600;font-size:11pt;margin:.55in 0 .14in}
h1{font-size:38pt;margin:0;max-width:6.6in}
.arena{margin:.25in -.3in 0}
.arena svg{width:100%;height:auto;display:block}
.sec{fill:rgba(255,255,255,.07)}.sec.on{fill:rgba(255,255,255,.13)}
.ct{fill:#8f8a93;font:500 13px Inter}
.cfoot{position:absolute;left:.75in;right:.75in;bottom:.6in;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(255,255,255,.25);padding-top:.18in}
.cfig{font-size:40pt;line-height:1}
.cfl{color:#b4afb7;max-width:3in;font-size:10pt;margin-top:6px}
.cmeta{text-align:right;color:#b4afb7;font-size:9pt}
.run{display:flex;justify-content:space-between;font-size:8.5pt;color:#5c5751;border-bottom:1px solid #000;padding-bottom:8px;margin-bottom:.35in}
h2{font-size:20pt;margin:0 0 .16in}
h3{font:700 10pt Inter;margin:0 0 8px;color:#5c5751}
.cols{display:grid;grid-template-columns:1.45fr 1fr;gap:.42in}
.cols p{margin:0 0 10px;font-size:11pt}
.kf{border-top:3px solid #000;padding-top:10px}
.kf .d{font-size:34pt}
.kf .l{color:#5c5751;margin:4px 0 14px}
.st{border-top:1px solid rgba(0,0,0,.18);padding:8px 0}
.st b{font-family:"Archivo Black";font-weight:400;font-size:14pt;display:block}
.st span{color:#5c5751;font-size:9pt}
.credit{font-size:9pt;color:#5c5751;margin-top:10px}
.inside{margin-top:.38in}
ol{list-style:none;margin:0;padding:0;counter-reset:c;columns:2;column-gap:.4in;border-top:3px solid #000}
ol li{counter-increment:c;break-inside:avoid;padding:8px 0 8px 26px;border-bottom:1px solid rgba(0,0,0,.18);position:relative;font-weight:500}
ol li::before{content:counter(c);position:absolute;left:0;font-family:"Archivo Black";color:#5c5751}
.note{position:absolute;left:.75in;right:.75in;bottom:.55in;font-size:8.5pt;color:#5c5751;border-top:1px solid rgba(0,0,0,.18);padding-top:8px;display:flex;justify-content:space-between}
.band2{position:absolute;left:0;right:0;bottom:0;height:2.6in;background:#000;color:#fff;padding:.5in .75in;display:flex;justify-content:space-between;align-items:flex-start;gap:.4in}
.band2 .fn{position:absolute;left:.75in;bottom:.4in;font-size:8pt;color:#8f8a93}
.help{display:grid;grid-template-columns:1fr 1fr;gap:.4in}
.help ul{list-style:none;margin:0;padding:0;border-top:3px solid #000}
.help li{padding:7px 0;border-bottom:1px solid rgba(0,0,0,.18)}
.mark{position:absolute;left:.6in;bottom:.95in;font-family:"Archivo Black";font-size:96pt;letter-spacing:-.03em;line-height:.8;color:#000}
.mark span{color:#a38fae}
.contact{position:absolute;left:.75in;right:.75in;bottom:.45in;display:flex;justify-content:space-between;font-size:9.5pt}
"""

def report_html(i, r):
    svc = next(s for s in B.SERVICES if s[0] == r["svc"])
    arena = B.resolve(B.track_svg(labels_on=False, hi=HI[r["svc"]], court_label="Veloxity Global research"), "static")
    stats = "".join('<div class="st"><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in r.get("stats", []))
    paras = "".join("<p>%s</p>" % E(p) for p in r["body"])
    credit = '<p class="credit">%s</p>' % E(r["credit"]) if r.get("credit") else ""
    covers = "".join("<li>%s</li>" % E(c) for c in r["covers"])
    more = [x for x in B.R if x["slug"] != r["slug"]][:5]
    more_li = "".join("<li>%s<br><span style=\"color:#5c5751;font-size:9pt\">veloxityglobal.com/%s</span></li>" % (E(x["short"]), x["slug"]) for x in more)
    svc_li = "".join("<li>%s</li>" % E(x) for x in svc[3][:7])
    return """<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s</style></head><body>
<section class="pg blk">
  <div class="top"><div class="logo"><i></i>VELOXITY GLOBAL</div><div>White paper · Research series</div></div>
  <div class="cat">%s</div>
  <h1 class="d">%s</h1>
  <div class="arena">%s</div>
  <div class="cfoot"><div><div class="d cfig">%s</div><div class="cfl">%s</div></div><div class="cmeta">veloxityglobal.com/%s</div></div>
</section>
<section class="pg">
  <div class="run"><span>Veloxity Global · %s</span><span>02</span></div>
  <div class="cols">
    <div><h2 class="d">Executive summary</h2>%s%s</div>
    <div><div class="kf"><div class="d">%s</div><div class="l">%s</div></div>%s</div>
  </div>
  <div class="inside"><h2 class="d" style="font-size:16pt">%s</h2><ol>%s</ol></div>
  <div class="band2"><div><div class="d" style="font-size:22pt;line-height:1.05">What does this mean for your organization?</div>
    <p style="margin:10px 0 0;color:#b4afb7;max-width:4.2in">We walk athletic departments, teams, leagues and brands through the findings and build the plan that follows. A first conversation is free.</p></div>
    <div style="text-align:right"><b style="color:#a38fae">info@veloxityglobal.com</b><br><span style="color:#b4afb7">veloxityglobal.com/contact</span></div>
    <div class="fn">Figures are Veloxity Global's own research and projections unless a source is named.</div></div>
</section>
<section class="pg stn">
  <div class="run" style="border-color:#000"><span>Veloxity Global · %s</span><span>03</span></div>
  <h2 class="d" style="font-size:26pt;max-width:5.8in">Turn this research into a plan for your organization</h2>
  <p style="max-width:5.6in;margin:0 0 .3in">Veloxity Global is a sports business consulting firm. We work with athletic directors, league commissioners, general managers, brands and investors on strategy, revenue growth and fan engagement.</p>
  <div class="help">
    <div><h3>How we can help: %s</h3><ul>%s</ul></div>
    <div><h3>More research</h3><ul>%s</ul></div>
  </div>
  <div class="mark">VELOXITY<span>.</span></div>
  <div class="contact"><b>info@veloxityglobal.com</b><span>veloxityglobal.com/contact</span></div>
</section>
</body></html>""" % (CSS, E(r["cat"]), E(r["title"]), arena, E(r["fig"]), E(r["figl"]), r["slug"],
                     E(r["short"]), paras, credit, E(r["fig"]), E(r["figl"]), stats,
                     E(r.get("covers_h", "What the full report covers")), covers,
                     E(r["short"]), E(svc[1]), svc_li, more_li)

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "reports")
    os.makedirs(out, exist_ok=True)
    only = sys.argv[1:]
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for i, r in enumerate(B.R):
            if only and r["slug"] not in only:
                continue
            pg.set_content(report_html(i, r), wait_until="load")
            pg.pdf(path=os.path.join(out, r["slug"] + ".pdf"), prefer_css_page_size=True, print_background=True)
            print("ok", r["slug"])
        b.close()
