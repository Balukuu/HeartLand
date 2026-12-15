# -*- coding: utf-8 -*-
"""Site content: practice areas, people, sectors, FAQs.

Sources: the firm profile PDF (areas, sectors, partner bios, contact details) and the
website redesign PDF (copy for the home page, the Banking & finance page, the booking flow).
Practice-area wording beyond Banking & finance is a DRAFT written for this build and should be
reviewed by the firm before launch.
"""

# ------------------------------------------------------------------ categories and services
# SERVICES (2026-12-15, from the Managing Partner): the site calls the old "capabilities" / "practice areas" Services.
# Six categories (Title Case), each with its numbered services in the order the firm gave. A service is one page
# (capabilities/<slug>.html), one tile in the booking flow, and one row on the Services page.
# Category leads: Martha = Corporate & Financial Advisory, Abraham = Dispute Resolution and Tax (and Elderly Law),
# Frank = Energy, Natural Resources & Environment, Daniel = Investment & Real Estate, David = Employment, Family & Estates.
CLUSTERS = [
    dict(slug="corporate-financial-advisory", name="Corporate & Financial Advisory"),
    dict(slug="dispute-resolution", name="Dispute Resolution"),
    dict(slug="energy-natural-resources-environment", name="Energy, Natural Resources & Environment"),
    dict(slug="investment-real-estate", name="Investment & Real Estate"),
    dict(slug="tax", name="Tax"),
    dict(slug="people-private-clients", name="People & Private Clients"),
]

def _a(slug, name, cluster, intro, overview, help_, lead=None, short=None, kw=""):
    return dict(slug=slug, name=name, cluster=cluster, intro=intro, overview=overview,
                help=help_, lead=lead, short=short or intro, kw=kw)

