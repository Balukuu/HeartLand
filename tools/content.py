# -*- coding: utf-8 -*-
"""Site content: practice areas, people, sectors, FAQs.

Sources: the firm profile PDF (areas, sectors, partner bios, contact details) and the
website redesign PDF (copy for the home page, the Banking & finance page, the booking flow).
Practice-area wording beyond Banking & finance is a DRAFT written for this build and should be
reviewed by the firm before launch.
"""

# ------------------------------------------------------------------ clusters (home page cards)
# Five categories, set by the Managing Partner on 2026-12-14. The category lead is the partner who leads most of its areas;
# each area still names its own lead below (lead=...), so a category can hold areas led by different partners.
CLUSTERS = [
    dict(slug="corporate-finance-advisory", name="Corporate & finance advisory",   # lead: Martha Uwizeye
         blurb="Governance, contracts, regulation, tax, lending and payments for businesses, lenders and fintechs."),
    dict(slug="energy-environment", name="Energy & environment",                   # lead: Frank Uche
         blurb="Energy projects, natural resources and environmental regulation, for investors, developers and organisations."),
    dict(slug="investment-real-estate", name="Investment & real estate",           # lead: Daniel Muwanguzi
         blurb="Mergers, acquisitions, investments and construction projects, from structuring to completion."),
    dict(slug="dispute-resolution", name="Dispute resolution",                     # lead: Abraham Mumbere
         blurb="Litigation and arbitration that protects your rights at every stage."),
    dict(slug="people-private-clients", name="People & private clients",           # lead: David Israel Kisaakye (Abraham leads Elderly law)
         blurb="Employment, immigration, family and estates, handled with care."),
]
# the page each home card links to
CLUSTER_LINK = {
    "corporate-finance-advisory": "corporate-commercial",
    "energy-environment": "energy-environment",
    "investment-real-estate": "mergers-acquisitions",
    "dispute-resolution": "civil-litigation",
    "people-private-clients": "employment",
}

# ------------------------------------------------------------------ practice areas
def _a(slug, name, cluster, intro, overview, help_, lead=None, short=None, kw=""):
    return dict(slug=slug, name=name, cluster=cluster, intro=intro, overview=overview,
                help=help_, lead=lead, short=short or intro, kw=kw)

