#!/usr/bin/env python3
"""Builds the Veloxity Global site two ways from one source:
   1. out/site/  - static pages at the original URLs (/information, /all-research, ...)
   2. out/preview.html - one-file preview with hash routing, for the artifact."""
import html, json, os, re, shutil

BASE = "https://www.veloxityglobal.com"
EMAIL = "info@veloxityglobal.com"
E = html.escape

# ---------------------------------------------------------------- data
SERVICES = [
  ("svc-strategy", "Strategy and growth", "For athletic directors, commissioners, team executives and investors planning the next stage.",
   ["Sports industry strategy consulting", "Revenue growth planning", "Operational readiness and organizational scaling",
    "Feasibility studies", "Business and investment due diligence", "New business creation",
    "Go-to-market and new product strategy", "Annual strategy planning and forecasting"],
   [("the-college-gm", "The rise of the GM in college sports"), ("the-future-of-sports", "The future of sports")]),
  ("svc-bespoke", "Strategic and bespoke research", "For leaders who need an answer to their own question, backed by evidence, before they commit.",
   ["Custom research on your organization's question", "Market sizing and feasibility research", "Fan and consumer research",
    "Competitive and peer benchmarking", "Revenue opportunity analysis", "Sponsor and partner landscape research",
    "Policy and regulatory scans", "Private board briefings or co-branded white papers"],
   [("strategic-research", "How bespoke research works"), ("gen-z-women-and-sports", "Example: Gen Z women and sports")]),
  ("svc-fans", "Fan engagement and marketing", "For teams and leagues that want fans who show up, spend and stay.",
   ["Fan engagement strategy", "Season-long promotional campaigns", "Activation coordination",
    "Athlete appearances and events", "PR, communications and image strategy", "Crisis management"],
   [("bills-mafia-and-fan-engagement", "What Bills Mafia teaches about fan engagement"), ("ice-raids-and-la-sports", "Crisis, culture and credibility")]),
  ("svc-nil", "NIL strategy", "For athletic departments, collectives and athletes building NIL programs that last.",
   ["NIL strategy and program design", "NIL management and oversight", "NIL deal creation and brand development",
    "Entrepreneur services for student athletes", "NIL platform creation"],
   [("college-nil-a-dumpster-fire", "College NIL: a dumpster fire"), ("nil-entrepreneur-services-trend", "Entrepreneur services and NIL")]),
  ("svc-womens", "Women's sports growth", "For leagues, teams, brands and investors moving into the fastest-growing part of the industry.",
   ["Women's sports market entry and growth strategy", "Sponsorship and brand partnership strategy",
    "NIL brand development for women student athletes", "Gen Z audience strategy"],
   [("white-paper-womens-sports-in-2025", "Women's sports: strategic outlook for 2025"), ("gen-z-women-and-sports", "Gen Z women and sports")]),
  ("svc-retail", "Retail, licensing and ecommerce", "For university and pro team stores, licensees and brands.",
   ["Online team store management", "Omni-channel team store solutions", "Game day and in-venue retail",
    "Exclusive and licensed product solutions", "Luxury licensing strategy", "Multimedia rights (MMR)",
    "Website and ecommerce audits and redesign"],
   [("white-paper-2024-holiday-team-stores-look-back", "2024 holiday team stores look back"), ("the-future-of-luxury-licensing-in-sports", "The future of luxury licensing")]),
  ("svc-risk", "Betting, risk and operations", "For operators and organizations working in regulated or high-pressure areas.",
   ["Sports betting oversight and analysis", "State and federal betting regulation assessments", "Platform migration",
    "RFP creation and management", "Technology and app development"],
   [("enterprise-ai-and-college-sports", "Enterprise AI and college sports")]),
  ("svc-research", "Training and community", "For teams that need to be ready, and organizations investing in their communities.",
   ["Customized training solutions", "Ethics and leadership assessments", "Scenario-based leadership workshops",
    "Sports innovation and value creation programs", "Charitable and community planning"],
   [("youth-sports-psychologists", "Sports psychology in youth sports"), ("flag-football-and-the-nfl", "Flag football and the NFL")]),
]

