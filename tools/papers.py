"""Full white paper content, used for the web version of each report and its PDF.

Each paper is a list of sections. A section has an id, a kicker, a heading and a list of blocks.
Block types:
  ("p", text)                         paragraph
  ("list", [items])                   bulleted list
  ("steps", [(title, text), ...])     titled list (checklists, frameworks)
  ("stats", [(figure, label), ...])   big figures
  ("callout", title, text)            highlighted box
  ("quote", text, who)                pull quote
  ("question", text)                  open question for the reader
  ("scale", [(label, value_usd, note), ...])   areas drawn to true scale
  ("pair", (title, text), (title, text))       two columns, e.g. positive / negative
  ("h3", text)                        subheading
  ("table", [headers], [[cells], ...]) table
  ("lines", title, start, [(label, end_value), ...])  growth curves from start (2025) to end (2045)
"""

PAPERS = {}

PAPERS["ice-raids-and-la-sports"] = dict(
    subtitle="A sports ethics case study",
    published="December 18, 2025",
    contributors=[
        ("Amy Durrence", "Co-Founder, Broad Consultants, LLC. Attorney and policy strategist with expertise in gender-based violence, economic justice and community-driven policy change. JD, Georgetown Law; BA, University of Georgia."),
        ("Jenna Gerry", "Co-Founder, Broad Consultants, LLC. Attorney and policy strategist with expertise in gender and racial equity, workers' rights and community-driven policy change. JD, Georgetown Law; BA, New York University."),
        ("Kayte Malik", "Founder, Veloxity Global. Formerly FanDuel; founder of a VC-backed NIL platform; 1871 Chicago WiSTEM alum. MBA, University of Notre Dame Mendoza College of Business; BA, St. Bonaventure University."),
    ],
    sources=[
        "VisaVerge. Summary of June 2025 Southern California arrest counts and criminal-history breakdown.",
        "ABC7/KABC. Coverage of June 6 worksite operations and subsequent regional arrest updates.",
        "Snopes. Analysis of reports about agents at Dodger Stadium and what was (and wasn't) planned.",
        "ABC News / KABC. Dodgers' statement denying agents access to stadium parking areas.",
        "Deseret News. Federal agencies' comments regarding stadium-adjacent presence; note on $1M pledge.",
        "Washington Post; AP News; NBC Los Angeles; Dodgers Nation. Dodgers' June 20 pledge of $1 million for impacted families.",
        "People; The Guardian; Entertainment Weekly; NBC Los Angeles. Nezza national anthem incident and follow-on coverage.",
        "NBC Los Angeles. Report of fan denied entry over sarape scarf.",
        "AP News; ESPN; NBC Los Angeles; Angel City FC site. ACFC “Immigrant City Football Club” T-shirts (~10,000) and solidarity messaging.",
        "Angel City FC impact communications; Beyond Sport; Angel City Impact site. Community-impact model and sponsorship reinvestment approach.",
        "U.S. Census / LA Almanac. LA County Hispanic/Latino population context.",
        "Supreme Court of the United States (order), SCOTUSblog case page, and explanatory reporting/analysis regarding Noem v. Vasquez Perdomo.",
    ],
    sections=[
        dict(id="summary", kicker="Executive summary", h="Fan expectations are shifting", blocks=[
            ("p", "Alignment with community values increasingly influences loyalty, purchase behavior and brand advocacy in sports. Veloxity Global, in partnership with Broad Consultants, conducted a five-month assessment of how two Los Angeles franchises, the Los Angeles Dodgers (MLB) and Angel City FC (NWSL), navigated the June 2025 immigration enforcement operations across Southern California."),
            ("list", [
                "The June 2025 Los Angeles ICE operations produced more than two thousand arrests over 26 days, drawing sustained public attention and demonstrations across Los Angeles. During the same period, reports surfaced of federal agents staging near Dodger Stadium. The Dodgers denied access to stadium property and stated there were no plans for immigration raids during events.",
                "The Dodgers' public response lagged initial events, culminating in a June 20 pledge of $1 million for direct assistance to affected families.",
                "Angel City FC acted earlier and more visibly with a “This Is Immigrant City” solidarity initiative that included pre-match messaging and distribution of “Immigrant City Football Club” T-shirts to fans, aligning with the club's established community-impact model.",
                "In September 2025, the Supreme Court's decision in Noem v. Vasquez Perdomo stayed a lower-court order that limited certain enforcement practices in Los Angeles County, heightening risk for immigrant communities and raising the stakes for local stakeholder engagement.",
            ]),
            ("callout", "Implication for executives", "Purpose and performance are converging. In markets with diverse, values-driven fan bases, credible community alignment is a strategic capability that influences revenue durability, partner fit and organizational trust."),
        ]),
        dict(id="values-driven-fan", kicker="Introduction", h="The rise of the values-driven fan", blocks=[
            ("stats", [("63%", "of consumers buy or advocate for brands based on beliefs and values"),
                       ("70%", "of fans, and nearly 90% of industry professionals, believe teams should act on social or environmental issues"),
                       ("84%", "of Gen Z report higher trust in brands that align with their personal values")]),
            ("p", "Across major consumer studies, values alignment correlates with purchase and advocacy. Younger cohorts (Gen Z and Millennials) are especially likely to align with brands, sports teams included, that show visible, authentic commitments to the communities they serve. In practice, this shift reframes fans from passive consumers to active stakeholders whose real-time feedback loops (social platforms, supporter groups, local media) can accelerate or erode brand equity."),
            ("list", ["Data consistently show the shift from transactional loyalty to values-based allegiance.",
                      "Fans now act as stakeholders with digital tools to hold organizations accountable in real time.",
                      "Loyalty increasingly depends on authentic, ethical alignment as much as performance."]),
        ]),
        dict(id="context", kicker="Context", h="June 2025 ICE operations in Los Angeles", blocks=[
            ("p", "From June 1 to 26, 2025, masked Immigration and Customs Enforcement (ICE) agents patrolled the streets of Los Angeles in unmarked vans, targeting individuals they suspected were in the country illegally. This resulted in more than two thousand arrests, many involving Spanish-speaking individuals with longstanding community ties. Public demonstrations followed, reflecting concerns about civil liberties and community safety."),
            ("stats", [("2,000+", "arrests in 26 days"), ("68%", "of those arrested had no criminal convictions"),
                       ("57%", "had never been charged with a crime"), ("50%", "were confirmed Mexican nationals")]),
            ("p", "Of 330 Mexican nationals surveyed, 52% had lived in the U.S. for 10 or more years, 36% for 20 or more years, and 31% had U.S.-born children."),
            ("list", ["Reports of federal agents near Dodger Stadium generated substantial scrutiny. The Dodgers stated agents were denied access to stadium parking areas and affirmed there were no plans for enforcement actions during games. Federal authorities indicated activity near the stadium was unrelated to in-stadium operations.",
                      "Los Angeles County's population includes one of the largest Hispanic and Latino communities in the United States. Latino Angelenos also make up a substantial segment of the Dodgers' fan base, heightening the salience of organizational choices for local stakeholders."]),
            ("p", "Given that roughly 40% of the Dodgers' fan base identifies as Latino, mirroring Los Angeles County's 49% Latino population, the raids and surrounding tension struck directly at the core of the franchise's cultural constituency."),
        ]),
        dict(id="dodgers", kicker="Case comparison", h="Los Angeles Dodgers", blocks=[
            ("steps", [("Pacing of response", "The Dodgers organization did not initially issue a public statement; public criticism and fan pressure increased as events unfolded citywide and the team stayed silent. On June 20, the club announced a $1 million commitment, structured as direct assistance in partnership with civic entities, to support families affected by enforcement actions."),
                       ("Game-day perimeter activity", "The club publicly stated it denied federal agents access to stadium parking areas and that games would proceed as scheduled."),
                       ("Fan-facing incidents", "A fan was removed after displaying an anti-ICE banner. Another was denied entry while wearing a traditional Mexican sarape. On June 14, Latina artist Nezza reported being asked to sing the national anthem in English rather than her planned Spanish version; she still performed it in Spanish.")]),
            ("p", "Collectively, these moments fed a narrative that the organization was disengaged from the communities that built its fan base and sustained its success."),
            ("quote", "What's happening in Los Angeles has reverberated among thousands upon thousands of people, and we have heard the calls for us to take a leading role on behalf of those affected. We believe that by committing resources and taking action, we will continue to support and uplift the communities of Greater Los Angeles.", "Stan Kasten, Dodgers President and CEO, June 20, 2025"),
            ("p", "According to USA Today, the contribution was directed to the California Community Foundation (CCF) for distribution through its L.A. Neighbors Support Fund. The design called for 1,000 families to receive $1,000 each in cash relief, delivered before the end of August 2025 via community partners in coordination with the City of Los Angeles. CCF confirmed receipt of funds on social media and linked to the program but did not later publish detailed public reporting on distributions. Local journalist Nick Valencia and others sought verification without response, leaving lingering questions about scope and transparency."),
            ("scale", [("Projected annual revenue", 752_000_000, "$752M"), ("Player payroll", 500_000_000, "over $500M"),
                       ("Community relief fund", 1_000_000, "$1M, 0.13% of revenue"), ("Per-family grant", 1_000, "$1,000")]),
            ("p", "The average monthly cost of living for a family of three in Los Angeles County in 2025 exceeded $3,400, including roughly $2,636 for housing and $841 for food. While the one-time grant provided short-term help, it covered less than one-third of a typical month's expenses."),
            ("question", "Knowing the team's revenue alongside the real cost of living in Los Angeles, did the team do enough to support a large community that supports the team?"),
            ("pair", ("Positive", "Partnering with an established civic foundation ensured credible administration and avoided politicization. The gesture demonstrated awareness and intent to support impacted families."),
                     ("Negative", "The scale of relief was modest relative to the team's economic capacity and the breadth of community impact. The lag between crisis onset and public response weakened the narrative of leadership, while limited transparency on distribution outcomes blunted reputational recovery.")),
            ("p", "In the age of values-driven fandom, proportionality, timing and follow-through weigh as heavily as the act itself. One-off philanthropy, however well-intended, rarely satisfies stakeholder expectations for authenticity or sustained partnership. Delayed actions can result in unrecoverable loss of trust and fan loyalty."),
            ("callout", "Executive readout", "The donation addressed immediate needs and signaled concern without taking a formal policy position. The cadence of communication, perceived as delayed by many stakeholders, allowed a narrative of organizational detachment to form before the assistance announcement landed. Managing perimeter law-enforcement optics proved material to reputational risk: visible federal presence near the venue created confusion that required prompt, unambiguous clarification."),
        ]),
        dict(id="angel-city", kicker="Case comparison", h="Angel City FC", blocks=[
            ("p", "In contrast, Angel City FC responded within days of the raids. It issued a clear and timely statement of solidarity with immigrant communities, emphasizing the club's belief in equity, dignity and belonging for all Angelenos. The organization launched the “Immigrant City Football Club” campaign, introducing limited-edition merchandise with all proceeds directed to immigrant rights organizations, and partnered with local advocacy groups to provide direct support to affected families. This response was not reactive; it was an extension of an operating model intentionally designed to integrate social purpose into every aspect of the club's identity."),
            ("p", "The initiative drew immediate attention, aligned with ACFC's established community-impact model, where 10% of sponsorship revenue is reinvested into local programs, and generated substantial fan engagement and earned media."),
            ("steps", [("Timeliness and clarity", "ACFC moved quickly with a visible solidarity initiative (“This Is Immigrant City”), including pre-match statements and distribution of approximately 10,000 “Immigrant City Football Club” T-shirts to fans, also worn by players and staff. Many more sold through the online team store and other retail outlets."),
                       ("Structural credibility", "Actions aligned with the club's standing community-impact architecture (a defined sponsorship reinvestment model and dedicated community programs), reinforcing that the response was mission-consistent rather than episodic.")]),
            ("stats", [("~10,000", "“Immigrant City” T-shirts distributed to fans"), ("2.5M+", "social media impressions in the first 60 days"),
                       ("3", "new mission-aligned sponsors secured"), ("10%", "of sponsorship revenue reinvested in local programs")]),
            ("p", "New revenue from “Immigrant City” product sales was not disclosed. Veloxity Global estimates it exceeded $100,000 and could be closer to $600,000, based on available but unconfirmed product sales data. The campaign also earned coverage in major national and local outlets."),
            ("callout", "Executive readout", "Speed, message discipline and alignment with an established community-impact model reinforced credibility. Fan engagement scaled organically as supporters amplified a message that matched prior organizational behavior. Angel City's authenticity was structural: ownership includes community leaders, players and social-impact investors, ensuring governance reflects the fan base."),
            ("question", "What could the Dodgers' impact have been had its response been the result of an established and authentic community engagement strategy rather than reactionary?"),
        ]),
        dict(id="community", kicker="Stakeholder viewpoint", h="How fans interpreted the Dodgers' response", blocks=[
            ("p", "Vladimir De Jesus Santos is a Salvadoran-American writer, filmmaker and cultural commentator based in Los Angeles whose work centers on the first-generation American experience, community identity and the social dynamics shaping Latino neighborhoods across the city. He brings more than a decade of creative and documentary experience, informed by his lived experience as the child of immigrants and as a lifelong Los Angeles sports fan."),
            ("list", ["The donation came too late to rebuild trust.",
                      "Limited transparency and accessibility reduced its real impact.",
                      "A timely statement and support for legal services would have meaningfully strengthened community trust."]),
            ("p", "Santos said the Dodgers' $1 million contribution, while helpful in principle, felt “too little too late” given the timing and scale of events. Public concern had already escalated over reports of federal agents staging near Dodger Stadium, and the announcement did not fully address the underlying community unease. He noted that the amount appeared small relative to the organization's financial capacity and its dependence on Latino fan support, and that families most affected might face barriers or discomfort navigating assistance systems for what he described as “paltry sums.”"),
            ("p", "In his view, the most meaningful action would have been an early, direct public statement acknowledging the impact of the raids on Latino and immigrant communities. He cited Angel City FC and LAFC as organizations that issued statements quickly, and suggested the Dodgers could also have funded legal assistance for families facing detention or deportation, a deeper commitment likely to strengthen long-term goodwill among Angelenos."),
        ]),
        dict(id="legal", kicker="Legal and operating backdrop", h="Noem v. Vasquez Perdomo (September 2025)", blocks=[
            ("p", "In September 2025, the U.S. Supreme Court's ruling in Noem v. Vasquez Perdomo broadened federal discretion in immigration enforcement, permitting appearance, language and occupational factors in detention assessments. Justice Sonia Sotomayor warned the decision could legitimize racial profiling."),
            ("p", "The decision heightened anxiety among Latino Angelenos and underscored the importance of clear, community-oriented communication from local institutions, including sports franchises. For teams with large Latino fan bases, or any team in a diverse urban market, remaining silent or reactive during such moments can erode trust, alienate fans and invite reputational risk."),
        ]),
        dict(id="action", kicker="Practical action", h="Action checklist for ownership and the C-suite", blocks=[
            ("steps", [("Establish governance", "Seat a cross-functional community-impact committee and share authority over budgets, partners and response protocols."),
                       ("Codify thresholds", "Define when and how the organization speaks: incident tiers, message templates, a spokesperson matrix."),
                       ("Map stakeholders", "Maintain sustained, reciprocal relationships with trusted community organizations, legal aid providers and city contacts for coordinated responses."),
                       ("Instrument the venue", "Align security procedures with cultural-expression guidelines; pre-approve items and signage rules; staff a rapid-response communications cell for game days."),
                       ("Publish and iterate", "Release an annual impact report; tie leadership compensation in part to community KPIs; run after-action reviews after high-salience events.")]),
            ("h3", "The business case: why it pays to get this right"),
            ("steps", [("Revenue durability", "Values-consistent action supports retention among younger cohorts and protects share of wallet during performance cycles."),
                       ("Partner fit", "Brands increasingly screen for reputation and community alignment; credible programs expand the pool of mission-aligned sponsors."),
                       ("Operational resilience", "Clarity on key issues, actions and community resources reduces rumor-driven disruption and lowers reputational risk premiums.")]),
        ]),
        dict(id="leaders", kicker="What this means", h="What this means for sports owners and industry leaders", blocks=[
            ("steps", [("Silence is a strategic choice", "In diverse, digitally networked markets, a posture of neutrality can be read as indifference or complicity. Teams must be prepared to make statements rooted in defined community values: not a political stance, but an authentic response when their fans and community are affected."),
                       ("Fan identity is part of the product", "Cultural expression (language, heritage items) is integral to the in-stadium experience for many supporters; how it is handled at security and in game-day operations directly affects trust and lifetime value."),
                       ("Credibility is cumulative", "Stakeholders assess crisis moves against a history of actions. Programs embedded in governance, budgeting and partnerships travel farther and faster in moments of stress than ad-hoc gestures."),
                       ("Operational clarity matters", "Visible law-enforcement activity near venues is high-salience. Pre-agreed protocols and coordinated communications with authorities protect brand and fan confidence.")]),
        ]),
        dict(id="trust", kicker="Operating model", h="The TRUST Framework™", blocks=[
            ("p", "To meet the expectations of today's values-driven fans, sports organizations must move beyond transactional relationships and embed purpose into their core operations. Developed by Broad Consultants, the TRUST Framework™ is a structured approach for operationalizing authenticity, strengthening credibility and building enduring fan and community relationships, moving from reactive communication to sustained, measurable impact."),
            ("steps", [("T · Take action in the moment", "Establish a defined platform with community partners before a crisis occurs; issue timely, specific, values-driven communications; build credible community partnerships in advance."),
                       ("R · Reinforce the commitment", "Convert gestures into multi-year initiatives with local organizations; earmark a defined share of sponsorship or ticket revenue for community impact; track and report progress publicly."),
                       ("U · Understand and listen", "Maintain year-round engagement through supporter councils, community boards and digital feedback; co-create initiatives with fan groups; instrument sentiment data."),
                       ("S · Strengthen from within", "Align sponsorships, hiring, and player and staff education with stated values; audit partner fit; train game-day and security staff on culturally competent protocols."),
                       ("T · Track what matters", "Set KPIs that link purpose to performance (fan trust indices, engagement lift, sponsor retention, earned media value, policy improvement); publish annual impact reports.")]),
        ]),
        dict(id="conclusion", kicker="Conclusion", h="Credibility is built before the next inflection point", blocks=[
            ("p", "Angel City FC's approach illustrates how consistent, mission-aligned engagement can create both cultural and commercial resilience. The Dodgers' experience shows that delayed communication in a fast-moving civic moment invites stakeholder skepticism and disengagement, even when later actions, such as denying access to stadium property or committing financial support, align with community care."),
            ("p", "The broader story is still unfolding. The effects of the 2025 enforcement operations, the evolving legal landscape following Noem v. Vasquez Perdomo and the long-term implications for Los Angeles communities remain uncertain. Key questions persist about transparency in relief distribution, the durability of institutional commitments and how teams will navigate future civic flashpoints. Following the Dodgers' postseason success, some supporters on digital platforms have called for the team to decline a White House visit, underscoring how national visibility can intersect with local tensions."),
            ("p", "For sports owners, the strategic question is no longer whether to engage, but how to build durable credibility before the next inflection point. On-field success, even at the championship level, cannot fully insulate a team from the expectations of a values-driven fan base. Performance may earn applause, but it no longer guarantees loyalty or respect."),
            ("callout", "The takeaway", "Organizations that institutionalize trust operationally, financially and communicatively will be better positioned to sustain loyalty, attract aligned partners and protect enterprise value in an era where credibility is continuously tested."),
        ]),
    ],
)