AREAS = [
    _a("corporate-commercial", "Corporate & commercial", "corporate-finance-advisory",
       "Company formation, governance, contracts and transactions for businesses of every size.",
       "We advise founders, companies and organisations on how they are set up, governed and run, and on the contracts and transactions that move them forward. Our clients range from small and medium-sized enterprises to national and multinational corporations.",
       [("Company formation", "Incorporation, shareholder arrangements and corporate records."),
        ("Governance", "Advice for boards, directors and shareholders."),
        ("Contracts", "Drafting and negotiating commercial agreements."),
        ("Transactions", "Support on investments, restructurings and deals.")],
       lead="martha-uwizeye", kw="company law business contracts"),
    _a("banking-finance", "Banking & finance", "corporate-finance-advisory",
       "Advice on lending, securities, payments and fintech licensing, for lenders, borrowers and payment providers in Uganda.",
       "We act for lenders, borrowers and payment providers on financing, security and regulatory matters in Uganda. Our work runs from facility agreements and security packages to payments arrangements and licensing for fintechs. You can expect clear, practical advice that keeps transactions moving.",
       [("Lending", "Loan and facility agreements for lenders and borrowers."),
        ("Securities", "Taking, registering and enforcing security."),
        ("Payments", "Payment services and mobile money arrangements."),
        ("Fintech licensing", "Licensing and regulatory approvals for fintechs.")],
       lead="martha-uwizeye", short="Lending, securities, payments and fintech licensing.",
       kw="bank loan lending security payments fintech mobile money"),
    _a("mergers-acquisitions", "Mergers & acquisitions", "investment-real-estate",
       "Advice on buying, selling and combining businesses, from first term sheet to completion.",
       "We support buyers, sellers and investors through the legal side of mergers, acquisitions and investments. The focus is clear structuring, thorough due diligence and keeping a transaction on track.",
       [("Due diligence", "Legal review of the business, its contracts and its risks."),
        ("Deal structuring", "Share and asset deals, joint ventures and investments."),
        ("Transaction documents", "Negotiating and drafting the agreements that close the deal."),
        ("Completion", "Conditions, filings and post-completion matters.")],
       lead="daniel-muwanguzi", short="Buying, selling and combining businesses.", kw="M&A merger acquisition investment"),
    _a("regulatory-compliance", "Regulatory compliance", "corporate-finance-advisory",
       "Practical compliance frameworks that keep your business on the right side of the regulator.",
       "We help businesses understand the rules that apply to them and build compliance into how they operate. Our advice is practical and proportionate, whether you are entering a regulated sector or tightening existing controls.",
       [("Compliance reviews", "Identifying gaps against the laws and regulations that apply to you."),
        ("Policies and frameworks", "Practical internal policies your team can follow."),
        ("Regulator engagement", "Support when dealing with regulators and authorities."),
        ("Licences and approvals", "Applications and ongoing regulatory requirements.")],
       lead="martha-uwizeye", kw="compliance regulation licence"),
    _a("intellectual-property", "Intellectual property", "corporate-finance-advisory",
       "Protecting and commercialising the brands, creations and know-how your business depends on.",
       "We help individuals and businesses protect what they create and make it work commercially. That includes brands, original works and the agreements that let others use them on the right terms.",
       [("Trademarks", "Protecting names, logos and brands."),
        ("Copyright", "Original works, content and creative output."),
        ("Licensing and assignment", "Agreements that let others use your rights, on your terms."),
        ("Enforcement", "Acting when your rights are copied or misused.")],
       lead="david-israel-kisaakye", short="Protecting brands, creations and know-how.", kw="IP trademark copyright patent"),
    _a("tax", "Tax", "corporate-finance-advisory",
       "Tax advice that supports sound decisions on transactions, structures and estates.",
       "We help businesses and individuals understand the tax consequences of what they plan to do, before they do it. Our advice connects tax with the commercial, transactional and estate-planning side of the matter.",
       [("Business tax advice", "Understanding the tax position of how you operate."),
        ("Transaction tax", "Tax considerations in deals, investments and restructurings."),
        ("Compliance", "Meeting filing and reporting obligations."),
        ("Estate and succession planning", "Planning with tax in mind for individuals and families.")],
       lead="abraham-mumbere", kw="taxation revenue"),
    _a("construction", "Construction", "investment-real-estate",
       "Contracts, claims and disputes for projects from site to handover.",
       "We advise owners, contractors and developers on the legal side of construction projects. That means getting the contract right at the start and dealing with delay, variation and payment disputes if they arise.",
       [("Construction contracts", "Drafting and reviewing project agreements."),
        ("Land and project matters", "Land, permits and the arrangements around a project."),
        ("Claims and variations", "Delay, cost and scope issues as the work progresses."),
        ("Dispute resolution", "Resolving construction disputes efficiently.")],
       lead="daniel-muwanguzi", kw="building contractor project land real estate property"),
    _a("cyber-law-ai", "Cyber law & AI", "corporate-finance-advisory",
       "Legal guidance on data, digital products and the responsible use of AI.",
       "Technology moves faster than the law, so we help businesses use data and AI with clarity about their obligations. Our advice is aimed at organisations building, buying or relying on digital tools.",
       [("Data protection", "Handling personal data lawfully and responsibly."),
        ("Technology contracts", "Software, platform and service agreements."),
        ("AI governance", "Policies and risk management for AI use."),
        ("Cyber incidents", "Legal steps when something goes wrong.")],
       kw="technology data privacy artificial intelligence cybersecurity"),
    _a("energy-environment", "Energy & environment", "energy-environment",
       "Advice on energy, natural resources and environmental regulation.",
       "We advise on projects and businesses in energy, natural resources and the environment, combining legal expertise with an eye on sustainability. Our clients include investors, developers, small businesses, start-ups and non-governmental organisations.",
       [("Energy projects", "Legal support across the life of an energy project."),
        ("Natural resources", "Rights, licences and regulation."),
        ("Environmental compliance", "Meeting environmental legal requirements."),
        ("Investment and regulation", "Navigating the rules that shape investment.")],
       lead="frank-uche", kw="environmental law oil gas power renewable"),

    _a("civil-litigation", "Civil litigation", "dispute-resolution",
       "Representation in the courts when a dispute cannot be settled any other way.",
       "When a dispute has to be decided by a court, we represent clients with a clear strategy and close attention to cost and time. Our approach is to resolve disputes as early as sensibly possible, and to be ready to proceed if that is not achievable.",
       [("Commercial disputes", "Disagreements between businesses and with counterparties."),
        ("Contract claims", "Enforcing and defending contractual rights."),
        ("Debt recovery", "Recovering money that is owed."),
        ("Court applications", "Urgent and interlocutory applications, and appeals.")],
       lead="abraham-mumbere", kw="court lawsuit dispute sue"),
    _a("alternative-dispute-resolution", "Alternative dispute resolution", "dispute-resolution",
       "Mediation and negotiated outcomes that resolve disputes quickly and keep relationships intact.",
       "Many disputes are better settled than fought. We help parties reach timely, amicable outcomes through mediation, negotiation and arbitration, before disagreement turns into commercial damage.",
       [("Mediation", "A structured process to reach an agreed outcome."),
        ("Negotiation", "Representing you in settlement discussions."),
        ("Arbitration", "Acting in arbitral proceedings."),
        ("Settlement agreements", "Recording an agreed outcome so that it holds.")],
       lead="abraham-mumbere", short="Mediation, negotiation and arbitration.", kw="ADR mediation arbitration"),
    _a("personal-injury", "Personal injury", "dispute-resolution",
       "Support for people who have been injured through someone else's negligence.",
       "If you have been injured because of someone else's fault, we can help you understand your options and pursue the compensation you may be entitled to. We handle these matters with sensitivity as well as rigour.",
       [("Accident claims", "Claims arising from road and other accidents."),
        ("Compensation", "Assessing and pursuing the losses you have suffered."),
        ("Insurance matters", "Dealing with insurers on your behalf."),
        ("Settlement", "Negotiating a fair outcome, or taking the claim to court.")],
       lead="abraham-mumbere", kw="injury accident compensation negligence"),

    _a("employment", "Employment", "people-private-clients",
       "Advice for employers and employees on contracts, workplace issues and disputes.",
       "We advise both employers and employees on the legal side of work. That ranges from putting the right contracts and policies in place to handling disciplinary matters, terminations and disputes.",
       [("Employment contracts", "Drafting and reviewing terms of employment."),
        ("Policies and handbooks", "Clear workplace policies that reflect the law."),
        ("Termination and redundancy", "Handling the end of employment properly."),
        ("Workplace disputes", "Resolving disagreements, formally or informally.")],
       lead="david-israel-kisaakye", kw="labour work employee employer dismissal"),
    _a("immigration", "Immigration", "people-private-clients",
       "Visas, permits and residency for individuals, families and businesses.",
       "We help individuals, families and businesses with the legal side of moving to and working in Uganda. Our aim is to make the process clear and keep your application on track.",
       [("Work permits", "Applications and renewals for foreign employees."),
        ("Visas and residence", "Entry, stay and residence for individuals and families."),
        ("Business immigration", "Supporting companies that bring in international staff."),
        ("Advice on status", "Understanding your options and obligations.")],
       kw="visa permit residence work permit citizenship"),
    _a("family-estates", "Family & estates", "people-private-clients",
       "Adoptions, probate and succession, handled with care.",
       "Family matters are personal, so we handle them with care and clarity. Our work includes adoptions, probate and succession, and planning for the future, with practical guidance at each stage.",
       [("Adoption", "Guiding families through the adoption process."),
        ("Probate and succession", "Administering estates and resolving succession matters."),
        ("Estate planning", "Wills and planning for the people you leave behind."),
        ("Family disputes", "Constructive resolution of family disagreements.")],
       lead="david-israel-kisaakye", short="Adoption, probate, succession and family matters.", kw="family law adoption wills probate succession divorce custody"),
    _a("elderly-law", "Elderly law", "people-private-clients",
       "Planning and protection for older people and their families.",
       "We help older people and their families plan ahead and stay protected. That includes estate planning, healthcare planning and acting where an older person has been abused or neglected.",
       [("Estate planning", "Arranging affairs while you are able to."),
        ("Healthcare planning", "Putting decisions about care on record."),
        ("Elder abuse and neglect", "Protecting older people from harm."),
        ("Family guidance", "Supporting families through difficult decisions.")],
       lead="abraham-mumbere", kw="elder senior aged care"),
    _a("entertainment-law", "Entertainment", "people-private-clients",
       "Contracts and rights for artists, producers, promoters and media businesses.",
       "We work with people and businesses in entertainment and media on the agreements and rights that underpin their work. Our aim is to make sure creators and producers are properly protected and fairly paid.",
       [("Talent and production contracts", "Agreements for artists, crews and producers."),
        ("Licensing and royalties", "Rights, usage terms and payment."),
        ("Events and promotion", "Agreements for shows, tours and promotions."),
        ("Rights protection", "Acting when work is used without permission.")],
       kw="music film media artist artists creative"),
    _a("sports-law", "Sports", "people-private-clients",
       "Contracts, governance and disputes for athletes, clubs and sports bodies.",
       "We advise athletes, clubs and sports organisations on the legal side of the game. That includes the contracts that define careers, the governance that keeps organisations on course, and disputes when they arise.",
       [("Athlete contracts", "Playing, representation and image-rights agreements."),
        ("Sponsorship", "Agreements with sponsors and partners."),
        ("Governance", "Constitutions and compliance for clubs and federations."),
        ("Disputes", "Resolving disputes within and between sports organisations.")],
       kw="athlete club football federation"),
]
AREA_BY_SLUG = {a["slug"]: a for a in AREAS}