R = [
 dict(slug="ice-raids-and-la-sports", cat="Fans and culture", svc="svc-fans",
  title="Crisis, culture and credibility: what the Dodgers' silence and Angel City FC's action teach us about modern fans",
  short="LA Dodgers crisis", fig="0.13%", figl="of Dodgers revenue went to the community relief fund",
  credit="By Kayte Malik of Veloxity Global with Amy Durrence and Jenna Gerry of Broad Consultants. Community perspective by Vladimir De Jesus Santos. Published December 18, 2025.",
  desc="A sports ethics case study: how the LA Dodgers and Angel City FC responded to the June 2025 ICE operations in Los Angeles, and what values-driven fans now expect from teams.",
  body=["Over five months, Veloxity Global and Broad Consultants studied how the Los Angeles Dodgers and Angel City FC responded publicly to the 2025 immigration enforcement operations in Los Angeles.",
        "The finding: fans now behave like stakeholders. They expect clubs to act on stated values, and they judge the response in real time through social media, supporter groups and local press. A community perspective in the report argues the Dodgers' donation arrived too late and without enough transparency to rebuild trust, and that an earlier statement and support for legal services would have landed better.",
        "The case is built to be used: as an ethics and leadership assessment, a scenario-based discussion for front offices, and an organizational readiness review."],
  covers=["How fandom is changing", "The values-driven fan", "How fans read the Dodgers' response", "Key takeaways from the community", "Ethics and leadership assessment", "Scenario-based discussion tool", "Organizational readiness review"]),
 dict(slug="gen-z-women-and-sports", cat="Women's sports", svc="svc-womens",
  title="Redefining global fandom, influence and purpose: Gen Z women and sports",
  short="Gen Z women and sports", fig="79%", figl="of Gen Z women identify as sports fans",
  credit="Developed with Amy Durrence and Jenna Gerry of Broad Consultants.",
  desc="White paper on Gen Z women as a social and economic force in sports fandom, with a Sephora case study and growth projections for women's sports.",
  body=["Gen Z women are turning sports fandom into both a movement and a market. The report finds most of them call themselves fans, and two in three engage by watching or playing.",
        "It projects women's sports revenue rising from $1.5 billion in 2025 to as much as $28 billion by 2045, and finds sponsorships aimed at this audience earn two to three times the earned-media return of traditional campaigns.",
        "The case study follows Sephora from its partnership with Unrivaled to sponsorships of the Toronto Tempo and Golden State Valkyries, as a model for brands that want in early."],
  stats=[("$1.5B → $28B", "women's sports revenue, 2025 to 2045 (projection)"), ("2–3×", "earned-media ROI vs. traditional campaigns"), ("66%", "engage by watching or playing")],
  covers=["Gen Z women and sports", "Purpose-driven branding and returns", "Case study: Sephora's play for Gen Z women fans"]),
 dict(slug="nil-entrepreneur-services-trend", cat="NIL", svc="svc-nil",
  title="How entrepreneur services are shaping the next wave of NIL programming",
  short="Entrepreneur services and NIL", fig="17.7%", figl="of student athletes take 85–90% of NIL earnings",
  credit="Published April 24, 2025. With thanks to Haneen Rashwan, Baylor's Director of NIL Administration; Brandon Wimbush, former Notre Dame quarterback and startup founder; and Baylor athletes Devin Turner and Cole Posey.",
  desc="How universities are adding entrepreneurship programs to NIL, with examples from Baylor, Texas and Arizona State.",
  body=["Most NIL money goes to a small group of athletes, mostly in football and men's basketball. That gap is pushing schools to help every athlete build a business, not just sign deals.",
        "The report profiles Baylor's NILXCEL, with mentorship, legal help and financial guidance through Startup Waco and GXG; the Texas One Fund; and Arizona State's Student Athlete Venture Studio with GoDaddy, which serves over 650 athletes. It also follows athletes who built companies, including Devin Turner (Blessing Packs) and Cole Posey (Hondo Hat Co.).",
        "It closes with practical strategies for NIL directors: entrepreneurial education, mentorship, and access to funding and legal support."],
  covers=["How entrepreneur services are shaping NIL programming", "NIL success stories", "Real-world program examples", "Strategies for NIL directors"]),
 dict(slug="bills-mafia-and-fan-engagement", cat="Fans and culture", svc="svc-fans",
  title="What Bills Mafia can teach us about fan engagement strategies: a case study on fan loyalty",
  short="Bills Mafia and fan engagement", fig="$100K+", figl="a year spent by Bills fans on tables to break (Veloxity estimate)",
  credit="Published January 19, 2025.",
  desc="Case study on fan loyalty: the traditions, charity and community of Bills Mafia, and five takeaways for teams and leagues.",
  body=["Bills Mafia is one of the most recognizable fan bases in the NFL. This case study looks at its traditions, its charitable work and its community-first culture, and how that loyalty has turned into revenue.",
        "It compares Buffalo's fans with NASCAR fans of the late 1990s and early 2000s, looks at how fan behavior is changing, and ends with five takeaways for building emotional connection and long-term engagement. Written for teams, leagues and fan engagement professionals."],
  covers=["History of Bills Mafia", "Comparison to NASCAR fans, late 1990s to early 2000s", "Changing trends in fan behavior", "Challenges in fan engagement", "Five key takeaways"]),
 dict(slug="enterprise-ai-and-college-sports", cat="College athletics", svc="svc-risk",
  title="Revolutionizing college athletics: harnessing enterprise AI for growth",
  short="Enterprise AI and college sports", fig="$1B+", figl="invested in sports-specific enterprise AI",
  credit="By Kayte Malik and Markus Stevenson. Published April 7, 2025.",
  desc="How enterprise AI can modernize college athletic departments: use cases, universities already using AI, vendor comparisons, costs, investors and six steps to take now.",
  body=["Enterprise AI is reaching college athletics through operations, fan engagement and NIL management.",
        "Rice partnered with BeOne Sports on motion-capture analytics for athlete care and injury prevention. Florida built infrastructure that uses wearable sensors and health data to guide training. Ohio State uses real-time data to manage stadium crowds.",
        "NIL collectives are further behind. Platforms like Opendorse (brand matching, earnings tracking, compliance) and INFLCR (AI content tools) exist, but many collectives aren't yet set up to use them."],
  covers=["University adoption of enterprise AI", "Are NIL collectives using enterprise AI?"]),
 dict(slug="the-college-gm", cat="College athletics", svc="svc-strategy",
  title="The rise of the GM in college sports: a playbook for success",
  short="The college GM", fig="$65K", figl="average annual salary for a GM in the sports industry (2025)",
  credit="Published March 5, 2025.",
  desc="A playbook for announcing and launching a general manager in college athletics, and the five core responsibilities of the role.",
  body=["Universities are hiring general managers, some of them very high profile, to drive revenue, raise brand visibility and compete in the NIL era.",
        "The white paper is a step-by-step playbook for announcing and launching a college GM so the hire pays off in performance, reputation and revenue."],
  covers=["Leading athletic programs in line with institutional goals", "Maximizing revenue from media rights, sponsorships, tickets and NIL",
          "Building the brand across media and digital", "Bringing data-driven strategy and operational efficiency", "Leading recruitment and talent pipelines"],
  covers_h="Core responsibilities of a college GM"),
 dict(slug="youth-sports-psychologists", cat="Youth sports", svc="svc-research",
  title="The business of sports psychology in youth sports: rising demand and the investment by parents",
  short="Sports psychology in youth sports", fig="$2K–$10K", figl="a year parents spend on private coaching and mental performance training (NASP)",
  credit="Published March 20, 2025.",
  desc="Why demand for youth sports psychologists is rising, what parents spend, how NIL adds pressure on young athletes, and the market potential.",
  body=["Travel teams and elite youth leagues have grown fast, and sports psychology has moved from elite adult athletes to young ones. Performance pressure and mental health awareness have made it a regular part of training.",
        "The path: a bachelor's in psychology, kinesiology or a related field, then a master's (about two years) or doctorate, plus internships. Clinical work needs state licensure, including the EPPP exam and supervised hours. For non-clinical work, the AASP Certified Mental Performance Consultant credential is the alternative. Programs named include Denver, UNC Greensboro, Florida State, Boston University and Missouri."],
  stats=[("$40–60K", "first five years"), ("$60–100K", "5–10 years"), ("$100–150K+", "after 10–15 years")],
  covers=["How to become a youth sports psychologist", "Top academic programs in the U.S.", "Earnings for sports psychologists as of 2025"]),
 dict(slug="the-future-of-luxury-licensing-in-sports", cat="Licensing and retail", svc="svc-retail",
  title="The future of luxury licensing in sports apparel: 2030 projections",
  short="Luxury licensing", fig="$25B", figl="projected luxury sports licensing market by 2030",
  credit="Published February 2, 2025.",
  desc="Five-year outlook for luxury licensing in sports apparel: market growth to $25B by 2030 and where the opportunities are.",
  body=["Fashion houses partnering with sports organizations are reshaping premium sportswear. The report projects the luxury sports licensing market growing from about $10 billion in 2023 to $25 billion by 2030, twice the pace of sports apparel overall.",
        "Growth comes from luxury-sports collaborations, premium athleisure, Asia-Pacific expansion and fashion's bigger role in sports culture. The open lanes: women's sports and elite niches like equestrian, polo and Formula 1."],
  stats=[("$10B → $25B", "market size, 2024 to 2030"), ("16%", "projected annual growth, 2024–2030")],
  covers=["Market size and growth", "Growth drivers", "Opportunities in women's sports and elite niches"]),
 dict(slug="college-nil-a-dumpster-fire", cat="NIL", svc="svc-nil",
  title="College NIL: a dumpster fire",
  short="College NIL: a dumpster fire", fig="8–15%", figl="athletes' typical share of group-licensed product revenue",
  credit="Published January 2025.",
  desc="2025 white paper on how NIL widened the gap between Power 4 and mid-major programs, and who really earns from group licensing.",
  body=["NIL has widened the gap between Power 4 programs and everyone else. P4 schools can put together multimillion-dollar packages through boosters and collectives; mid-majors lack the money, alumni networks and brand to compete, and lose players to the transfer portal as soon as they break out. The report expects the gap to keep growing toward 2030.",
        "Group licensing doesn't fix it. On a jersey, the supplier, licensing agency, university and retailer take most of the revenue, and agent fees cut the athlete's share further. The paper ends with recommendations on regulation, athlete empowerment and new revenue models."],
  stats=[("50%", "supplier (illustrative split)"), ("20%", "licensing agency"), ("10%", "retailer"), ("5%", "university")],
  covers=["The growing gap in funding and recruitment", "The future of mid-majors and non-P4 schools", "NIL and group licensing challenges", "Recommendations"]),
 dict(slug="white-paper-womens-sports-in-2025", cat="Women's sports", svc="svc-womens",
  title="The rocket ship that is women's sports: strategic outlook for 2025",
  short="Women's sports in 2025", fig="$3.5–4.2B", figl="in new revenue by 2030",
  credit="Published December 2024.",
  desc="Strategic outlook for women's sports: $3.5B to $4.2B in greenfield revenue by 2030 across merchandise, digital, experiences and ecommerce.",
  body=["Women's sports is becoming a high-growth investment sector. Rising viewership and revenue streams that are still mostly untapped put $3.5 to $4.2 billion of new revenue on the table by 2030.",
        "The report maps four opportunities: merchandising, digital content, experiential marketing and team ecommerce."],
  covers=["Merchandising", "Digital content", "Experiential marketing", "Team ecommerce"]),
 dict(slug="flag-football-and-the-nfl", cat="Pro leagues", svc="svc-research",
  title="Flagging the future: how the NFL is tackling new opportunities with flag football",
  short="Flag football and the NFL", fig="$250M–$500M", figl="estimated annual revenue to the NFL from flag football",
  credit="Published February 9, 2025.",
  desc="The investment, revenue and risks of the NFL's push into flag football, from youth programs to the LA 2028 Olympics.",
  body=["The NFL is betting on flag football to widen access, improve player safety and grow the game worldwide. The report estimates the investment across youth programs, pro leagues, media rights and international outreach, and projects break-even in five to seven years.",
        "Momentum is building: Roger Goodell's advocacy, NFL partnerships with college athletic departments, games in Brazil and the UK, and flag football's Olympic debut at LA 2028."],
  covers=["Growth potential and market opportunities", "Investment required", "Revenue from sponsorship, media and global expansion", "Risks", "Key developments"]),
 dict(slug="white-paper-2024-holiday-team-stores-look-back", cat="Licensing and retail", svc="svc-retail",
  title="2024 holiday university team stores look back",
  short="2024 holiday team stores", fig="$720K", figl="estimated annual ecommerce sales per U.S. college store",
  credit="Published January 2025.",
  desc="How leading team store providers, sideline brands and ecommerce strategies drove university team store revenue in the 2024 holidays.",
  body=["A look back at the 2024 holiday season for licensed apparel and university team stores: how leading team store providers, sideline brands and ecommerce strategies drove revenue.",
        "It covers back-to-school testing, cross-selling, and how championship wins move sales, with lessons for retailers planning 2025."],
  covers=["Team store providers and sideline brands", "Ecommerce strategy", "Back-to-school testing", "Cross-selling", "The championship effect"]),
 dict(slug="the-future-of-sports", cat="Industry outlook", svc="svc-strategy",
  title="The future of sports",
  short="The future of sports", fig="$500M+", figl="NFL revenue from international games in 2022",
  credit="Published January 28, 2025.",
  desc="What college and pro sports leaders should prepare for: globalization, streaming, athlete empowerment, AI and smart stadiums.",
  body=["Sports leaders have to adapt to new technology, new fan habits and social change at once. The report sets out what to prepare for.",
        "Globalization: build local content and partnerships for Asia and Africa as the NFL expands into Ireland, Australia and Spain. Media: streaming becomes the main revenue source, so spread rights across OTT and social. Athletes: they are brands now, and should help shape the sport. Technology: AI, smart stadiums like SoFi with over 30,000 IoT sensors, and digital-first engagement."],
  stats=[("$1.6B", "AI's added economic value in sports by 2025 (PwC)"), ("$4.3B", "smart stadium market"), ("2026", "streaming overtakes traditional TV (forecast)")],
  covers=["Rapid globalization", "Media partnerships and broadcast change", "Athlete empowerment", "NFL global expansion", "Women's flag football", "Esports in college", "AI, smart stadiums and digital engagement"]),
]
RS = {r["slug"]: r for r in R}
CATS = []
for r in R:
    if r["cat"] not in CATS: CATS.append(r["cat"])

RESULTS = [("$1M", "raised for a sports startup", "Due diligence and fundraising plan"),
           ("$1M", "new revenue in 2 months", "Live shopping channel for a collectibles business"),
           ("+220%", "year-over-year growth", "University team store optimization")]