# NOTE: copy for every service except Banking & Finance is a DRAFT written for this build; the firm should review it.
AREAS = [
    # ---- Corporate & Financial Advisory
    _a("banking-finance", "Banking & Finance", "corporate-financial-advisory",
       "Advice on lending, securities, payments and fintech licensing, for lenders, borrowers and payment providers in Uganda.",
       "We act for lenders, borrowers and payment providers on financing, security and regulatory matters in Uganda. Our work runs from facility agreements and security packages to payments arrangements and licensing for fintechs. You can expect clear, practical advice that keeps transactions moving.",
       [("Lending", "Loan and facility agreements for lenders and borrowers."),
        ("Securities", "Taking, registering and enforcing security."),
        ("Payments", "Payment services and mobile money arrangements."),
        ("Fintech licensing", "Licensing and regulatory approvals for fintechs.")],
       lead="martha-uwizeye", short="Lending, securities, payments and fintech licensing.",
       kw="bank loan lending security payments fintech mobile money"),

    _a("corporate-transactions-funding", "Corporate Transactions & Funding Advisory", "corporate-financial-advisory",
       "Advice on structuring deals and raising the funding that businesses need to grow.",
       "We advise companies, founders and investors on the legal side of corporate transactions and the funding behind them. That covers how a business is structured, how capital is raised, and the agreements that bring investors, lenders and partners together. The aim is clear terms, sound structures and deals that close.",
       [("Deal structuring", "Share and asset transactions, joint ventures and restructurings."),
        ("Equity and debt funding", "Raising capital from investors and lenders, and documenting it."),
        ("Shareholder and investor agreements", "Terms that set out rights, governance and exits."),
        ("Corporate governance", "Advice for boards, directors and shareholders on how the company is run.")],
       lead="martha-uwizeye", short="Deal structuring, funding and shareholder arrangements.",
       kw="company corporate transactions funding investment shareholders joint venture capital raise company formation governance contracts"),
    _a("regulatory-compliance", "Regulatory Compliance", "corporate-financial-advisory",
       "Practical compliance frameworks that keep your business on the right side of the regulator.",
       "We help businesses understand the rules that apply to them and build compliance into how they operate. Our advice is practical and proportionate, whether you are entering a regulated sector or tightening existing controls.",
       [("Compliance reviews", "Identifying gaps against the laws and regulations that apply to you."),
        ("Policies and frameworks", "Practical internal policies your team can follow."),
        ("Regulator engagement", "Support when dealing with regulators and authorities."),
        ("Licences and approvals", "Applications and ongoing regulatory requirements.")],
       lead="martha-uwizeye", kw="compliance regulation licence"),

    # ---- Dispute Resolution
    _a("litigation", "Litigation", "dispute-resolution",
       "Representation in the courts when a dispute cannot be settled any other way.",
       "When a dispute has to be decided by a court, we represent clients with a clear strategy and close attention to cost and time. Our approach is to resolve disputes as early as sensibly possible, and to be ready to proceed if that is not achievable.",
       [("Commercial disputes", "Disagreements between businesses and with counterparties."),
        ("Contract claims", "Enforcing and defending contractual rights."),
        ("Debt recovery", "Recovering money that is owed."),
        ("Court applications", "Urgent and interlocutory applications, and appeals.")],
       lead="abraham-mumbere", kw="court lawsuit dispute sue"),

    _a("arbitration", "Arbitration", "dispute-resolution",
       "Acting for clients in arbitral proceedings, from the arbitration clause to the award.",
       "Arbitration lets parties resolve a dispute privately, before a tribunal they have chosen and under rules they have agreed. We act for claimants and respondents in arbitral proceedings, and we advise on drafting arbitration clauses so that a dispute can be resolved efficiently if one arises.",
       [("Arbitration clauses", "Drafting dispute clauses that work when they are needed."),
        ("Starting and responding to claims", "Preparing the notice, the pleadings and the case."),
        ("Hearings", "Presenting your case before the tribunal."),
        ("Awards and enforcement", "Challenging, recognising and enforcing the outcome.")],
       lead="abraham-mumbere", short="Acting in arbitral proceedings.", kw="ADR arbitral tribunal award arbitrator dispute"),
    _a("mediation", "Mediation", "dispute-resolution",
       "A structured, confidential process to reach an agreed outcome and keep relationships intact.",
       "Many disputes are better settled than fought. Mediation brings the parties together with a neutral mediator to find an outcome they can both accept, usually faster and at lower cost than a court case. We represent parties in mediation, and our team includes an accredited High Court mediator.",
       [("Preparing for mediation", "Assessing your position and what a good outcome looks like."),
        ("Representation", "Acting for you in the mediation sessions."),
        ("Settlement agreements", "Recording an agreed outcome so that it holds."),
        ("Court-annexed mediation", "Guiding you through mediation ordered or encouraged by the court.")],
       lead="abraham-mumbere", short="Negotiated outcomes that keep relationships intact.", kw="ADR mediation mediator negotiation settlement"),

    # ---- Energy, Natural Resources & Environment
    _a("climate-change", "Climate Change", "energy-natural-resources-environment",
       "Legal advice on climate regulation, carbon markets and the move to lower-carbon business.",
       "Climate change is reshaping the rules that businesses, investors and public bodies work under. We advise on climate-related regulation and policy, on carbon and sustainability-linked transactions, and on building climate risk into contracts and compliance.",
       [("Climate regulation", "Understanding the laws and policies that apply to your activities."),
        ("Carbon markets", "Advice on carbon credit projects and the agreements around them."),
        ("Climate risk and disclosure", "Managing climate-related legal risk and reporting."),
        ("Sustainable finance", "Green and sustainability-linked funding arrangements.")],
       lead="frank-uche", short="Climate regulation, carbon markets and climate risk.", kw="climate change carbon emissions sustainability green net zero"),
    _a("energy-projects", "Energy Projects", "energy-natural-resources-environment",
       "Legal support across the life of an energy project, from licensing to operation.",
       "We advise developers, investors, lenders and public bodies on energy projects, including power, oil and gas, and renewables. Our work covers project structuring and agreements, licensing and permits, land and community matters, and the regulation that applies once a project is operating.",
       [("Project structuring", "Setting up the project vehicle, ownership and funding arrangements."),
        ("Project agreements", "Power purchase, supply, construction and operating agreements."),
        ("Licences and permits", "Applications and approvals from the relevant authorities."),
        ("Investment and regulation", "Navigating the rules that shape energy investment.")],
       lead="frank-uche", short="Licensing, project agreements and investment in energy.", kw="energy oil gas power renewable solar hydro project electricity"),
    _a("environmental-impact-regulatory-advisory", "Environmental Impact Regulatory Advisory", "energy-natural-resources-environment",
       "Advice on environmental impact assessments, approvals and compliance with environmental law.",
       "Projects that affect land, water or communities have to meet environmental requirements before they start and while they run. We advise on environmental and social impact assessments, approvals from regulators and ongoing compliance, so that projects are authorised and stay that way.",
       [("Impact assessments", "Advice on environmental and social impact assessment requirements."),
        ("Approvals and permits", "Applications to regulators such as the National Environment Management Authority."),
        ("Compliance and audits", "Meeting conditions and reviewing your environmental position."),
        ("Enforcement and response", "Acting when a regulator raises an issue or a project is challenged.")],
       lead="frank-uche", short="Impact assessments, approvals and environmental compliance.", kw="environment EIA ESIA NEMA impact assessment permit pollution waste"),
    _a("mining-minerals", "Mining & Minerals", "energy-natural-resources-environment",
       "Legal support for exploration, licensing and mining operations.",
       "We advise investors, operators and service providers in the mining and minerals sector. That includes obtaining and transferring mineral rights, structuring investments and joint ventures, and meeting the licensing, environmental and community requirements that come with them.",
       [("Mineral rights and licences", "Exploration and mining licences and their conditions."),
        ("Investment and joint ventures", "Structuring and documenting mining investments."),
        ("Regulatory compliance", "Meeting licensing, royalty and reporting requirements."),
        ("Community and land matters", "Access, compensation and relationships with host communities.")],
       lead="frank-uche", short="Mineral rights, licensing and mining investments.", kw="mining minerals gold exploration licence quarry"),

    # ---- Investment & Real Estate
    _a("acquisitions-disposals-conveyancing", "Acquisitions, Disposals and Conveyancing", "investment-real-estate",
       "Buying and selling businesses and property, from due diligence to completion.",
       "We act for buyers, sellers and investors on acquisitions and disposals of businesses and property. The work includes due diligence, structuring and negotiating the deal, and the conveyancing needed to transfer land and property rights properly.",
       [("Due diligence", "Reviewing the business or property, its documents and its risks."),
        ("Deal structuring", "Share and asset deals, joint ventures and investments."),
        ("Sale and purchase agreements", "Negotiating and drafting the agreements that close the deal."),
        ("Conveyancing and completion", "Title checks, transfers, registration and completion.")],
       lead="daniel-muwanguzi", short="Buying and selling businesses and property.",
       kw="M&A merger acquisition disposal conveyancing land title transfer sale purchase investment"),
    _a("property-finance-security", "Property Finance and Security", "investment-real-estate",
       "Financing property, and the mortgages and security that support it.",
       "Property is often the security behind a loan, and a poorly documented mortgage can fail when it is needed. We act for lenders and borrowers on property-backed financing, from the loan terms to taking, registering and enforcing security over land.",
       [("Property-backed loans", "Facility agreements for lenders and borrowers."),
        ("Mortgages and security", "Creating and registering security over land and property."),
        ("Development finance", "Funding arrangements for property developments."),
        ("Enforcement", "Acting for lenders or borrowers when repayment is in dispute.")],
       lead="daniel-muwanguzi", short="Property-backed lending, mortgages and security.", kw="mortgage land title loan security collateral property finance real estate"),
    _a("construction-site-development", "Construction and Site Development", "investment-real-estate",
       "Contracts, land and approvals for construction projects, from site acquisition to handover.",
       "We advise owners, contractors and developers on the legal side of building projects. That means securing the site, getting the contract and approvals right at the start, and managing the project documents through to handover.",
       [("Construction contracts", "Drafting and reviewing project agreements."),
        ("Land and site matters", "Title, permits and the arrangements around a site."),
        ("Planning and approvals", "Development permissions and regulatory consents."),
        ("Project documents", "Subcontracts, appointments and handover.")],
       lead="daniel-muwanguzi", short="Contracts, site and approvals for building projects.", kw="building contractor project land development site real estate property"),
    _a("construction-disputes-resolution", "Construction Disputes Resolution", "investment-real-estate",
       "Resolving delay, payment and defect disputes on construction projects.",
       "When a project runs late, costs more or is not built as agreed, disputes follow. We act for owners, contractors and subcontractors in construction disputes, aiming to resolve them early and being ready to go to adjudication, arbitration or court when needed.",
       [("Delay and variation claims", "Time, cost and scope disputes as the work progresses."),
        ("Payment disputes", "Recovering and defending payment claims."),
        ("Defects and warranties", "Disputes about the quality of completed work."),
        ("Dispute resolution", "Negotiation, mediation, arbitration or litigation, as the matter requires.")],
       lead="daniel-muwanguzi", short="Delay, payment and defect disputes.", kw="construction claims delay payment defects contractor dispute adjudication arbitration"),
    _a("leasing-agreements", "Leasing Agreements", "investment-real-estate",
       "Commercial and residential leases that protect landlords and tenants.",
       "A lease sets the terms of a property relationship that can last for years. We draft, negotiate and review leases for landlords and tenants, and advise on renewals, rent and disputes, so that both sides understand their rights and obligations.",
       [("Drafting leases", "Commercial, residential and long-term lease agreements."),
        ("Reviewing and negotiating", "Checking terms before you sign and negotiating changes."),
        ("Renewals and termination", "Extending, ending or assigning a lease."),
        ("Landlord and tenant disputes", "Rent arrears, evictions and breaches of the lease.")],
       lead="daniel-muwanguzi", short="Drafting and negotiating leases for landlords and tenants.", kw="lease tenancy landlord tenant rent property rental"),

    # ---- Tax
    _a("tax-compliance", "Tax Compliance", "tax",
       "Meeting your tax obligations and keeping your filings in order.",
       "We help businesses and individuals understand what tax they owe and meet their filing and reporting obligations. Our advice is practical: registration, returns, record-keeping and dealing with the tax authority, so that compliance is routine and penalties are avoided.",
       [("Registration and returns", "Registering for taxes and filing on time."),
        ("Tax health checks", "Reviewing your position and fixing gaps before they become disputes."),
        ("Planning within the law", "Understanding the tax effect of how you operate and transact."),
        ("Dealing with the authority", "Correspondence, audits and queries from the Uganda Revenue Authority.")],
       lead="abraham-mumbere", short="Registration, returns and tax obligations.", kw="tax filing returns URA VAT PAYE income tax compliance taxation revenue"),
    _a("tax-disputes-resolution", "Tax Disputes Resolution", "tax",
       "Challenging and resolving disputes with the tax authority.",
       "When an assessment or decision looks wrong, there are strict steps and time limits for challenging it. We represent businesses and individuals in tax disputes, from objections to the Uganda Revenue Authority through to the Tax Appeals Tribunal and the courts.",
       [("Objections", "Challenging assessments and decisions within the time allowed."),
        ("Tax Appeals Tribunal", "Representation in appeals against decisions."),
        ("Court proceedings", "Taking a tax dispute further when needed."),
        ("Settlement", "Negotiating an outcome with the authority.")],
       lead="abraham-mumbere", short="Objections, appeals and tax litigation.", kw="tax dispute appeal tribunal URA assessment objection"),
    _a("tax-due-diligence", "Tax Due Diligence", "tax",
       "Reviewing the tax position of a business before you buy, invest or lend.",
       "Unrecorded tax liabilities can change the value of a deal. We review the tax history and compliance of target businesses, identify exposure, and advise on how to deal with it in the price, warranties and structure of the transaction.",
       [("Tax review", "Checking filings, payments and positions taken."),
        ("Exposure and risk", "Identifying liabilities and how large they might be."),
        ("Deal protection", "Warranties, indemnities and price adjustments."),
        ("Post-deal clean-up", "Putting right any issues found after completion.")],
       lead="abraham-mumbere", short="Tax review for deals, investments and lending.", kw="due diligence tax review acquisition investment"),

    # ---- People & Private Clients (unchanged by the 2026-12-15 lists, apart from Title Case names)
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

    _a("family-estates", "Family & Estates", "people-private-clients",
       "Adoptions, probate and succession, handled with care.",
       "Family matters are personal, so we handle them with care and clarity. Our work includes adoptions, probate and succession, and planning for the future, with practical guidance at each stage.",
       [("Adoption", "Guiding families through the adoption process."),
        ("Probate and succession", "Administering estates and resolving succession matters."),
        ("Estate planning", "Wills and planning for the people you leave behind."),
        ("Family disputes", "Constructive resolution of family disagreements.")],
       lead="david-israel-kisaakye", short="Adoption, probate, succession and family matters.", kw="family law adoption wills probate succession divorce custody"),

    _a("elderly-law", "Elderly Law", "people-private-clients",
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

# PARKED: services that were on the site before 2026-12-15 but are not in the Managing Partner's lists. Not built, not listed,
# not bookable. To bring one back, move it into AREAS above and give it a cluster slug from CLUSTERS.
PARKED_AREAS = [
    _a("intellectual-property", "Intellectual property", None,
       "Protecting and commercialising the brands, creations and know-how your business depends on.",
       "We help individuals and businesses protect what they create and make it work commercially. That includes brands, original works and the agreements that let others use them on the right terms.",
       [("Trademarks", "Protecting names, logos and brands."),
        ("Copyright", "Original works, content and creative output."),
        ("Licensing and assignment", "Agreements that let others use your rights, on your terms."),
        ("Enforcement", "Acting when your rights are copied or misused.")],
       lead="david-israel-kisaakye", short="Protecting brands, creations and know-how.", kw="IP trademark copyright patent"),
    _a("cyber-law-ai", "Cyber law & AI", None,
       "Legal guidance on data, digital products and the responsible use of AI.",
       "Technology moves faster than the law, so we help businesses use data and AI with clarity about their obligations. Our advice is aimed at organisations building, buying or relying on digital tools.",
       [("Data protection", "Handling personal data lawfully and responsibly."),
        ("Technology contracts", "Software, platform and service agreements."),
        ("AI governance", "Policies and risk management for AI use."),
        ("Cyber incidents", "Legal steps when something goes wrong.")],
       kw="technology data privacy artificial intelligence cybersecurity"),
    _a("personal-injury", "Personal injury", None,
       "Support for people who have been injured through someone else's negligence.",
       "If you have been injured because of someone else's fault, we can help you understand your options and pursue the compensation you may be entitled to. We handle these matters with sensitivity as well as rigour.",
       [("Accident claims", "Claims arising from road and other accidents."),
        ("Compensation", "Assessing and pursuing the losses you have suffered."),
        ("Insurance matters", "Dealing with insurers on your behalf."),
        ("Settlement", "Negotiating a fair outcome, or taking the claim to court.")],
       lead="abraham-mumbere", kw="injury accident compensation negligence"),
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
         focus="Corporate & financial advisory",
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
         focus="Energy, natural resources & environment",
         phone="+256 701 789 113", email="uche@hladvocates.com",
         bio=["Frank Ogwang Uche is a diligent and industrious legal professional. He provides counsel to our clients on various legal domains, including corporate and commercial law, investment law, company law, energy, natural resources, environmental law, regulation, and compliance.",
              "He is dual-trained in Uganda and South Africa and holds an LLM in Energy and Environmental Law from the University of Cape Town. Furthermore, he has extensive experience supporting non-governmental organisations, small businesses, start-ups, and investors across Uganda, East Africa, and Southern Africa. His practice integrates legal expertise with a strong dedication to business sustainability and development.",
              "He is an advocate of the High Court of Uganda and an active member of both the Uganda Law Society and the East Africa Law Society."]),
    dict(slug="david-israel-kisaakye", name="David Israel Kisaakye", role="Partner",
         focus="Employment, family & estates",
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