# ------------------------------------------------------------------ people
PARTNERS = [
    dict(slug="abraham-mumbere", name="Abraham Mumbere", role="Managing Partner",
         focus="Dispute resolution, tax & elder law",
         phone="+256 756 838 371", email="mumbere@hladvocates.com",   # as printed on the Elder Law article (Oct 2026)
         bio=["Abraham is a Corporate Finance and Dispute Resolution Partner at Heartland Advocates. Abraham has developed a reputation for his ability to manage and ease multi-faceted disputes with particular focus on corporate and finance conflicts.",
              "He is characterised by his preference for resolving conflicts as quickly as possible before they result in commercial damage to our clients. His practice is commercially driven, alongside a humanitarian desire to practise elderly law, which has inspired him to venture into Estate Planning, Elder Abuse and Neglect as well as Healthcare Planning.",
              "Abraham is an Advocate of the High Court of Uganda and a member of the Uganda Law Society and East African Law Society."]),
    dict(slug="martha-uwizeye", name="Martha Uwizeye", role="Partner",
         focus="Corporate & finance advisory",
         phone="+256 757 073 232", email="uwizeye@hladvocates.com",
         bio=["Martha Uwizeye is a partner at the firm with a focus on corporate and commercial law, regulatory compliance, banking and finance, and land transactions.",
              "She has built a solid reputation for providing clear, practical legal advice on complex matters involving contract structuring, compliance frameworks, and high-value transactions. Martha regularly advises local and international clients, including financial institutions, private companies, and development agencies.",
              "Her approach to practice is marked by precision, strategic thinking, and a deep understanding of both business and regulatory environments. She is particularly drawn to matters that involve navigating legal grey areas and helping clients find practical, sustainable solutions.",
              "Martha also has a growing interest in the intersection of law and public policy, particularly within health and development sectors, where she continues to provide strategic input on reform and institutional capacity building."]),
    dict(slug="daniel-muwanguzi", name="Daniel Muwanguzi", role="Partner",
         focus="Investment & real estate",
         phone="+256 703 353 805", email="muwanguzi@hladvocates.com",
         bio=["Daniel has experience in intellectual property, corporate governance, land transactions and employment law. He also has extensive experience in real estate finance and management.",
              "He has worked both in government and the private sector as a compliance and legal officer."]),
    dict(slug="frank-uche", name="Frank Uche", full_name="Frank Ogwang Uche", role="Partner",
         focus="Energy & environment",
         phone="+256 701 789 113", email="uche@hladvocates.com",
         bio=["Frank Ogwang Uche is a diligent and industrious legal professional. He provides counsel to our clients on various legal domains, including corporate and commercial law, investment law, company law, energy, natural resources, environmental law, regulation, and compliance.",
              "He is dual-trained in Uganda and South Africa and holds an LLM in Energy and Environmental Law from the University of Cape Town. Furthermore, he has extensive experience supporting non-governmental organisations, small businesses, start-ups, and investors across Uganda, East Africa, and Southern Africa. His practice integrates legal expertise with a strong dedication to business sustainability and development.",
              "He is an advocate of the High Court of Uganda and an active member of both the Uganda Law Society and the East Africa Law Society."]),
    dict(slug="david-israel-kisaakye", name="David Israel Kisaakye", role="Partner",
         focus="Intellectual property, employment, family & estates",
         phone="+256 751 644 808", email="kisaakye@hladvocates.com",
         bio=["David Israel Kisaakye is a seasoned Partner at Heartland Advocates, bringing deep expertise and strategic insight across several key areas of law.",
              "With a diverse and well-rounded legal practice spanning Family Law, particularly adoptions and estates, Construction Law, Land Law, and NGO Compliance, he provides strategic and practical legal support to individuals, businesses, and non-profit organisations, combining technical legal acumen with a deep understanding of client needs.",
              "He has successfully represented clients in complex adoption processes, probate and succession matters, construction-related disputes, land transactions, and compliance frameworks for non-governmental organisations operating both locally and internationally.",
              "Beyond his core legal practice, David is a member of the Institute of Certified Public Accountants of Uganda (ICPAU) and is currently pursuing the Certified Tax Advisory (CTA) qualification, equipping him with advanced insight into tax law, estate planning, and financial compliance. He is also an accredited High Court Mediator, offering effective alternative dispute resolution services to help parties achieve timely and amicable outcomes.",
              "In addition, David has undergone specialised training with CIVIPOL (Community Policing and Prevention of Crime Initiative) in collaboration with the Office of the Director of Public Prosecutions (ODPP) on handling human trafficking cases, strengthening his capacity to support justice and protection for vulnerable individuals.",
              "With a reputation for diligence, integrity, and client-centred advocacy, David continues to contribute meaningfully to legal practice and justice delivery in Uganda."]),
]
# order of the five portraits on the home page matches the redesign mockup
PEOPLE_HOME = ["abraham-mumbere", "martha-uwizeye", "daniel-muwanguzi", "frank-uche", "david-israel-kisaakye"]

