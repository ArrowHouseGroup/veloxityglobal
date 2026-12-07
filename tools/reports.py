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
.ctitle{position:absolute;left:.75in;right:1in;bottom:1.6in;border-left:3px solid #a38fae;padding-left:.35in}
.clabel{color:#a38fae;font-weight:600;font-size:12pt;letter-spacing:.02em;margin-bottom:.18in}
.ctitle h1{font-size:40pt;max-width:none;margin:0 0 .25in}
.csub{font-size:13pt;color:#fff}
.cdate{font-size:11pt;color:#b4afb7;margin-top:6pt}
.cfoot{position:absolute;left:.75in;right:.75in;bottom:.6in;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(255,255,255,.25);padding-top:.18in;font-size:9pt;color:#b4afb7}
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

def report_html(i, r, sub=None, date=None):
    svc = next(s for s in B.SERVICES if s[0] == r["svc"])
    stats = "".join('<div class="st"><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in r.get("stats", []))
    paras = "".join("<p>%s</p>" % E(p) for p in r["body"])
    credit = '<p class="credit">%s</p>' % E(r["credit"]) if r.get("credit") else ""
    covers = "".join("<li>%s</li>" % E(c) for c in r["covers"])
    more = [x for x in B.R if x["slug"] != r["slug"]][:5]
    more_li = "".join("<li>%s<br><span style=\"color:#5c5751;font-size:9pt\">veloxityglobal.com/%s</span></li>" % (E(x["short"]), x["slug"]) for x in more)
    svc_li = "".join("<li>%s</li>" % E(x) for x in svc[3][:7])
    return """<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s</style></head><body>
<section class="pg blk">
  <div class="top"><div class="logo"><i></i>VELOXITY GLOBAL</div></div>
  <div class="ctitle"><div class="clabel">White paper</div><h1 class="d">%s</h1><div class="csub">%s</div>%s</div>
  <div class="cfoot"><span>www.veloxityglobal.com</span><span>The very best the sports industry has to offer.</span></div>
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
</body></html>""" % (CSS, E(r["title"]), E(sub or r["cat"]), ('<div class="cdate">Published %s</div>' % E(date)) if date else "",
                     E(r["short"]), paras, credit, E(r["fig"]), E(r["figl"]), stats,
                     E(r.get("covers_h", "What the full report covers")), covers,
                     E(r["short"]), E(svc[1]), svc_li, more_li)

# ---------------------------------------------------------------- full white papers
from papers import PAPERS

PRINT_CSS = """
@page{size:Letter}
:root{--c:#000;--w:#fff;--s:#ebeaeb;--r:#a38fae;--ra:#5c5751;--g:#5c5751;--line:rgba(0,0,0,.16)}
*{box-sizing:border-box}
html,body{margin:0}
body{font:10.4pt/1.55 Inter,Arial,sans-serif;color:#111;-webkit-print-color-adjust:exact;print-color-adjust:exact}
p{margin:0 0 9pt}
.pp-sec{padding:0 0 14pt}
.pp-sec+.pp-sec{border-top:1px solid var(--line);padding-top:16pt}
.pp-sec.newpage{break-before:page;border-top:0;padding-top:0}
.pp-k{display:block;color:var(--ra);font-weight:600;font-size:9.5pt;margin-bottom:4pt;break-after:avoid}
.pp-h{font-family:"Archivo Black",Inter,sans-serif;font-weight:400;font-size:21pt;line-height:1.08;margin:0 0 12pt;break-after:avoid}
.pp-h3{font-weight:700;font-size:12pt;margin:14pt 0 6pt;break-after:avoid}
.pp-list{margin:0 0 10pt;padding-left:14pt}
.pp-list li{margin:0 0 5pt}
.pp-steps{display:grid;grid-template-columns:1fr 1fr;gap:0 18pt;border-top:2px solid #000;margin:0 0 12pt}
.pp-steps div{padding:8pt 0;border-bottom:1px solid var(--line);break-inside:avoid}
.pp-steps h3{font-size:10.5pt;margin:0 0 3pt}
.pp-steps p{margin:0;font-size:9.6pt;color:#2b2b2b}
.pp-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(1.4in,1fr));gap:0 16pt;border-top:2px solid #000;margin:2pt 0 12pt;break-inside:avoid}
.pp-stats div{padding:8pt 0;border-bottom:1px solid var(--line)}
.pp-stats b{display:block;font-family:"Archivo Black",Inter,sans-serif;font-weight:400;font-size:24pt;line-height:1;white-space:nowrap}
.pp-stats span{display:block;color:var(--g);font-size:9pt;margin-top:5pt}
.pp-stats b.l{font-size:16pt}
.pp-call{background:#000;color:#fff;padding:12pt 14pt;margin:4pt 0 12pt;break-inside:avoid}
.pp-call h3{color:var(--r);font-size:10pt;margin:0 0 4pt}
.pp-call p{margin:0}
.pp-quote{margin:10pt 0;padding:2pt 0 2pt 14pt;border-left:4px solid var(--r);break-inside:avoid}
.pp-quote p{font-size:12pt;line-height:1.45;font-weight:500;margin:0 0 5pt}
.pp-quote cite{font-style:normal;color:var(--g);font-size:9pt}
.pp-q{background:var(--s);padding:10pt 14pt;margin:4pt 0 12pt;break-inside:avoid}
.pp-q span{display:block;font-weight:700;font-size:9pt;color:var(--ra);margin-bottom:2pt}
.pp-q p{margin:0;font-weight:600;font-size:11pt}
.pp-pair{display:grid;grid-template-columns:1fr 1fr;gap:0 18pt;border-top:2px solid #000;margin:0 0 12pt;break-inside:avoid}
.pp-pair div{padding:8pt 0}
.pp-pair h3{font-size:10.5pt;margin:0 0 3pt}
.pp-pair p{margin:0;font-size:9.6pt}
.pp-scale{margin:6pt 0 12pt;padding:12pt;border:1px solid var(--line);break-inside:avoid}
.pp-scale figcaption{margin:0 0 8pt}
.pp-scale-in{display:grid;grid-template-columns:2.6in 1fr;gap:16pt;align-items:end}
.pp-svg{width:100%;height:auto;display:block}
.pp-scale ul{list-style:none;margin:0;padding:0}
.pp-scale li{display:flex;gap:7pt;align-items:baseline;padding:5pt 0;border-bottom:1px solid var(--line);font-size:9.6pt;flex-wrap:wrap}
.pp-scale i{width:10pt;height:10pt;flex:none;display:inline-block;transform:translateY(1pt)}
.pp-scale .sw0{background:#e3dde6}.pp-scale .sw1{background:#a38fae}.pp-scale .sw2{background:#000}.pp-scale .sw3{background:#000;border-radius:50%;width:4pt;height:4pt;margin:0 3pt}
.pp-note{color:var(--g);font-size:8.6pt;margin:8pt 0 0}
.pp-src{margin:0;padding-left:14pt;font-size:8.6pt;color:#333}
.pp-src li{margin:0 0 3pt}
.pp-end{break-before:page}
.pp-sec[id$="-trust"] .pp-steps{grid-template-columns:1fr;margin-top:6pt}
.pp-sec[id$="-trust"] .pp-steps div{display:grid;grid-template-columns:44pt 1fr;column-gap:12pt;padding:12pt 0;align-items:start}
.pp-sec[id$="-trust"] .pp-steps h3{grid-column:2;font-size:12.5pt;margin:0 0 3pt}
.pp-sec[id$="-trust"] .pp-steps p{grid-column:2;font-size:10.2pt}
.pp-sec[id$="-trust"] .pp-steps div::before{content:attr(data-l);grid-column:1;grid-row:1/3;font-family:"Archivo Black",Inter,sans-serif;font-size:34pt;line-height:.9;color:var(--r)}
.pp-tablewrap{margin:4pt 0 12pt;break-inside:avoid}
.pp-table{width:100%;border-collapse:collapse;font-size:8.8pt}
.pp-table th{text-align:left;font-weight:700;border-bottom:2px solid #000;padding:5pt 8pt 5pt 0;vertical-align:bottom}
.pp-table td{border-bottom:1px solid var(--line);padding:6pt 8pt 6pt 0;vertical-align:top}
.pp-table td:first-child{font-weight:600}
.pp-lines{margin:6pt 0 12pt;padding:12pt;border:1px solid var(--line);break-inside:avoid}
.pp-lines figcaption{margin:0 0 4pt}
.pp-legend{display:flex;gap:4pt 14pt;font-size:8.6pt;color:var(--g);margin-bottom:4pt}
.pp-legend i{display:inline-block;width:12pt;height:2.5pt;margin-right:4pt;vertical-align:middle}
.pp-chart svg{display:block;width:100%;height:auto}
.pp-chart .ax{font:12px Inter,Arial,sans-serif;fill:#5c5751}
.pp-chart .lb{font:13px Inter,Arial,sans-serif;fill:#000}
"""

NEW_PAGE = {"dodgers", "angel-city", "action", "leaders", "trust", "conclusion", "swift", "sponsorship", "roi", "sephora", "forward", "stories", "campus", "huddle", "actions", "global", "spend", "startups", "vc", "collectives", "steps", "impact", "licensing", "recommendations", "spending", "charity", "nascar", "takeaways", "greenfield", "outlook", "evolution", "asset-class", "money", "focus", "market", "season", "role", "why", "recs", "revenue", "whys", "investment", "risks", "risks-2", "trends", "overview", "players", "women-apparel", "elite", "cases", "hire", "pr-stunt", "playbook", "announcement", "post", "projections", "businesses"}

def paper_body_html(r, paper):
    import re
    html = B.render_paper(r["slug"], paper)
    # TRUST steps: show each step's letter large in the margin
    html = re.sub(r'<div><h3>([A-Z]) \u00b7 ', lambda m: '<div data-l="%s"><h3>%s \u00b7 ' % (m.group(1), m.group(1)), html)
    for sid in NEW_PAGE:
        html = html.replace('<section class="pp-sec" id="%s-%s">' % (r["slug"], sid), '<section class="pp-sec newpage" id="%s-%s">' % (r["slug"], sid))
    return '<!DOCTYPE html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (PRINT_CSS, html)

def cover_and_back(r, paper):
    """Cover and back page reuse the brief's design; returns (cover html, back html)."""
    full = report_html(B.R.index(r), r, sub=paper["subtitle"], date=paper["published"])
    head, rest = full.split("<section class=\"pg blk\">", 1)
    cover, rest = rest.split("</section>", 1)
    back = rest.split("<section class=\"pg stn\">", 1)[1].split("</section>", 1)[0]
    back = back.replace('<div class="run" style="border-color:#000"><span>Veloxity Global · %s</span><span>03</span></div>' % E(r["short"]), "")
    return (head + '<section class="pg blk">' + cover + "</section></body></html>",
            head + '<section class="pg stn">' + back + "</section></body></html>")

def build_full(pg, r, paper, path):
    from pypdf import PdfWriter
    import tempfile
    tmp = tempfile.mkdtemp()
    cover_html, back_html = cover_and_back(r, paper)
    pg.set_content(cover_html, wait_until="load")
    pg.pdf(path=os.path.join(tmp, "a.pdf"), prefer_css_page_size=True, print_background=True)
    pg.set_content(paper_body_html(r, paper), wait_until="load")
    hdr = ('<div style="font:8px Inter,Arial;color:#5c5751;width:100%%;padding:0 0.75in;display:flex;justify-content:space-between">'
           '<span><b style="color:#000">VELOXITY GLOBAL</b> \u00b7 %s</span><span>White paper</span></div>') % E(r["short"])
    ftr = ('<div style="font:8px Inter,Arial;color:#5c5751;width:100%;padding:0 0.75in;display:flex;justify-content:space-between">'
           '<span>www.veloxityglobal.com</span><span class="pageNumber"></span></div>')
    pg.pdf(path=os.path.join(tmp, "b.pdf"), format="Letter", print_background=True, display_header_footer=True,
           header_template=hdr, footer_template=ftr, margin={"top": "0.7in", "bottom": "0.65in", "left": "0.75in", "right": "0.75in"})
    pg.set_content(back_html, wait_until="load")
    pg.pdf(path=os.path.join(tmp, "c.pdf"), prefer_css_page_size=True, print_background=True)
    w = PdfWriter()
    for f in ("a", "b", "c"):
        w.append(os.path.join(tmp, f + ".pdf"))
    w.add_metadata({"/Title": r["title"], "/Author": "Veloxity Global", "/Subject": paper["subtitle"]})
    with open(path, "wb") as fh:
        w.write(fh)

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
            path = os.path.join(out, r["slug"] + ".pdf")
            if r["slug"] in PAPERS:
                build_full(pg, r, PAPERS[r["slug"]], path)
            else:
                pg.set_content(report_html(i, r), wait_until="load")
                pg.pdf(path=path, prefer_css_page_size=True, print_background=True)
            print("ok", r["slug"])
        b.close()