# ---------------------------------------------------------------- shared css
CSS = r"""
/* VOICE  occasion: a luxury house's lookbook crossed with an F1 team's technical sheet
   IDEA   the arena: seating plan for services, standings board for research
   PICTURE an overhead arena plan, court at centre, bowl sections named for practice areas, a purple light sweeping the bowl
   COLOUR the original Squarespace palette: black, white, light grey #ebeaeb, lavender-grey accent #bdb2c3, warm grey #5c5751
   TYPE   Archivo expanded 800 for display, Archivo for text
   LAYOUT wide headline top-left over full-width circuit; bands alternate carbon / white / stone */
:root{color-scheme:light;--c:#000;--w:#fff;--s:#ebeaeb;--r:#a38fae;--ra:#5c5751;--g:#5c5751;--gd:#b4afb7;--line:rgba(0,0,0,.14);--lined:rgba(255,255,255,.16)}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--w);color:var(--c);font:16.5px/1.6 Archivo,"Helvetica Neue",Arial,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
a{color:inherit}
img{max-width:100%}
.wrap{max-width:1240px;margin:0 auto}
.band{padding:clamp(40px,6vw,96px) max(5vw,16px)}
.dark{background:var(--c);color:var(--w)}
.stone{background:var(--s)}
.red{background:var(--r);color:var(--c)}
.x{font-stretch:125%;font-weight:800;letter-spacing:-.02em;line-height:1.05;text-wrap:balance}
h1.x{font-size:clamp(34px,5.4vw,64px);margin:0 0 20px}
h2.x{font-size:clamp(26px,3.4vw,40px);margin:0 0 18px}
h3{font-stretch:112%;font-weight:700;font-size:19px;line-height:1.25;margin:0 0 8px}
p{margin:0 0 14px;max-width:68ch}
.lede{font-size:clamp(17px,1.6vw,20px);line-height:1.5;color:var(--g)}
.dark .lede,.dark .mut{color:var(--gd)}
.mut{color:var(--g);font-size:15px}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 22px;border:1.5px solid currentColor;text-decoration:none;font-weight:700;font-stretch:112%;font-size:15px;transition:background .2s,color .2s}
.btn:hover{background:var(--c);color:var(--w);border-color:var(--c)}
.dark .btn:hover{background:var(--w);color:var(--c);border-color:var(--w)}
.btn.go{background:var(--r);border-color:var(--r);color:var(--c)}
.btn.go:hover{background:var(--w);color:var(--c);border-color:var(--w)}
.dark .kicker{color:var(--r)}
.tower.lt .p::before{background:var(--ra)}
.row{display:flex;flex-wrap:wrap;gap:12px}
:focus-visible{outline:2px solid currentColor;outline-offset:3px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}

/* nav */
.nav{position:sticky;top:0;z-index:20;background:var(--c);color:var(--w);border-bottom:1px solid var(--lined)}
.nav{padding:0 max(5vw,16px)}
.nav .wrap{display:flex;align-items:center;gap:20px;min-height:68px;flex-wrap:wrap}
.logo{font-stretch:125%;font-weight:900;font-size:20px;letter-spacing:.04em;text-decoration:none;display:flex;align-items:center;gap:10px}
.logo i{width:22px;height:10px;background:var(--r);transform:skewX(-24deg);display:block}
.nav nav{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap}
.nav nav a{text-decoration:none;font-size:15px;padding:10px 12px;color:var(--gd)}
.nav nav a:hover,.nav nav a.on{color:var(--w)}
.nav nav a.cta{color:var(--c);background:var(--r);padding:10px 16px;margin-left:6px}
@media(max-width:720px){.nav .wrap{padding-block:10px;gap:8px}.nav nav{margin-left:0;width:100%}.nav nav a{padding:8px 10px;font-size:14px}.nav nav a.cta{margin-left:auto}}

/* hero */
.hero{padding-bottom:clamp(36px,5vw,80px)}
.hero .top{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(24px,4vw,64px);align-items:end}
.hero h1.x{margin:0}
.hero .top p.lede{margin-bottom:0}
.who{display:grid;grid-template-columns:repeat(auto-fit,minmax(13em,1fr));margin-top:clamp(28px,4vw,48px);border-top:1px solid var(--lined)}
.who span{display:block;padding:14px 16px 14px 0;font-size:15px;color:var(--gd)}
.who b{display:block;color:var(--w);font-weight:600}
.track{margin-top:clamp(24px,4vw,48px);padding-top:clamp(36px,5vw,80px);border-top:1px solid var(--lined)}
.track svg{display:block;width:100%;height:auto;max-height:520px}
.track text{font:600 13px Archivo,Arial,sans-serif;font-stretch:112%;fill:#fff;paint-order:stroke;stroke:var(--c);stroke-width:5px}
.track .n{fill:var(--r)}
.legend{display:none;list-style:none;margin:0;padding:8px 0 0;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 16px}
.legend li{padding:8px 0;border-bottom:1px solid var(--lined);font-size:14px}
.legend a{text-decoration:none}
.legend b{color:var(--r);font-stretch:125%;margin-right:6px}
@media(max-width:600px){.track text{display:none}.legend{display:grid}.hero{padding-bottom:40px}}
.sec{fill:rgba(255,255,255,.05);stroke:none}
.sec.on{fill:rgba(255,255,255,.11)}
.lit{fill:var(--r);opacity:0;animation:sweep 12s linear infinite}
@keyframes sweep{0%{opacity:0}3%{opacity:.9}9%{opacity:.9}14%{opacity:0}100%{opacity:0}}
.track .ct{fill:#8f8a93;font-weight:500}
@media(max-width:820px){.hero .top{grid-template-columns:minmax(0,1fr)}}

/* figures */
.figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(15em,1fr));border-top:2px solid var(--c)}
.figs div{padding:22px 24px 6px 0;border-bottom:1px solid var(--line)}
.figs b{display:block;overflow:hidden;font-stretch:125%;font-weight:800;font-size:clamp(40px,5vw,64px);line-height:1;letter-spacing:-.03em;white-space:nowrap}
.figs b em{font-style:normal;color:var(--ra)}
.dark .figs b em{color:var(--r)}
.figs span{display:block;font-weight:600;margin-top:10px}
.figs small{display:block;color:var(--g);font-size:14px;margin:2px 0 14px}
.dark .figs{border-color:var(--w)}.dark .figs div{border-color:var(--lined)}.dark .figs small{color:var(--gd)}

/* spec sheet grid of services */
.spec{display:grid;grid-template-columns:repeat(auto-fit,minmax(17em,1fr));border-top:2px solid var(--c);border-left:1px solid var(--line)}
.spec a{display:block;padding:22px 22px 26px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);text-decoration:none;transition:background .2s}
.spec a:hover{background:var(--w)}
.spec .k{font-stretch:125%;font-weight:800;color:var(--ra);font-size:14px;display:block;margin-bottom:26px}
.spec p{font-size:15px;color:var(--g);margin:0}

/* timing tower */
.tower{border-top:2px solid currentColor}
.tower a{display:grid;grid-template-columns:3.2em minmax(0,1fr) auto auto;gap:18px;align-items:center;padding:16px 0;border-bottom:1px solid var(--lined);text-decoration:none}
.stone .tower a,.tower.lt a{border-color:var(--line)}
.tower .p{font-stretch:125%;font-weight:800;font-size:15px}
.tower .p::before{content:"";display:inline-block;width:4px;height:18px;background:var(--r);vertical-align:-3px;margin-right:9px}
.tower .t{font-weight:600;font-size:17px;line-height:1.3}
.tower .c{font-size:14px;color:var(--gd);white-space:nowrap}
.tower.lt .c{color:var(--g)}
.tower .f{font-stretch:125%;font-weight:800;font-size:18px;white-space:nowrap;text-align:right;min-width:6.5em}
.tower a:hover .t{text-decoration:underline;text-underline-offset:4px}
@media(max-width:700px){.tower a{grid-template-columns:2.6em minmax(0,1fr) auto;row-gap:2px}.tower .c{grid-column:2;grid-row:2}.tower .f{grid-column:3;grid-row:1/3;min-width:0;font-size:15px}}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px}
.chips button{font:600 14px Archivo,Arial,sans-serif;min-height:40px;padding:0 16px;border:1.5px solid var(--c);background:none;color:var(--c);cursor:pointer}
.chips button[aria-pressed=true]{background:var(--c);color:var(--w)}

/* two-column section */
.two{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(24px,5vw,80px)}
@media(max-width:760px){.two{grid-template-columns:minmax(0,1fr)}}
.svc{padding:clamp(28px,4vw,48px) 0;border-top:1px solid var(--line)}
.svc:first-of-type{border-top:2px solid var(--c)}
.svc ul{list-style:none;margin:0 0 18px;padding:0;columns:2 16em;column-gap:32px}
.svc li{padding:9px 0;border-bottom:1px solid var(--line);break-inside:avoid;font-weight:500}
.rel{font-size:15px}
.rel a{display:inline-block;margin:0 16px 6px 0;font-weight:600;text-underline-offset:4px}

/* article */
.ahero{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(24px,5vw,72px);align-items:end}
.big{font-stretch:125%;font-weight:800;font-size:clamp(52px,8vw,112px);line-height:.95;letter-spacing:-.04em;white-space:nowrap;overflow:hidden}
.big+p{margin-top:14px;color:var(--gd);font-size:17px}
.kicker{font-weight:600;color:var(--ra);margin-bottom:14px;display:block;text-decoration:none}
@media(max-width:820px){.ahero{grid-template-columns:minmax(0,1fr)}}
.covers{list-style:none;padding:0;margin:0;border-top:2px solid var(--c);counter-reset:c}
.covers li{display:grid;grid-template-columns:2.4em minmax(0,1fr);padding:12px 0;border-bottom:1px solid var(--line);font-weight:500;counter-increment:c}
.covers li::before{content:counter(c);font-stretch:125%;font-weight:800;color:var(--ra);font-size:14px;padding-top:2px}
.pager{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1px;background:var(--line)}
.pager a{background:var(--w);padding:22px 0;text-decoration:none;font-weight:600}
.pager a:last-child{text-align:right}
.pager small{display:block;color:var(--g);font-weight:400;font-size:14px}

/* forms */
form{display:grid;gap:16px;max-width:640px}
label{display:grid;gap:6px;font-weight:600;font-size:15px}
input,select,textarea{font:16px Archivo,Arial,sans-serif;padding:13px 14px;border:1.5px solid var(--c);background:var(--w);color:var(--c);border-radius:0;width:100%}
textarea{min-height:150px;resize:vertical}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(14em,1fr));gap:16px}
.check{display:flex;gap:10px;align-items:center;font-weight:500}
.check input{width:22px;height:22px}
button.btn{font-family:inherit;cursor:pointer;background:var(--c);color:var(--w);border-color:var(--c);border-color:var(--r);justify-self:start}
.status{font-weight:600;min-height:1.5em}
.side{border-top:2px solid var(--c);padding-top:18px}
.side a{font-weight:700}

/* cta + footer */
.cta h2{max-width:20ch}
.cta .row{margin-top:24px}
.cta .btn:hover{background:var(--c);color:var(--w);border-color:var(--c)}
footer .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(12em,1fr));gap:28px;padding-bottom:40px;border-bottom:1px solid var(--lined)}
footer h4{font-size:14px;color:var(--gd);font-weight:600;margin:0 0 12px}
footer ul{list-style:none;margin:0;padding:0}
footer li{margin:0 0 8px}
footer a{text-decoration:none}
footer a:hover{text-decoration:underline}
.mark{margin:48px 0 0}
.mark svg{display:block;width:100%;height:auto}
.mark text{font-family:Archivo,Arial,sans-serif;font-stretch:125%;font-weight:900;font-size:160px;fill:#fff}
.mark tspan{fill:var(--r)}
footer .base{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;padding-top:18px;font-size:14px;color:var(--gd)}
[hidden]{display:none!important}
.arena-sm svg{display:block;width:100%;height:auto}
.arena-sm .ct{fill:#c9c3cc;font:600 15px Archivo,Arial,sans-serif}
.kinds{display:grid;grid-template-columns:repeat(auto-fit,minmax(19em,1fr));gap:0 32px;border-top:2px solid var(--c)}
.kinds div{padding:20px 0;border-bottom:1px solid var(--line)}
.kinds p{color:var(--g);font-size:15px;margin:0}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(11em,1fr));border-top:2px solid var(--c)}
.steps li{padding:18px 18px 18px 0;border-right:1px solid var(--line)}
.steps li:last-child{border-right:0}
.steps p{font-size:15px;color:var(--g);margin:0}
.sn{display:block;font-stretch:125%;font-weight:800;font-size:40px;line-height:1;color:var(--ra);margin-bottom:14px}
.dl{list-style:none;margin:0;padding:0;border-top:2px solid var(--c)}
.dl li{padding:12px 0;border-bottom:1px solid var(--line);font-weight:500}
.opt{border-top:2px solid var(--c);padding:16px 0 4px}
.opt+.opt{border-top:1px solid var(--line)}
@media(max-width:700px){.steps li{border-right:0;border-bottom:1px solid var(--line)}}
.gated{position:relative}
body:not(.open) .gated.long{max-height:330px}
body:not(.open) .gated{max-height:130px;overflow:hidden;-webkit-mask-image:linear-gradient(#000,transparent);mask-image:linear-gradient(#000,transparent);user-select:none}
.gate{margin-top:8px;padding:26px;border:2px solid var(--c);background:var(--s);max-width:none}
body.open .gate,body.open .lock-only,body:not(.open) .open-only{display:none}
.lock-only p::before{content:"";display:inline-block;width:10px;height:12px;margin-right:8px;background:var(--ra);border-radius:2px 2px 0 0;vertical-align:-1px}
"""