TEAM = [  # associates: names as printed on the staff ID cards; the site calls them Associates (the firm's choice)
    dict(slug="lynette", name="Ainembabazi Lynnette", role="Associate"),   # double N (Managing Partner, 2026-12-14); slug and image filenames keep the old spelling
    dict(slug="calvin", name="Kahigi Calvin", role="Associate"),
]
SUPPORT = [  # "Support staff" group on the People page; order and titles set by the Managing Partner (2026-12-14)
    dict(slug="natasha", name="Atukunda Betty Natasha", role="Practice Manager"),
    dict(slug="mary", name="Mbambu Mary", role="Clerk"),
    dict(slug="raymond", name="Raymond Mugabi Mutsinzi", role="Real Estate Management Assistant"),
    dict(slug="loyce", name="Akello Loyce Zoe", role="Office Assistant"),
]

# ------------------------------------------------------------------ insights (articles listed on insights.html)
# Each article is a PDF the firm published (copied unchanged into articles/) with a cover thumbnail in images/insights/.
# Add a new one by dropping its PDF + cover in those folders and adding an entry here; the list is sorted newest first by `iso`.
ARTICLES = [
    dict(slug="elder-law-a-practice-area-critical-now-and-in-future",
         title="Elder Law: A Practice Area Critical Now and in Future",
         kind="Article", date="October 2026", iso="2026-10",
         author="abraham-mumbere", area="elderly-law",
         summary="Uganda’s population aged 60 and above is about two and a half million and is expected to pass six million "
                 "within twenty years. This article argues that elder law, from estate planning and elder care to abuse, "
                 "neglect and financial exploitation, is ready to become a specialist practice in its own right.",
         pdf="articles/elder-law-a-practice-area-critical-now-and-in-future.pdf", pages=7,
         cover="images/insights/elder-law-cover.webp", cover_size=(480, 680)),
]

