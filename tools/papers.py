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