# ---------------------------------------------------------------- fragments
def L(slug):  # link placeholder
    return "{{L:%s}}" % slug

def nav(active):
    items = [("all-research", "Research"), ("information", "Services"), ("work", "The work")]
    links = "".join('<a href="%s"%s>%s</a>' % (L(s), ' class="on"' if s == active else "", t) for s, t in items)
    return ('<header class="nav"><div class="wrap"><a class="logo" href="%s" aria-label="Veloxity Global home"><i></i>VELOXITY</a>'
            '<nav aria-label="Main">%s<a class="cta" href="%s">Work with us</a></nav></div></header>') % (L(""), links, L("contact"))

def tower(items, light=False, pos=True):
    out = ['<div class="tower%s">' % (" lt" if light else "")]
    for i, r in enumerate(items, 1):
        out.append('<a href="%s" data-cat="%s"><span class="p">%d</span><span class="t">%s</span><span class="c">%s</span><span class="f">%s</span></a>'
                   % (L(r["slug"]), E(r["cat"]), i, E(r["short"]), E(r["cat"]), E(r["fig"])))
    out.append("</div>")
    return "".join(out)

def cta(h="Have a project in college or pro sports?", p="Tell us what you're working on. We'll come back within two business days with how we'd approach it."):
    return ('<section class="band red cta"><div class="wrap"><h2 class="x">%s</h2><p>%s</p><div class="row">'
            '<a class="btn" href="%s">Work with us</a><a class="btn" href="%s">Submit a research idea</a></div></div></section>') % (h, p, L("contact"), L("have-an-idea"))

def footer():
    res = "".join('<li><a href="%s">%s</a></li>' % (L(r["slug"]), E(r["short"])) for r in R[:6])
    svc = "".join('<li><a href="%s">%s</a></li>' % (L("information#" + s[0]), E(s[1])) for s in SERVICES[:6])
    return ('<footer class="band dark"><div class="wrap"><div class="cols">'
            '<div><h4>Veloxity Global</h4><p class="mut">Sports business consulting and research for college athletics, pro teams, leagues and the brands around them.</p></div>'
            '<div><h4>Services</h4><ul>%s</ul></div><div><h4>Research</h4><ul>%s<li><a href="%s">All research</a></li></ul></div>'
            '<div><h4>Contact</h4><ul><li><a href="mailto:%s">%s</a></li><li><a href="%s">Work with us</a></li><li><a href="%s">Submit an idea</a></li><li><a href="%s">The work</a></li></ul></div>'
            '</div><div class="mark" aria-hidden="true"><svg viewBox="0 0 1000 132"><text x="0" y="122" textLength="1000" lengthAdjust="spacingAndGlyphs">VELOXITY<tspan>.</tspan></text></svg></div>'
            '<div class="base"><span>© 2026 Veloxity Global</span><span>Sports business consulting · Research · Strategy</span></div></div></footer>') % (
            svc, res, L("all-research"), EMAIL, EMAIL, L("contact"), L("have-an-idea"), L("work"))

# arena seating plan; labelled sections are practice areas
SECTIONS = [("101", "Revenue growth", "information#svc-strategy"), ("103", "Bespoke research", "strategic-research"),
            ("105", "Fan engagement", "information#svc-fans"), ("107", "NIL strategy", "information#svc-nil"),
            ("109", "Women's sports", "information#svc-womens"), ("111", "Licensing and retail", "information#svc-retail")]