# ------------------------------------------------------------------ sectors
SECTORS_HOME = ["Agriculture, aquaculture & fisheries", "Energy & environment", "Hospitality", "Technology"]
SECTORS = ["Agriculture, aquaculture & fisheries", "Energy & environment", "Hospitality", "Technology",
           "Financial services", "Infrastructure", "Manufacturing", "Media & telecommunications",
           "Entertainment", "Pharmaceuticals", "Retail", "Transportation"]

# ------------------------------------------------------------------ values (firm profile)
VALUES = [
    ("Excellence", "We are driven by an unwavering pursuit of professional and academic excellence. Our teams consistently exceed expectations through rigorous analysis, creative legal strategies, and sound judgment."),
    ("Integrity", "Integrity is at the heart of everything we do. We uphold the highest ethical standards and foster trust in every relationship, with our clients, courts, regulators, and colleagues."),
    ("Client-centricity", "We take time to understand our clients' industries, ambitions, and challenges. This enables us to offer not only legal advice, but actionable insight and tailored solutions that safeguard and grow their interests."),
    ("Innovation", "We embrace forward-thinking approaches and leverage technology to deliver efficient, effective, and contemporary legal services. We stay ahead of regulatory and sectoral shifts to keep our clients future-ready."),
    ("Collaboration", "Our strength lies in teamwork. We harness the power of interdisciplinary collaboration, both within our firm and with external partners across jurisdictions, to ensure seamless service and consistent excellence."),
    ("Leadership & impact", "We are committed to developing the next generation of legal talent, contributing to public interest law, and shaping policy dialogue across the region. We are not just practitioners, but leaders who contribute meaningfully to the advancement of justice and good governance."),
]