PAPERS["gen-z-women-and-sports"] = dict(
    subtitle="Gen Z women and sports",
    published="October 13, 2025",
    contributors=PAPERS["ice-raids-and-la-sports"]["contributors"],
    sources=[
        'EY, "Gender gap narrowing in Gen Z sports engagement."',
        'Morning Consult, "Gen Z and women’s sports viewership."',
        'Deloitte, "2023 Women in Sports Fan Report."',
        'Wasserman, "The Collective study on women sports fans."',
        'ParityNow, "Gen Z loves women’s sports."',
        'Rain for Growth, "Women’s sports research report."',
        'Thinkhouse, "Youth Culture Uncovered: Sport and Purpose."',
        'Fast Company, "What women’s sports fans really want."',
        'ScienceDirect, "Purpose-driven Gen Z consumers in sport" (2024).',
        'openDemocracy, "Gen Z and the business of being woke."',
        'LinkedIn, "Woke impact: Millennials vs. Gen Z response."',
        'NOLA.com, "Flau’jae Johnson eliminates debt for Louisiana families."',
        'MarketWatch, "Taylor Swift generated $1B in value for NFL."',
        'SF Chronicle, "Golden State Valkyries debut."',
        'corp.formula1.com, "F1 Global Fan Survey: Gen Z female trends."',
        'Letics, "The power of AI in college sports," 2024.',
    ],
    sections=[
        dict(id="summary", kicker="Executive summary", h="Gen Z women are reshaping the business of sports", blocks=[
            ("p", "Gen Z women who are sports fans are emerging as one of the most powerful and transformational forces in the global sports ecosystem. Digital-first, purpose-driven and culturally engaged, this generation is reshaping the way sports are consumed, commercialized and experienced. With 79% of Gen Z women identifying as sports fans and 66% actively engaging through viewing, participation or attendance, they are not only watching sports, they are shaping its future."),
            ("p", "Beyond consumption, Gen Z women who are sports fans have an appetite for authenticity, community connection and impact, not just performance on the field. Meeting this demand requires infrastructure and strategy that many organizations have not yet built. This white paper explores the behaviors, values and expectations of this demographic and provides actionable strategies for leagues, brands and sports executives seeking sustainable growth and loyalty."),
            ("stats", [("79%", "of Gen Z women identify as sports fans"), ("$360B", "current disposable income of Gen Z women in the U.S."),
                       ("$24T", "projected lifetime earnings of Gen Z women"), ("$331M", "increase in Kansas City Chiefs brand value tied to the Swift–Kelce relationship")]),
        ]),
        dict(id="new-era", kicker="Introduction", h="A new era of fandom", blocks=[
            ("p", "Born between 1997 and 2012, Gen Z is the first generation of true digital natives. With an estimated 34 million Gen Z women in the United States and approximately 1.2 billion globally, this cohort is reshaping the cultural and commercial landscape of sports. For Gen Z women, sports are more than entertainment: they are platforms for cultural expression, social connection and purposeful engagement."),
            ("p", "As the visibility of women's sports grows and new leagues, athletes and narratives emerge, Gen Z women are redefining what it means to be a fan. Traditional drivers of fandom such as geography, legacy and team loyalty are being supplemented and, in some cases, replaced by identity, values and community."),
        ]),
        dict(id="viewing", kicker="Sports preferences", h="Sports preferences and viewing trends", blocks=[
            ("p", "Top sports leagues and events watched by Gen Z women over the past 12 months:"),
            ("stats", [("55%", "WNBA"), ("43%", "FIFA Women's World Cup"), ("40%", "NCAA"), ("39%", "NWSL")]),
            ("p", "Women's boxing and motorsports, particularly F1, are also on the rise, showing that Gen Z women fans are expanding their interest into traditionally male-dominated leagues. High-profile matchups, athlete storytelling and access to coverage are key to these viewership gains."),
            ("h3", "Purpose-driven fandom"),
            ("p", "Gen Z values authenticity and social impact. 70% of Gen Z believes that brands, including sports properties, must take a stand on social issues. Gen Z consumers reward purpose-driven behavior and penalize inauthentic or performative activism."),
            ("p", "Athlete activism is particularly powerful. Flau'jae Johnson, for example, is recognized not only for her performance on the court but also for her advocacy work, including efforts to eliminate medical debt for Louisiana families. This kind of purpose-aligned engagement increases emotional connection and loyalty among Gen Z fans."),
            ("callout", "What it means for franchises", "To capture the Gen Z fan's long-term loyalty, franchises need a strong social impact strategy rooted in authentic community engagement. Gen Z fans will expect their teams and athletes to act in important moments, and to do more than issue a solidarity statement."),
        ]),
        dict(id="athletes", kicker="Athlete influence", h="Athletes who speak for a generation", blocks=[
            ("p", "Gen Z women are gravitating toward franchises and athletes that reflect their values and identities. Global brands such as FC Barcelona Femení, Paris Saint-Germain Féminine and Australia's Matildas rank among the most-followed teams. In the U.S., the Golden State Valkyries gained instant popularity even before their WNBA debut."),
            ("steps", [("Naomi Osaka", "One of the most outspoken voices on mental health in sports. She prioritized her well-being over media obligations at the 2021 French Open, sparking a global conversation about athlete wellness, and wore masks bearing the names of Black victims of police violence during the U.S. Open."),
                       ("Sam Kerr", "Captain of the Australian national team and Chelsea FC, she has used her visibility to advocate for LGBTQ+ representation in sports. Openly queer, Kerr is celebrated for her authenticity and leadership, and has championed equal pay in women's football."),
                       ("Iga Świątek", "The top-ranked tennis player consistently uses her platform to speak on mental health, particularly for youth. She has launched educational campaigns in Poland, partnered with UNICEF and spoken out in solidarity with Ukrainian athletes and children."),
                       ("Flau'jae Johnson", "The LSU basketball star and rapper embodies the intersection of culture, sport and advocacy. She has used her NIL platform to give back, including partnering with Experian to eliminate $5 million in medical debt for families in Louisiana.")]),
            ("p", "Organizations that invest in systems that support athlete voices and other authentic community engagement will build trust and credibility with Gen Z women fans. When these practices become part of organizational identity, they create lasting loyalty."),
        ]),
        dict(id="swift", kicker="Case in point", h="The NFL, Taylor's Version", blocks=[
            ("p", "Few cultural figures capture the economic influence of Gen Z women like Taylor Swift. Her relationship with NFL star Travis Kelce offers a compelling case study in how Gen Z female fandom translates into direct financial returns. Within months of Swift's public association with the Kansas City Chiefs, the franchise saw a $331M increase in brand value, while the NFL as a whole captured nearly $1B in added publicity value."),
            ("stats", [("$331M", "increase in Chiefs brand value"), ("~$1B", "added publicity value for the NFL"),
                       ("+400%", "surge in Kelce jersey sales"), ("57%", "of the Chiefs' fan base are women, the highest share in the league"),
                       ("+9%", "year-over-year growth in women's NFL viewership, outpacing men")]),
            ("p", "Merchandise sales spiked and Chiefs ticket prices climbed under what analysts termed the “Swift tax,” reflecting unprecedented demand. Women's viewership of the NFL reached record highs."),
            ("callout", "Why it matters", "Cultural catalysts can accelerate Gen Z women's engagement and translate directly into ROI across merchandise, ticketing, sponsorship and media rights. Women are not a peripheral audience segment but a primary engine of growth when fandom intersects with cultural relevance."),
        ]),
        dict(id="digital", kicker="Digital and social engagement", h="Fan identity and behavior online", blocks=[
            ("p", "Gen Z consumes sports content primarily on TikTok, Instagram Reels and YouTube Shorts, platforms that give quick, personalized access to highlights, behind-the-scenes content and athlete storytelling. This demographic expects sports to be interactive and conversational rather than passive. Gen Z women are more likely than other cohorts to follow athletes rather than teams, share sports content and take part in online fandom communities. They co-create content and engage with athletes as multidimensional public figures, and their fandom often aligns with their social, cultural and political identities."),
            ("p", "While 32% of all sports fans use social platforms during live events, the figure jumps to 43% among Gen Z, and passes 90% for general sports content consumption. Nearly two-thirds of Gen Z regularly use social platforms to catch up on sports, with 71% often viewing through social media channels. Although gender-specific breakdowns are limited, available indicators (for example, 50% of Gen Z women in Europe follow sports, according to Getty Images) suggest Gen Z women mirror or exceed these trends."),
            ("table", ["Category", "General sports fan population", "Gen Z fans (including women)"], [
                ["Live viewing with social media", "32% use social media while watching live sports", "43% use social media while watching live sports"],
                ["Diehard fan social use", "88% of diehard fans use social media as part of their sports media mix", "—"],
                ["Platform preferences", "52% use Instagram; 32% use X (Twitter)", "60% follow teams or athletes on social media while watching live"],
                ["General social consumption", "—", "Over 90% consume sports content on social media"],
                ["Multi-screen behavior", "33% list social media as their second-most-used sports content channel", "66% use social media to catch up on sports"],
                ["Frequency of social viewing", "—", "71% often or very often watch sports content on social media"],
                ["Live browsing during events", "—", "43% browse social media while watching live sports"]]),
        ]),
        dict(id="sponsorship", kicker="Sponsorship", h="Accelerating growth in women's sports sponsorship", blocks=[
            ("p", "The 2024–25 sponsorship cycle saw a 12% year-over-year increase in women's sports sponsorships across North America, significantly outpacing most men's professional leagues. The NWSL and WNBA led with 19% year-over-year gains, according to SponsorUnited. Globally, women's sports posted a 22% annual increase in sponsorship activations, totaling more than 5,500 distinct campaigns across golf, tennis, basketball, soccer and more."),
            ("stats", [("+12%", "women's sports sponsorship growth in North America, 2024–25"), ("+19%", "NWSL and WNBA sponsorship growth"),
                       ("+22%", "global growth in sponsorship activations"), ("5,500+", "distinct sponsorship campaigns")]),
            ("p", "This wave is driven in part by brands repositioning toward Gen Z values: authenticity, social equity and community uplift. Sponsorship growth is not merely a function of media exposure; it is the product of intentional investment in identity-driven, youth-led culture."),
            ("table", ["Strategic priority", "Output", "Impact"], [
                ["Invest in female-led properties", "Sponsorship growth confirms strong market demand. This is a commercial growth driver, not a trend.", "Charlotte Tilbury became the first female-founded sponsor of F1 Academy, led by Susie Wolff, signaling commercial validation for female-led motorsport."],
                ["Prioritize engagement metrics", "Follower metrics demonstrate the value of social storytelling and digital traction.", "The WNBA's social engagement per 1,000 TikTok followers is 272.24, compared with 17.07 for the NBA."],
                ["Embed purpose into sponsorship", "Social investment models deepen loyalty and align with Gen Z values.", "Angel City's “10% Sponsorship Model” reinvests a portion of every sponsorship into community initiatives (more than $7M to date)."],
                ["Pursue Gen Z-aligned partnerships", "Collaborate with culturally relevant brands that reflect youth identity and social relevance.", "Bandai Namco (Tamagotchi) entered a four-year partnership with ACFC in 2025, the first toy brand to sponsor a U.S. pro women's team."],
                ["Champion athlete sponsorships", "Gen Z fans reward brands that elevate individual women athletes. This is a scalable ROI opportunity.", "Caitlin Clark's NIL deals were estimated at $3.1M+, among the highest for a female college athlete, while at Iowa."]]),
        ]),
        dict(id="outlook", kicker="Financial outlook", h="Projected revenue impact, 2025–2045", blocks=[
            ("p", "Projected revenue impact on the sports economy from Gen Z women who are sports fans, under three growth scenarios (compound annual growth rate, CAGR):"),
            ("stats", [("$7B", "Conservative: 8% CAGR, from $1.5B in 2025 to $7B by 2045"), ("$15B", "Baseline: 12% CAGR, from $1.5B to $15B by 2045"),
                       ("$28B", "Aggressive: 16% CAGR, from $1.5B to $28B by 2045")]),
            ("lines", "Projected global women's sports revenue, 2025–2045 ($ billions)", 1.5, [("Conservative, 8% CAGR", 7), ("Baseline, 12% CAGR", 15), ("Aggressive, 16% CAGR", 28)]),
            ("p", "The curve shows how compounding growth, accelerated by Gen Z female fan engagement and the Great Wealth Transfer, could reshape the global sports economy over the next two decades."),
        ]),
        dict(id="roi", kicker="Return on investment", h="The ROI of Gen Z women who are sports fans", blocks=[
            ("p", "From the vantage point of investors, chief financial officers and growth leaders, the Gen Z woman sports fan is not simply a new demographic: she is a macroeconomic force. Over the next two decades, her spending power will be amplified by two converging dynamics: the acceleration of women's sports as an investable asset class and the unprecedented intergenerational transfer of wealth."),
            ("h3", "Immediate market impact (0–5 years)"),
            ("steps", [("Current spending power", "Gen Z women already command $360 billion in disposable income in the U.S., influencing ticket sales, lifestyle merchandise, wellness and sports-adjacent retail."),
                       ("Engagement multiplier", "Sponsorship campaigns targeting Gen Z women fans generate 2–3x higher earned media ROI than traditional male-focused activations, driven by social amplification on TikTok, Instagram and streaming platforms."),
                       ("Women's sports growth curve", "The WNBA, NWSL and NCAA women's basketball continue to post double-digit viewership gains (a 36% increase for the 2024 WNBA Finals). First movers benefit from favorable entry valuations.")]),
            ("h3", "Medium-term growth (5–10 years)"),
            ("steps", [("Lifetime earnings expansion", "By 2035, Gen Z women will be the largest cohort in the U.S. workforce, contributing to more than $24 trillion in lifetime earnings. Sports spending will shift toward gender-balanced consumption."),
                       ("Sponsorship inflation", "Women's sports sponsorship revenues are projected to grow at 10–12% CAGR through 2035. Expansion fees that reached $115M in 2025 are forecast to surpass $200–250M per franchise by 2035, producing 3–5x returns for early equity investors."),
                       ("Wealth transfer acceleration", "The Great Wealth Transfer, an estimated $84 trillion passed down by 2045 with $30 trillion flowing to women, will enhance Gen Z women's purchasing power across sports consumption, philanthropy and purpose-driven sponsorship.")]),
            ("h3", "Long-term market impact (10+ years)"),
            ("steps", [("Media rights breakout", "Women's sports are projected to capture 15–20% of global sports media rights revenues by 2045, up from less than 2% in 2023: multi-billion-dollar broadcast and streaming contracts across North America, Europe and Asia."),
                       ("Generational loyalty", "Gen Z women's fandom is values-first and identity-linked, creating longer retention cycles and compounded lifetime value across ticketing, merchandise and digital subscriptions."),
                       ("Equity premium", "Organizations that align with Gen Z women early will build cultural equity premiums: higher franchise valuations, stronger athlete IP monetization and expansion into beauty, wellness, fashion and experiential retail.")]),
            ("h3", "Strategic ROI"),
            ("list", ["Short-term arbitrage: entry into women's sports today is akin to acquiring undervalued equities in the early growth stage, with low acquisition costs and outsized long-term upside.",
                      "Wealth transfer tailwind: as Gen Z women inherit unprecedented wealth and expand workforce participation, their influence will redefine sports' total addressable market over the next two decades."]),
            ("p", "The next 5–20 years will not merely see incremental growth but a structural rebalancing of global sports economics, where female fans and athletes move from the periphery to the center of value creation. Community and social impact initiatives are no longer nice-to-haves relegated to a charitable foundation; purpose must be embedded in every part of the organization. When social issues arise, teams must have the infrastructure to speak up in an authentic way rooted in community needs. Gen Z can spot performative activism, and expects teams and athletes to act with substance."),
        ]),
        dict(id="sephora", kicker="Pulling it all together: a case study", h="Sephora's strategic play for Gen Z women sports fans", blocks=[
            ("p", "Many indicators suggest Sephora has executed a calculated pivot toward Gen Z women sports fans, moving beyond conventional beauty marketing to embed itself in sports culture. It began in early 2025 with a multi-year sponsorship of Unrivaled, the women's off-season basketball league founded by WNBA stars Napheesa Collier and Breanna Stewart. The partnership gave Sephora high-visibility spaces such as the players' tunnel and glam rooms, which translated into outsized social engagement via athlete “fit checks” and pre-game storytelling on TikTok and Instagram."),
            ("p", "Momentum accelerated when Sephora became a founding partner of two WNBA expansion franchises, the Toronto Tempo and the Golden State Valkyries. In a first for women's basketball, the Valkyries granted naming rights to their custom-built training hub, now the Sephora Performance Center: an investment in infrastructure and cultural equity, not just exposure. Financial terms are undisclosed, but the Tempo's $115 million expansion fee and the Valkyries' $50 million entry show the capital intensity of WNBA growth."),
            ("p", "Sephora also extended its reach through media, with a product placement in Netflix's sports comedy Running Point, in which Sephora sponsors a fictional men's pro team: a narrative mirror of its real-world ambition to collapse the boundaries between beauty and sport."),
            ("steps", [("Top 10 streaming debut", "Running Point premiered February 27, 2025, and immediately entered Netflix's Top 10."),
                       ("Audience reach", "It passed 1 billion minutes viewed in its debut week, ranking #4 across all streaming platforms."),
                       ("Renewal momentum", "Renewed for a second season within days; the industry assumes Sephora continues as an anchor sponsor."),
                       ("Gen Z resonance", "Women-led storytelling, a short-form bingeable format, and female creative leadership (Kate Hudson starring, Mindy Kaling among the creative leads) all align with Gen Z women's values.")]),
            ("h3", "Sephora's ROI within the women's sports growth curve"),
            ("p", "The projected expansion of women's sports revenue from $1.5 billion in 2025 to as much as $28 billion by 2045 provides a framework for evaluating Sephora's strategy. As an early, foundational partner, Sephora is positioned to benefit from the compounding appreciation of this asset class."),
            ("table", ["Scenario", "Revenue projection 2045", "ROI multiplier", "Estimated Sephora asset value"], [
                ["Conservative (8% CAGR)", "$7B", "3x", "$150M"], ["Baseline (12% CAGR)", "$15B", "5x", "$250M"], ["Aggressive (16% CAGR)", "$28B", "8x", "$400M"]]),
            ("steps", [("Short-term (0–5 years)", "Brand equity at a discounted valuation: high-visibility assets locked in at a fraction of future cost. Early glam room and “fit check” activations produced 2–3x higher earned media value than equivalent spend in men's leagues."),
                       ("Medium-term (5–10 years)", "Sponsorship inflation: comparable deals may be priced 2–3x higher by 2035, making today's rights undervalued assets. With $30 trillion projected to flow to women by 2045, Sephora is positioned as the incumbent brand in both beauty and sports."),
                       ("Long-term (10–20 years)", "Cultural equity premium and compounding lifetime value: legacy positioning brings consumer loyalty and bargaining power when rights are renegotiated, as Gen Z women's purchasing power grows.")]),
            ("p", "From an investor or CFO perspective, Sephora's early entry is a portfolio diversification strategy into a high-growth, undervalued market. In the baseline scenario its sponsorship assets could appreciate 3–5x in intangible brand value; in the aggressive scenario, returns could rival those of early sponsors of men's leagues in the 1970s and 1980s. Its partnership with the Valkyries also carries a community development dimension across the Bay Area, focused on educational access, local leaders and mentors, and leadership pipelines for the next generation of women."),
            ("callout", "Why it matters for brands and sports executives", "Gen Z female sports fans are media natives who reward brands that meet them authentically, through engagement centered on purpose, identity and cultural narrative. Rather than conventional logo placement, partnerships like Sephora's represent deep cultural alignment, co-creating narratives that elevate fans and athletes with digital-first content strategies."),
        ]),
        dict(id="forward", kicker="Moving forward", h="Overall insights for sports executives", blocks=[
            ("p", "To engage Gen Z women, sports executives must rethink strategy across content, experience and brand values:"),
            ("steps", [("Embed purpose", "Purpose cannot be a campaign. It must be operationalized across the organization and authentically championed by athletes and staff, ready to respond on social issues."),
                       ("Prioritize inclusion", "Representation matters in leadership, broadcast and brand voice. Gen Z women want to see themselves in the sports they follow."),
                       ("Design for platforms", "TikTok, Instagram and Shorts are not optional. They are core to discovery, engagement and brand loyalty."),
                       ("Invest in women's sports", "Build the ecosystem, from youth pipelines to professional leagues, with dedicated funding, infrastructure and media support."),
                       ("Enable two-way engagement", "Create participatory fan experiences that invite co-creation, community leadership and shared storytelling.")]),
            ("callout", "The takeaway", "Gen Z female sports fans are not a niche; they are a generational force reshaping the business of sports. Organizations that support athlete voices and authentic community engagement, and that build with, not just market to, Gen Z women will unlock long-term loyalty, cultural relevance and sustainable brand equity."),
        ]),
    ],
)