def track_svg(labels_on=True, hi=None, court_label="Your organization"):
    import math
    cx, cy = 430, 235
    rings = [(215, 128), (290, 172), (360, 212), (418, 228)]
    def pt(rx, ry, deg):
        t = math.radians(deg)
        return cx + rx * math.cos(t), cy + ry * math.sin(t)
    out = []
    n = 12
    labels = []
    for i in range(n):
        a0, a1 = -90 + i * 30 + 1.2, -90 + (i + 1) * 30 - 1.2
        for k in range(3):
            (r0x, r0y), (r1x, r1y) = rings[k], rings[k + 1]
            p1, p2, p3, p4 = pt(r0x, r0y, a0), pt(r0x, r0y, a1), pt(r1x, r1y, a1), pt(r1x, r1y, a0)
            d = "M%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f L%.1f,%.1f A%d,%d 0 0 0 %.1f,%.1f Z" % (p1 + (r0x, r0y) + p2 + p3 + (r1x, r1y) + p4)
            lab = i % 2 == 0
            out.append('<path class="sec%s" d="%s"/>' % (" on" if lab else "", d))
            if hi is None:
                out.append('<path class="lit" style="animation-delay:%.2fs" d="%s"/>' % (i * 1.0 + k * 0.12, d))
            elif i == hi:
                out.append('<path fill="#a38fae" d="%s"/>' % d)
        if i % 2 == 0 and labels_on:
            code, name, link = SECTIONS[i // 2]
            mx, my = pt(325, 192, (a0 + a1) / 2)
            labels.append('<a href="%s"><text x="%.0f" y="%.0f" text-anchor="middle"><tspan class="n">%s</tspan> %s</text></a>' % (L(link), mx, my + 4, code, E(name)))
    court = ('<rect x="%d" y="%d" width="300" height="160" rx="6" fill="#141414" stroke="#fff" stroke-width="2"/>'
             '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#fff" stroke-width="1.5"/>'
             '<circle cx="%d" cy="%d" r="26" fill="none" stroke="#fff" stroke-width="1.5"/>'
             '<path d="M%d,%d a62,62 0 0 1 0,124 M%d,%d a62,62 0 0 0 0,124" fill="none" stroke="#fff" stroke-width="1.5"/>'
             '<text x="%d" y="%d" text-anchor="middle" class="ct">%s</text>') % (
             cx - 150, cy - 80, cx, cy - 80, cx, cy + 80, cx, cy, cx - 150, cy - 62, cx + 150, cy - 62, cx, cy + 104, E(court_label))
    return ('<svg viewBox="0 0 860 470" role="img" aria-label="An arena seating plan around a court, with sections named for Veloxity Global practice areas: revenue growth, fan engagement, NIL strategy, women\'s sports, licensing and retail, and due diligence">'
            '%s%s%s</svg>') % ("".join(out), court, "".join(labels))

# ---------------------------------------------------------------- pages
def page_home():
    figs = "".join('<div><b>%s</b><span>%s</span><small>%s</small></div>' % (E(a).replace("+", "<em>+</em>"), E(b), E(c)) for a, b, c in RESULTS)
    spec = "".join('<a href="%s"><span class="k">Section 1%02d</span><h3>%s</h3><p>%s</p></a>' % (L("information#" + s[0]), i * 2 - 1, E(s[1]), E(s[2])) for i, s in enumerate(SERVICES, 1))
    legend = "".join('<li><a href="%s"><b>%s</b>%s</a></li>' % (L(c[2]), c[0], E(c[1])) for c in SECTIONS)
    body = ('<section class="band dark hero"><div class="wrap"><div class="top">'
            '<h1 class="x">Sports business consulting for college athletics, pro teams and the brands around them</h1><div>'
            '<p class="lede">Strategy, research and revenue growth for athletic directors, league commissioners and general managers. NIL, women\'s sports, fan engagement, licensing and team retail.</p>'
            '<div class="row" style="margin-top:26px"><a class="btn go" href="%s">Work with us</a><a class="btn" href="%s">Read the research</a></div></div></div>'
            '<div class="who"><span><b>Athletic directors</b>College athletics</span><span><b>Commissioners</b>Leagues and conferences</span>'
            '<span><b>General managers</b>Pro and college teams</span><span><b>Brands and investors</b>Sponsorship, licensing, deals</span></div>'
            '<div class="track">%s<ul class="legend">%s</ul></div></div></section>') % (L("contact"), L("all-research"), track_svg(), legend)
    body += ('<section class="band"><div class="wrap"><h2 class="x">Results from recent engagements</h2>'
             '<div class="figs">%s</div><p class="mut" style="margin-top:18px">Client names withheld. <a href="%s">See the work</a></p></div></section>') % (figs, L("work"))
    body += ('<section class="band stone"><div class="wrap"><div class="two" style="margin-bottom:28px"><h2 class="x">What we do</h2>'
             '<p class="lede">Eight practice areas, one team. We work with athletic departments, pro teams, leagues, brands and investors on the decisions that move revenue and reputation.</p></div>'
             '<div class="spec">%s</div><p style="margin-top:22px"><a class="btn" href="%s">Full services index</a></p></div></section>') % (spec, L("information"))
    body += ('<section class="band dark"><div class="wrap"><div class="two" style="margin-bottom:24px"><h2 class="x">Sports industry research</h2>'
             '<p class="lede">White papers on NIL, women\'s sports, fan engagement, licensing and the future of college and pro sports.</p></div>%s'
             '<div class="row" style="margin-top:28px"><a class="btn" href="%s">All research</a><a class="btn go" href="%s">Commission bespoke research</a></div></div></section>') % (tower(R[:6]), L("all-research"), L("strategic-research"))
    body += cta()
    return dict(slug="", title="Sports Business Consulting | College Athletics & Pro Teams | Veloxity Global",
                desc="Veloxity Global is a sports business consulting firm. Strategy, research and revenue growth for athletic directors, league commissioners, general managers and sports brands: NIL, women's sports, fan engagement and licensing.",
                nav="", body=body)

def page_information():
    secs = []
    for i, (sid, name, who, items, rel) in enumerate(SERVICES, 1):
        lis = "".join("<li>%s</li>" % E(x) for x in items)
        rl = "".join('<a href="%s">%s</a>' % (L(s), E(t)) for s, t in rel)
        secs.append('<div class="svc two" id="%s"><div><span class="kicker">Section 1%02d</span><h2 class="x">%s</h2><p class="mut">%s</p></div>'
                    '<div><ul>%s</ul><p class="rel">Related research: %s</p></div></div>' % (sid, i * 2 - 1, E(name), E(who), lis, rl))
    jump = "".join('<a class="btn" href="%s">%s</a>' % (L("information#" + s[0]), E(s[1])) for s in SERVICES)
    body = ('<section class="band dark"><div class="wrap"><h1 class="x">Sports business consulting services</h1>'
            '<p class="lede">Strategy, revenue growth, fan engagement, NIL, women\'s sports, licensing and risk, for college athletic programs, pro teams, leagues, brands and investors.</p>'
            '<div class="row" style="margin-top:22px">%s</div></div></section>'
            '<section class="band"><div class="wrap">%s</div></section>') % (jump, "".join(secs))
    body += cta("Not sure which service fits?", "Describe the problem. We'll tell you how we'd approach it, and whether we're the right team.")
    return dict(slug="information", title="Sports Business Consulting Services | NIL, Women's Sports, Fan Engagement | Veloxity Global",
                desc="Sports business consulting services: strategy and revenue growth, NIL strategy, women's sports growth, fan engagement, team store and licensing, sports betting oversight and research.",
                nav="information", body=body)

def page_research():
    chips = '<button type="button" aria-pressed="true" data-f="">All</button>' + "".join('<button type="button" aria-pressed="false" data-f="%s">%s</button>' % (E(c), E(c)) for c in CATS)
    body = ('<section class="band dark"><div class="wrap"><h1 class="x">Sports industry research</h1>'
            '<p class="lede">White papers and case studies on the business of sports: NIL, women\'s sports, fan engagement, licensing, college athletics and the pro leagues. Register once for complimentary access to every report, online and as a downloadable white paper.</p></div></section>'
            '<section class="band"><div class="wrap"><div class="chips" role="group" aria-label="Filter by topic">%s</div>%s</div></section>') % (chips, tower(R, light=True))
    body += ('<section class="band stone"><div class="wrap two"><h2 class="x">Need research on your own question?</h2><div><p class="lede">We run strategic research built around one organization: your market, your fans, your peers, your decision. Kept private for your leadership, or published as a co-branded white paper.</p>'
             '<div class="row" style="margin-top:22px"><a class="btn go" href="%s">Bespoke research</a></div></div></div></section>') % L("strategic-research")
    body += cta("Have an idea for research?", "We publish research on the future of sports, and we work with outside contributors.")
    return dict(slug="all-research", title="Sports Industry Research & White Papers | Veloxity Global",
                desc="Sports industry research from Veloxity Global: white papers on NIL, women's sports, Gen Z fans, fan engagement, luxury licensing, college GMs and the future of sports.",
                nav="all-research", body=body)

def gate_form(r):
    return ('<form class="gate" name="research-access" method="POST" action="/api/submit" data-gate>'
            '<input type="hidden" name="form-name" value="research-access"><input type="hidden" name="report" value="%s">'
            '<p hidden><label>Leave blank<input name="bot-field"></label></p>'
            '<h3 class="x" style="font-size:26px;margin:0">Access the full report</h3>'
            '<p class="mut" style="margin:0">Register once for complimentary access to every Veloxity Global white paper, online and as a PDF.</p>'
            '<div class="pair"><label for="g-name-%s">Name<input id="g-name-%s" name="name" required autocomplete="name"></label>'
            '<label for="g-email-%s">Work email<input id="g-email-%s" name="email" type="email" required autocomplete="email"></label></div>'
            '<div class="pair"><label for="g-org-%s">Organization<input id="g-org-%s" name="organization" autocomplete="organization"></label>'
            '<label for="g-role-%s">You are<select id="g-role-%s" name="role"><option>College athletic department</option><option>Pro team or league</option><option>Brand or sponsor</option><option>Investor</option><option>Student or researcher</option><option>Other</option></select></label></div>'
            '<button class="btn" type="submit">Get access</button>'
            '<p class="mut" style="font-size:13px;margin:0">We\'ll send new research now and then. Unsubscribe anytime.</p></form>') % (
            E(r["slug"]), *([E(r["slug"])] * 8))

from papers import PAPERS

def scale_svg(items, size=320):
    """Squares whose areas are true to the dollar values, nested in one corner."""
    import math
    top = max(v for _, v, _ in items)
    fills = ["#e3dde6", "#a38fae", "#000", "#000"]
    out = []
    for (label, v, note), f in zip(items, fills):
        side = max(size * math.sqrt(v / top), 0.6)
        out.append('<rect x="0" y="%.2f" width="%.2f" height="%.2f" fill="%s"/>' % (size - side, side, side, f))
    return ('<svg viewBox="0 0 %d %d" class="pp-svg" role="img" aria-label="Squares drawn to scale: %s">%s</svg>'
            % (size, size, E("; ".join("%s %s" % (l, n) for l, _, n in items)), "".join(out)))

def lines_svg(title, start, series, y0=2025, y1=2045):
    """Exponential growth curves from start to each end value; direct labels at the right."""
    W, H, ml, mr, mt, mb = 640, 330, 44, 168, 14, 34
    top = max(v for _, v in series)
    ymax = 10 * (int(top / 10) + 1)
    X = lambda yr: ml + (yr - y0) / (y1 - y0) * (W - ml - mr)
    Y = lambda v: mt + (1 - v / ymax) * (H - mt - mb)
    inks = ["#b9aac2", "#7d6a88", "#000"]
    g = []
    for t in range(0, ymax + 1, 10):
        g.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#e6e3e8"/><text x="%d" y="%.1f" text-anchor="end" class="ax">$%dB</text>' % (ml, W - mr, Y(t), Y(t), ml - 8, Y(t) + 4, t))
    for yr in range(y0, y1 + 1, 5):
        g.append('<text x="%.1f" y="%d" text-anchor="middle" class="ax">%d</text>' % (X(yr), H - 10, yr))
    for (label, end), ink in zip(series, inks):
        r = (end / start) ** (1 / (y1 - y0))
        pts = " ".join("%.1f,%.1f" % (X(yr), Y(start * r ** (yr - y0))) for yr in range(y0, y1 + 1))
        g.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round"><title>%s: $%gB in %d to $%gB in %d</title></polyline>' % (pts, ink, E(label), start, y0, end, y1))
        g.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/><text x="%.1f" y="%.1f" class="lb"><tspan font-weight="700">$%gB</tspan> %s</text>' % (X(y1), Y(end), ink, X(y1) + 10, Y(end) + 4, end, E(label.split(",")[0])))
    legend = "".join('<span><i style="background:%s"></i>%s</span>' % (ink, E(l)) for (l, _), ink in zip(series, inks))
    return ('<figure class="pp-lines"><figcaption><b>%s</b></figcaption><div class="pp-legend">%s</div><div class="pp-chart"><svg viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg></div></figure>'
            % (E(title), legend, W, H, E("%s. %s" % (title, "; ".join("%s: $%gB to $%gB" % (l, start, v) for l, v in series))), "".join(g)))

def render_paper(slug, paper, link=lambda s: s):
    """HTML for every section of a full white paper (shared by the web page and the PDF)."""
    out = []
    for sec in paper["sections"]:
        sid = "%s-%s" % (slug, sec["id"])
        out.append('<section class="pp-sec" id="%s"><span class="pp-k">%s</span><h2 class="pp-h">%s</h2>' % (sid, E(sec["kicker"]), E(sec["h"])))
        for b in sec["blocks"]:
            t = b[0]
            if t == "p":
                out.append("<p>%s</p>" % E(b[1]))
            elif t == "h3":
                out.append('<h3 class="pp-h3">%s</h3>' % E(b[1]))
            elif t == "list":
                out.append('<ul class="pp-list">%s</ul>' % "".join("<li>%s</li>" % E(x) for x in b[1]))
            elif t == "steps":
                out.append('<div class="pp-steps">%s</div>' % "".join('<div><h3>%s</h3><p>%s</p></div>' % (E(a), E(c)) for a, c in b[1]))
            elif t == "stats":
                out.append('<div class="pp-stats">%s</div>' % "".join('<div><b%s>%s</b><span>%s</span></div>' % ("", E(a), E(c)) for a, c in b[1]))
            elif t == "callout":
                out.append('<div class="pp-call"><h3>%s</h3><p>%s</p></div>' % (E(b[1]), E(b[2])))
            elif t == "quote":
                out.append('<blockquote class="pp-quote"><p>“%s”</p><cite>%s</cite></blockquote>' % (E(b[1]), E(b[2])))
            elif t == "question":
                out.append('<div class="pp-q"><span>Open question for the reader</span><p>%s</p></div>' % E(b[1]))
            elif t == "pair":
                out.append('<div class="pp-pair">%s</div>' % "".join('<div><h3>%s</h3><p>%s</p></div>' % (E(a), E(c)) for a, c in (b[1], b[2])))
            elif t == "table":
                head = "".join("<th>%s</th>" % E(h) for h in b[1])
                rows = "".join("<tr>%s</tr>" % "".join('<td data-l="%s">%s</td>' % (E(h), E(c)) for h, c in zip(b[1], row)) for row in b[2])
                out.append('<div class="pp-tablewrap"><table class="pp-table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, rows))
            elif t == "lines":
                out.append(lines_svg(b[1], b[2], b[3]))
            elif t == "scale":
                rows = "".join('<li><i class="sw%d"></i><b>%s</b> %s</li>' % (n, E(l), E(note)) for n, (l, _, note) in enumerate(b[1]))
                out.append('<figure class="pp-scale"><figcaption><b>Putting the action into perspective.</b> Each square\'s area is drawn to true scale.</figcaption>'
                           '<div class="pp-scale-in">%s<ul>%s</ul></div>'
                           '<p class="pp-note">The $1M fund is the small black square in the bottom corner. A $1,000 grant is too small to see at this scale.</p></figure>' % (scale_svg(b[1]), rows))
        out.append("</section>")
    src = "".join("<li>%s</li>" % E(x) for x in paper["sources"])
    con = "".join('<div><h3>%s</h3><p>%s</p></div>' % (E(n), E(d)) for n, d in paper["contributors"])
    if con:
        con = '<span class="pp-k">Contributors</span><div class="pp-steps">%s</div>' % con
    if paper.get("thanks"):
        con += '<span class="pp-k">Thank you</span><p>%s</p>' % E(paper["thanks"])
    out.append('<section class="pp-sec pp-end" id="%s-contributors">%s'
               '<h3 class="pp-h3">Sources</h3><ol class="pp-src">%s</ol><p class="pp-note">Published %s by Veloxity Global.</p></section>' % (slug, con, src, E(paper["published"])))
    return "".join(out)

PAPER_CSS = """
.pp-sec{padding:28px 0;border-top:1px solid var(--line)}
.pp-sec:first-child{border-top:0;padding-top:0}
.pp-k{display:block;color:var(--ra);font-weight:600;font-size:15px;margin-bottom:6px}
.pp-h{font-stretch:125%;font-weight:800;font-size:clamp(24px,2.6vw,32px);line-height:1.1;letter-spacing:-.02em;margin:0 0 16px;text-wrap:balance}
.pp-h3{font-stretch:112%;font-size:19px;margin:24px 0 10px}
.pp-list{margin:0 0 16px;padding-left:20px}
.pp-list li{margin:0 0 8px}
.pp-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(15em,1fr));gap:0 28px;border-top:2px solid var(--c);margin:0 0 18px}
.pp-steps div{padding:14px 0;border-bottom:1px solid var(--line)}
.pp-steps h3{font-size:17px;margin:0 0 6px}
.pp-steps p{margin:0;font-size:15.5px;color:#2b2b2b}
.pp-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(10em,1fr));gap:0 24px;border-top:2px solid var(--c);margin:4px 0 20px}
.pp-stats div{padding:14px 0;border-bottom:1px solid var(--line);min-width:0}
.pp-stats b{display:block;font-stretch:125%;font-weight:800;font-size:clamp(30px,3.4vw,42px);line-height:1;letter-spacing:-.03em;white-space:nowrap}
.pp-stats span{display:block;color:var(--g);font-size:14.5px;margin-top:8px}
.pp-call{background:var(--c);color:var(--w);padding:22px 24px;margin:8px 0 18px}
.pp-call h3{color:var(--r);font-size:16px;margin:0 0 8px}
.pp-call p{margin:0;max-width:none}
.pp-quote{margin:18px 0;padding:6px 0 6px 22px;border-left:4px solid var(--r)}
.pp-quote p{font-stretch:112%;font-size:19px;line-height:1.45;font-weight:500;margin:0 0 8px}
.pp-quote cite{font-style:normal;color:var(--g);font-size:14.5px}
.pp-q{background:var(--s);padding:18px 22px;margin:8px 0 18px}
.pp-q span{display:block;font-weight:700;font-size:14px;color:var(--ra);margin-bottom:4px}
.pp-q p{margin:0;font-weight:600;font-size:17px}
.pp-pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(14em,1fr));gap:0 28px;border-top:2px solid var(--c);margin:0 0 18px}
.pp-pair div{padding:14px 0}
.pp-pair h3{font-size:17px;margin:0 0 6px}
.pp-pair p{margin:0;font-size:15.5px}
.pp-scale{margin:10px 0 18px;padding:20px;border:1px solid var(--line)}
.pp-scale figcaption{margin:0 0 14px}
.pp-scale-in{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:24px;align-items:end}
.pp-svg{width:100%;height:auto;display:block}
.pp-scale ul{list-style:none;margin:0;padding:0}
.pp-scale li{display:flex;gap:10px;align-items:baseline;padding:8px 0;border-bottom:1px solid var(--line);font-size:15px;flex-wrap:wrap}
.pp-scale li b{font-weight:600}
.pp-scale i{width:14px;height:14px;flex:none;display:inline-block;transform:translateY(2px)}
.pp-scale .sw0{background:#e3dde6}.pp-scale .sw1{background:#a38fae}.pp-scale .sw2{background:#000}.pp-scale .sw3{background:#000;border-radius:50%;width:6px;height:6px;margin:0 4px}
.pp-note{color:var(--g);font-size:14px;margin:12px 0 0}
.pp-src{margin:0;padding-left:20px;font-size:14px;color:#3a3a3a}
.pp-src li{margin:0 0 6px}
@media(max-width:600px){.pp-scale-in{grid-template-columns:minmax(0,1fr)}}
.pp-tablewrap{overflow-x:auto;margin:6px 0 20px}
.pp-table{width:100%;border-collapse:collapse;font-size:14.5px;min-width:560px}
.pp-table th{text-align:left;font-weight:700;border-bottom:2px solid var(--c);padding:8px 12px 8px 0;vertical-align:bottom}
.pp-table td{border-bottom:1px solid var(--line);padding:10px 12px 10px 0;vertical-align:top}
.pp-table td:first-child{font-weight:600}
@media (max-width:640px){.pp-table{min-width:0}.pp-table thead{display:none}.pp-table,.pp-table tbody,.pp-table tr,.pp-table td{display:block;width:100%}
.pp-table tr{border-top:2px solid var(--c);padding:6px 0 10px}.pp-table td{border:0;padding:4px 0}
.pp-table td:not(:first-child)::before{content:attr(data-l);display:block;font-size:12px;font-weight:700;color:var(--g);text-transform:uppercase;letter-spacing:.06em}
.pp-table td:first-child{font-size:16px}}
.pp-lines{margin:8px 0 18px;padding:20px;border:1px solid var(--line)}
.pp-lines figcaption{margin:0 0 8px}
.pp-legend{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;color:var(--g);margin-bottom:6px}
.pp-legend i{display:inline-block;width:14px;height:3px;margin-right:6px;vertical-align:middle}
.pp-chart{overflow-x:auto}
.pp-chart svg{display:block;width:100%;min-width:520px;height:auto}
.pp-chart .ax{font:13px Archivo,Arial,sans-serif;fill:#5c5751}
.pp-chart .lb{font:14px Archivo,Arial,sans-serif;fill:#000}
.toc{list-style:none;margin:0;padding:0;border-top:2px solid var(--c)}
.toc a{display:block;padding:9px 0;border-bottom:1px solid var(--line);text-decoration:none;font-weight:500;font-size:15px}
.toc a:hover{text-decoration:underline}
@media(min-width:761px){.sticky{position:sticky;top:90px}}
.two.paper{grid-template-columns:minmax(0,1fr) minmax(15em,320px)}
.two.paper .pp-sec p,.two.paper .pp-list{max-width:72ch}
@media(max-width:760px){.two.paper{grid-template-columns:minmax(0,1fr)}}
"""

def page_article(i, r):
    first, rest = r["body"][0], r["body"][1:]
    paras = "".join("<p>%s</p>" % E(p) for p in rest)
    stats = ""
    if r.get("stats"):
        stats = '<div class="figs" style="margin-top:28px">%s</div>' % "".join('<div><b style="font-size:clamp(28px,3.4vw,42px)">%s</b><small>%s</small></div>' % (E(a), E(b)) for a, b in r["stats"])
    covers = "".join("<li>%s</li>" % E(c) for c in r["covers"])
    credit = '<p class="mut" style="margin-top:18px">%s</p>' % E(r["credit"]) if r.get("credit") else ""
    svc = next(s for s in SERVICES if s[0] == r["svc"])
    prev_r, next_r = R[i - 1] if i > 0 else R[-1], R[(i + 1) % len(R)]
    pdf = "{{F:reports/%s.pdf}}" % r["slug"]
    body = ('<section class="band dark"><div class="wrap ahero"><div><a class="kicker" href="%s">%s · Veloxity Global research</a>'
            '<h1 class="x" style="font-size:clamp(30px,4.4vw,54px)">%s</h1><p class="lede" style="margin-top:18px">Complimentary white paper</p></div>'
            '<div><div class="big">%s</div><p>%s</p></div></div></section>') % (L("all-research"), E(r["cat"]), E(r["title"]), E(r["fig"]), E(r["figl"]))
    paper = PAPERS.get(r["slug"])
    if paper:
        # Full white paper: the opening shows above the sign-up form, everything else unlocks with it.
        toc = "".join('<li><a href="#%s-%s">%s</a></li>' % (r["slug"], sec["id"], E(sec["h"])) for sec in paper["sections"])
        left = ('<div><div class="gated long">%s</div>%s</div>') % (render_paper(r["slug"], paper), gate_form(r))
        right_head = '<div class="sticky"><h2 class="x" style="font-size:24px">In this white paper</h2><ul class="toc">%s</ul>' % toc
        right_tail = '</div>'
    else:
        left = ('<div><h2 class="x">The report</h2><p class="lead1">%s</p><div class="gated">%s%s%s</div>%s</div>') % (E(first), paras, stats, credit, gate_form(r))
        right_head = '<div><h2 class="x" style="font-size:24px">%s</h2><ol class="covers">%s</ol>' % (E(r.get("covers_h", "What's in the white paper")), covers)
        right_tail = ''
    side = ('<div class="side" style="margin-top:32px">'
            '<div class="lock-only"><p><b>Download the white paper (PDF).</b> Register and the download appears here.</p></div>'
            '<div class="open-only"><p><b>Your white paper is ready.</b> Download the PDF, or have us walk your team through what it means for you.</p>'
            '<div class="row"><a class="btn go" href="%s" target="_blank" rel="noopener">Download the white paper</a><a class="btn" href="%s">Talk to us</a></div></div>'
            '<p class="mut" style="margin-top:18px">Related service: <a href="%s">%s</a></p>'
            '<p class="mut">Need this answered for your organization? <a href="{{L:strategic-research}}">Commission bespoke research</a></p></div>') % (
            pdf, L("contact"), L("information#" + svc[0]), E(svc[1]))
    body += '<section class="band"><div class="wrap two%s">' % (" paper" if paper else "") + left + right_head + side + right_tail + '</div></div></section>'
    body += ('<section class="band stone" style="padding-block:8px"><div class="wrap pager">'
             '<a href="%s" style="background:var(--s)"><small>Previous</small>%s</a><a href="%s" style="background:var(--s)"><small>Next</small>%s</a></div></section>') % (
             L(prev_r["slug"]), E(prev_r["short"]), L(next_r["slug"]), E(next_r["short"]))
    body += cta()
    return dict(slug=r["slug"], title="%s | Veloxity Global" % r["short"], desc=r["desc"], nav="all-research", body=body, article=r)

def page_work():
    figs = "".join('<div><b>%s</b><span>%s</span><small>%s</small></div>' % (E(a).replace("+", "<em>+</em>"), E(b), E(c)) for a, b, c in RESULTS)
    groups = [("Retail and team stores", ["University team store optimization (+220% year over year)", "In-venue retail development, project management and day-to-day operations", "Omni-channel team store solutions", "Live shopping channel for a collectibles business ($1M in 2 months)"]),
              ("NIL", ["NIL strategy and oversight", "New business creation: an NIL platform", "NIL brand development and deal creation for D1 women student athletes"]),
              ("Sports betting", ["State and federal regulation management and assessments", "State regulation analysis", "Platform migration", "Business development and go-to-market strategy"]),
              ("Strategy and capital", ["Due diligence and fundraising plan for a sports startup ($1M raised)", "Annual strategy planning and business forecasting"])]
    g = "".join('<div class="svc two"><div><h2 class="x" style="font-size:clamp(22px,2.6vw,30px)">%s</h2></div><div><ul>%s</ul></div></div>' % (E(a), "".join("<li>%s</li>" % E(x) for x in b)) for a, b in groups)
    wp = [RS[s] for s in ["white-paper-2024-holiday-team-stores-look-back", "college-nil-a-dumpster-fire", "white-paper-womens-sports-in-2025", "bills-mafia-and-fan-engagement", "the-future-of-luxury-licensing-in-sports"]]
    body = ('<section class="band dark"><div class="wrap"><h1 class="x">The work</h1>'
            '<p class="lede">Engagements across college athletics, pro sports, retail, NIL and sports betting. Client names are withheld; the results aren\'t.</p>'
            '<div class="figs" style="margin-top:32px">%s</div></div></section>'
            '<section class="band"><div class="wrap"><h2 class="x" style="margin-bottom:24px">Engagements</h2>%s</div></section>'
            '<section class="band stone"><div class="wrap two"><div><h2 class="x">White paper research</h2><p class="lede">Commissioned and independent research.</p>'
            '<h2 class="x" style="font-size:24px;margin-top:36px">Programs</h2><p><a href="%s"><b>Women\'s sports growth</b></a><br><a href="%s"><b>NIL strategy</b></a><br><a href="%s"><b>All services</b></a></p></div>%s</div></section>') % (
            figs, g, L("information#svc-womens"), L("information#svc-nil"), L("information"), tower(wp, light=True))
    body += cta()
    return dict(slug="work", title="Our Work | Sports Business Consulting Results | Veloxity Global",
                desc="Sports business consulting results: +220% team store growth, $1M raised for a sports startup, $1M in new revenue from live shopping, plus NIL and sports betting engagements.",
                nav="work", body=body)

def page_contact():
    opts = "".join("<option>%s</option>" % E(s[1]) for s in SERVICES)
    body = ('<section class="band dark"><div class="wrap"><h1 class="x">Work with us</h1>'
            '<p class="lede">Tell us about your organization and what you want to change. We work with athletic departments, pro teams, leagues, brands and investors.</p></div></section>'
            '<section class="band"><div class="wrap two"><form data-mail="Work with us"><div class="pair"><label for="c-name">Name<input id="c-name" name="Name" required autocomplete="name"></label>'
            '<label for="c-email">Email<input id="c-email" name="Email" type="email" required autocomplete="email"></label></div>'
            '<div class="pair"><label for="c-org">Organization<input id="c-org" name="Organization" autocomplete="organization"></label>'
            '<label for="c-type">You are<select id="c-type" name="Type"><option>College athletic department</option><option>Pro team or league</option><option>Brand or sponsor</option><option>Investor</option><option>Startup</option><option>Other</option></select></label></div>'
            '<label for="c-area">Area of interest<select id="c-area" name="Area">%s<option>Not sure yet</option></select></label>'
            '<label for="c-msg">What are you working on?<textarea id="c-msg" name="Message" required></textarea></label>'
            '<button class="btn" type="submit">Send</button><p class="status" role="status"></p></form>'
            '<div><div class="side"><h3>Email</h3><p><a href="mailto:%s">%s</a></p></div>'
            '<div class="side" style="margin-top:24px"><h3>Have a research idea instead?</h3><p>We publish research on the future of sports and work with contributors.</p><a href="%s">Submit an idea</a></div>'
            '<div class="side" style="margin-top:24px"><h3>See what we\'ve done</h3><p>+220%% team store growth, $1M raised, $1M in new revenue in two months.</p><a href="%s">The work</a></div></div></div></section>') % (
            opts, EMAIL, EMAIL, L("have-an-idea"), L("work"))
    return dict(slug="contact", title="Work With Us | Contact a Sports Business Consultant | Veloxity Global",
                desc="Contact Veloxity Global about sports business consulting: strategy, NIL, women's sports, fan engagement, team stores and licensing.",
                nav="contact", body=body)

def page_bespoke():
    kinds = [("Market sizing and feasibility", "Is the opportunity real, how big is it, and what would it take? For new properties, events, leagues, venues and products."),
             ("Fan and consumer research", "Who your fans are, what they value, what they'd pay for, and where you're losing them. Surveys, interviews and behavior data."),
             ("Competitive and peer benchmarking", "How your programs, pricing, partnerships or NIL operation compare with the peers you're measured against."),
             ("Revenue opportunity analysis", "Where the next dollar comes from: sponsorship, media, retail, licensing, ticketing, premium and digital."),
             ("Sponsor and partner landscape", "Which brands are active in your space, what they're buying, and which are the best fit for you."),
             ("Policy and regulatory scans", "What changing rules on NIL, revenue sharing, betting or employment mean for your plans.")]
    k = "".join('<div><h3>%s</h3><p>%s</p></div>' % (E(a), E(b)) for a, b in kinds)
    steps = [("Brief", "We start with the decision you're facing and the question behind it."),
             ("Scope", "A written plan: questions, methods, sources, deliverables and timeline, agreed before work starts."),
             ("Research", "Primary and secondary research, interviews and data analysis, with check-ins along the way."),
             ("Findings", "Clear answers with the evidence behind them, and what we'd do about it."),
             ("Briefing", "We present to your leadership or board and stay on to help put it to work.")]
    st = "".join('<li><span class="sn">%d</span><h3>%s</h3><p>%s</p></li>' % (i, E(a), E(b)) for i, (a, b) in enumerate(steps, 1))
    deliver = ["A custom white paper in the Veloxity Global format", "An executive summary for leadership or your board",
               "A briefing deck, presented by our team", "The data and sources behind every finding", "A recommendations roadmap with priorities"]
    dl = "".join("<li>%s</li>" % E(x) for x in deliver)
    body = ('<section class="band dark"><div class="wrap ahero"><div><a class="kicker" href="%s">Section 103 · Services</a>'
            '<h1 class="x">Strategic and bespoke research for your organization</h1>'
            '<p class="lede">Research built around one organization and one decision. We answer the question your leadership is actually asking, with evidence you can take to a board, a partner or an investor.</p>'
            '<div class="row" style="margin-top:24px"><a class="btn go" href="#brief-form">Start a research brief</a><a class="btn" href="%s">See our published research</a></div></div>'
            '<div class="arena-sm">%s</div></div></section>') % (
            L("information"), L("all-research"), track_svg(labels_on=False, hi=2, court_label="Your question"))
    body += ('<section class="band"><div class="wrap"><div class="two" style="margin-bottom:28px"><h2 class="x">What we research</h2>'
             '<p class="lede">Every project starts from your question. These are the ones athletic departments, teams, leagues, brands and investors bring us most.</p></div>'
             '<div class="kinds">%s</div></div></section>') % k
    body += ('<section class="band stone"><div class="wrap"><h2 class="x" style="margin-bottom:28px">How an engagement works</h2><ol class="steps">%s</ol></div></section>') % st
    body += ('<section class="band"><div class="wrap two"><div><h2 class="x">What you get</h2><ul class="dl">%s</ul></div>'
             '<div><h2 class="x">Private or published</h2>'
             '<div class="opt"><h3>Private</h3><p>The research is yours. It stays inside your organization for leadership, board and planning use.</p></div>'
             '<div class="opt"><h3>Co-branded</h3><p>We publish it together as a Veloxity Global white paper, putting your organization at the front of the conversation in your part of the industry.</p></div>'
             '<p class="mut" style="margin-top:18px">Every engagement is scoped and priced to the question. You get a written scope before any work begins.</p></div></div></section>') % dl
    body += ('<section class="band dark"><div class="wrap two"><div><h2 class="x">The standard we hold ourselves to</h2>'
             '<p class="lede">Our published research covers NIL, women\'s sports, fan engagement, licensing, team retail and the future of college and pro sports. Bespoke work is built the same way, around your organization.</p></div>%s</div></section>') % tower(R[:5])
    opts = "".join("<option>%s</option>" % E(x[0]) for x in kinds)
    body += ('<section class="band" id="brief-form"><div class="wrap two"><div><h2 class="x">Start a research brief</h2>'
             '<p class="lede">Tell us the decision and the question. We\'ll come back with how we\'d approach it and a proposed scope.</p>'
             '<div class="side" style="margin-top:28px"><h3>Prefer email?</h3><p><a href="mailto:%s">%s</a></p></div></div>'
             '<form data-mail="Bespoke research brief"><div class="pair"><label for="b-name">Name<input id="b-name" name="Name" required autocomplete="name"></label>'
             '<label for="b-email">Work email<input id="b-email" name="Email" type="email" required autocomplete="email"></label></div>'
             '<div class="pair"><label for="b-org">Organization<input id="b-org" name="Organization" autocomplete="organization"></label>'
             '<label for="b-kind">Type of research<select id="b-kind" name="Type">%s<option>Something else</option></select></label></div>'
             '<label for="b-q">The decision and the question behind it<textarea id="b-q" name="Question" required></textarea></label>'
             '<div class="pair"><label for="b-when">When do you need answers?<select id="b-when" name="Timing"><option>Within a month</option><option>1 to 3 months</option><option>3 to 6 months</option><option>Just exploring</option></select></label>'
             '<label for="b-pub">Private or published?<select id="b-pub" name="Publication"><option>Private</option><option>Open to co-branding</option><option>Not sure yet</option></select></label></div>'
             '<button class="btn" type="submit">Send the brief</button><p class="status" role="status"></p></form></div></section>') % (EMAIL, EMAIL, opts)
    return dict(slug="strategic-research", title="Strategic & Bespoke Sports Research for Your Organization | Veloxity Global",
                desc="Custom sports industry research for athletic departments, teams, leagues, brands and investors: market sizing, fan research, benchmarking, revenue opportunity and regulatory analysis.",
                nav="information", body=body)

def page_idea():
    body = ('<section class="band dark"><div class="wrap"><h1 class="x">Submit a research idea</h1>'
            '<p class="lede">Have an idea for research on the future of sports? Send it. We review every submission and will reach out with questions.</p></div></section>'
            '<section class="band"><div class="wrap two"><form data-mail="Research idea"><div class="pair"><label for="i-name">Name<input id="i-name" name="Name" required autocomplete="name"></label>'
            '<label for="i-email">Email<input id="i-email" name="Email" type="email" required autocomplete="email"></label></div>'
            '<label for="i-title">Working title<input id="i-title" name="Idea" required></label>'
            '<label for="i-topic">Topic<select id="i-topic" name="Topic">%s<option>Something else</option></select></label>'
            '<label for="i-msg">The idea, and why it matters now<textarea id="i-msg" name="Summary" required></textarea></label>'
            '<label class="check" for="i-contrib"><input id="i-contrib" name="Contributor" type="checkbox" value="Yes"> I\'d like to be a Veloxity Global contributor</label>'
            '<button class="btn" type="submit">Submit idea</button><p class="status" role="status"></p></form>'
            '<div><div class="side"><h3>Become a contributor</h3><p>Researchers, operators and former athletes have co-authored our work, including Broad Consultants and guest researchers. If you have expertise and a point of view, we want to hear from you.</p></div>'
            '<div class="side" style="margin-top:24px"><h3>Recent research</h3>%s</div></div></div></section>') % (
            "".join("<option>%s</option>" % E(c) for c in CATS), tower(R[:4], light=True))
    return dict(slug="have-an-idea", title="Submit a Sports Research Idea | Veloxity Global",
                desc="Have an idea for research on the future of sports? Submit it to Veloxity Global, or apply to become a contributor.",
                nav="", body=body)

PAGES = [page_home(), page_information(), page_bespoke(), page_research(), page_work(), page_contact(), page_idea()] + [page_article(i, r) for i, r in enumerate(R)]

# ---------------------------------------------------------------- script
JS = r"""<script>{
const spa=document.body.dataset.mode==='spa';
const pages=[...document.querySelectorAll('[data-page]')];
function show(){
  const h=decodeURIComponent(location.hash.slice(1));
  let p=pages.find(x=>x.dataset.page===(h||'home')),el=null;
  if(!p&&h){el=document.getElementById(h);p=el?el.closest('[data-page]'):null}
  if(!p)p=pages[0];
  pages.forEach(x=>x.hidden=x!==p);
  document.title=p.dataset.title;
  if(el)el.scrollIntoView();else window.scrollTo(0,0);
}
if(spa){window.addEventListener('hashchange',show);show();}
document.addEventListener('click',e=>{
  const b=e.target.closest('.chips button');if(!b)return;
  const wrap=b.closest('.wrap');const f=b.dataset.f;
  wrap.querySelectorAll('.chips button').forEach(x=>x.setAttribute('aria-pressed',x===b));
  wrap.querySelectorAll('.tower a').forEach(a=>a.hidden=!!f&&a.dataset.cat!==f);
});
let open=false;try{open=localStorage.getItem('vg-access')==='1'}catch(e){}
if(open)document.body.classList.add('open');
document.querySelectorAll('form[data-gate]').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();
  if(!spa){try{fetch('/api/submit',{method:'POST',body:new FormData(f)}).catch(()=>{})}catch(err){}}
  try{localStorage.setItem('vg-access','1')}catch(err){}
  document.body.classList.add('open');
  const s=f.closest('section');if(s)s.scrollIntoView({behavior:'smooth'});
}));
function fit(){document.querySelectorAll('.big,.figs b').forEach(el=>{
  if(!el.offsetWidth)return;el.style.fontSize='';
  let fs=parseFloat(getComputedStyle(el).fontSize),n=0;
  while(el.scrollWidth>el.clientWidth+1&&fs>18&&n++<60){fs-=2;el.style.fontSize=fs+'px'}
});
document.querySelectorAll('.pp-stats').forEach(row=>{
  const bs=[...row.querySelectorAll('b')];if(!bs.length||!row.offsetWidth)return;
  bs.forEach(b=>b.style.fontSize='');let fs=parseFloat(getComputedStyle(bs[0]).fontSize),n=0;
  while(bs.some(b=>b.scrollWidth>b.parentNode.clientWidth+1)&&fs>16&&n++<60){fs-=1;bs.forEach(b=>b.style.fontSize=fs+'px')}
});
}
fit();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
let ft;window.addEventListener('resize',()=>{clearTimeout(ft);ft=setTimeout(fit,100)});
window.addEventListener('hashchange',()=>setTimeout(fit,0));
function mailFallback(f,d){
  let lines=[];for(const [k,v] of d)if(k!=='form-name')lines.push(k+': '+v);
  const url='mailto:EMAIL?subject='+encodeURIComponent(f.dataset.mail+' - '+(d.get('Name')||''))+'&body='+encodeURIComponent(lines.join('\n'));
  f.querySelector('.status').textContent='Your email app should open with this message ready to send. If it doesn\'t, email EMAIL.';
  try{window.location.href=url}catch(err){}
}
document.querySelectorAll('form[data-mail]').forEach(f=>f.addEventListener('submit',async e=>{
  e.preventDefault();
  const d=new FormData(f);d.set('form-name',f.dataset.mail);
  const st=f.querySelector('.status'),btn=f.querySelector('button[type=submit]');
  if(spa){mailFallback(f,d);return}
  btn.disabled=true;st.textContent='Sending…';
  try{
    const r=await fetch('/api/submit',{method:'POST',body:d});
    if(!r.ok)throw new Error(r.status);
    f.reset();st.textContent='Thank you. Your message has reached the Veloxity Global team.';
  }catch(err){mailFallback(f,d)}
  btn.disabled=false;
}));
}</script>""".replace("EMAIL", EMAIL)

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet">'

def resolve(s, mode):
    def rep(m):
        t = m.group(1)
        page, _, anchor = t.partition("#")
        if mode == "spa":
            return "#" + (anchor or page or "home")
        return "/" + page + ("#" + anchor if anchor else "")
    s = re.sub(r"\{\{F:([^}]*)\}\}", lambda m: m.group(1) if mode == "spa" else "/" + m.group(1), s)
    return re.sub(r"\{\{L:([^}]*)\}\}", rep, s)

def jsonld(p):
    if p.get("article"):
        r = p["article"]
        d = {"@context": "https://schema.org", "@type": "Report", "headline": r["title"], "description": r["desc"], "image": BASE + "/og/" + r["slug"] + ".png",
             "about": r["cat"], "url": BASE + "/" + r["slug"],
             "publisher": {"@type": "Organization", "name": "Veloxity Global", "url": BASE},
             "isAccessibleForFree": False, "hasPart": {"@type": "WebPageElement", "isAccessibleForFree": False, "cssSelector": ".gated"}}
    elif p["slug"] == "":
        d = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Veloxity Global", "url": BASE + "/",
             "email": EMAIL, "description": p["desc"], "areaServed": "US",
             "knowsAbout": ["Sports business consulting", "College athletics", "NIL strategy", "Women's sports", "Fan engagement", "Sports licensing", "Team stores", "Sports betting"],
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Sports business consulting services",
                                 "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1]}} for s in SERVICES]}}
    else:
        return ""
    return '<script type="application/ld+json">%s</script>' % json.dumps(d).replace("</", "<\\/")

BRAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brand")
ICON_FILES = ["favicon.svg", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png"]
ICONS = ('<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml">'
         '<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#000000">')

def icons_inline():
    import base64
    return '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,%s">' % base64.b64encode(open(os.path.join(BRAND, "favicon.svg"), "rb").read()).decode()

def head(title, desc, extra=""):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s">%s%s<style>%s%s</style></head>') % (E(title), E(desc), extra, FONTS, CSS, PAPER_CSS)

OG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "og")

def build_static(out):
    if os.path.isdir(OG_DIR):
        os.makedirs(os.path.join(out, "og"), exist_ok=True)
        for f in os.listdir(OG_DIR):
            if f.endswith(".png"): shutil.copy(os.path.join(OG_DIR, f), os.path.join(out, "og", f))

    for p in PAGES:
        url = BASE + "/" + p["slug"]
        art = p.get("article")
        share_title = (art["title"][0].upper() + art["title"][1:] + " | Veloxity Global") if art else p["title"]
        img_name = art["slug"] if art and os.path.exists(os.path.join(OG_DIR, art["slug"] + ".png")) else "default"
        img = BASE + "/og/" + img_name + ".png"
        img_alt = (art["title"][0].upper() + art["title"][1:] + ", a Veloxity Global white paper") if art else "Veloxity Global, sports business consulting"
        extra = ('<link rel="canonical" href="%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
                 '<meta property="og:url" content="%s"><meta property="og:type" content="%s"><meta property="og:site_name" content="Veloxity Global">'
                 '<meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">'
                 '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">%s') % (
                 url, E(share_title), E(p["desc"]), url, "article" if art else "website", img, E(img_alt), E(share_title), E(p["desc"]), img, jsonld(p))
        doc = head(p["title"], p["desc"], extra + ICONS) + "<body>" + nav(p["nav"]) + "<main>" + p["body"] + "</main>" + footer() + JS + "</body></html>"
        doc = resolve(doc, "static")
        # page.html is served at /page with no trailing slash (Cloudflare and Netlify both do this)
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, (p["slug"] or "index") + ".html"), "w").write(doc)
    nf = ('<section class="band dark"><div class="wrap"><h1 class="x">Page not found</h1>'
          '<p class="lede">That address doesn\'t exist on the new site. Try one of these instead.</p>'
          '<div class="row" style="margin-top:24px"><a class="btn go" href="/">Home</a><a class="btn" href="/all-research">Research</a>'
          '<a class="btn" href="/information">Services</a><a class="btn" href="/contact">Contact</a></div></div></section>')
    doc = head("Page not found | Veloxity Global", "Page not found", '<meta name="robots" content="noindex">' + ICONS) + "<body>" + nav("") + "<main>" + nf + "</main>" + footer() + JS + "</body></html>"
    open(os.path.join(out, "404.html"), "w").write(resolve(doc, "static"))
    for f in ICON_FILES:
        shutil.copy(os.path.join(BRAND, f), os.path.join(out, f))
    open(os.path.join(out, "site.webmanifest"), "w").write(json.dumps({
        "name": "Veloxity Global", "short_name": "Veloxity", "start_url": "/", "display": "browser",
        "background_color": "#000000", "theme_color": "#000000",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}))
    # old addresses from the Squarespace site
    open(os.path.join(out, "_redirects"), "w").write("/Research /all-research 301\n/Research/ /all-research 301\n/cart / 301\n/cart/ / 301\n")
    open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\nSitemap: %s/sitemap.xml\n" % BASE)
    # report titles for the admin dashboard
    titles = {r["slug"]: r["short"] for r in R}
    wdir = os.path.join(os.path.dirname(out), "worker")
    os.makedirs(wdir, exist_ok=True)
    open(os.path.join(wdir, "report-titles.js"), "w").write(
        "// Generated by tools/build.py. Do not edit by hand.\nexport const REPORT_TITLES = %s;\n" % json.dumps(titles, indent=2))
    sm = "".join("<url><loc>%s/%s</loc></url>" % (BASE, p["slug"]) for p in PAGES)
    open(os.path.join(out, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % sm)

def build_spa(path):
    parts = []
    for p in PAGES:
        parts.append('<div data-page="%s" data-title="%s"%s>%s<main>%s</main></div>' % (
            p["slug"] or "home", E(p["title"]), "" if p["slug"] == "" else " hidden", nav(p["nav"]), p["body"]))
    doc = head("Veloxity Global", PAGES[0]["desc"], icons_inline()) + '<body data-mode="spa">' + "".join(parts) + footer() + JS + "</body></html>"
    open(path, "w").write(resolve(doc, "spa"))

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    site = os.path.join(root, "site")
    shutil.rmtree(site, ignore_errors=True)  # only the generated site folder
    build_static(site)
    os.makedirs(os.path.join(root, "preview"), exist_ok=True)
    build_spa(os.path.join(root, "preview", "preview.html"))
    print("pages:", len(PAGES))
