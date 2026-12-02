"""Write engine/data/<slug>.json for batch 9 of preview leads (2 Dec 2026).

10 new leads from the scheduled evening run (fired 2 Dec, 00:47 UTC).
Every fact comes from the business's own Which? Trusted Traders page or its own website.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1693985120993-e9b203ce7631": ("Andrew Itaga", "and73w"),
    "1562259949-e8e7689d7828": ("Theme Photos", "themephotos"),
    "1789841417999-67a24a247c90": ("Barney Goodman", "bgoodpic"),
    "1652829069862-87874e119527": ("Callum Hill", "inkyhills"),
    "1650551182991-b07558247564": ("Immo Wegmann", "tinkerman"),
    "1669725341213-7379ff6c90d5": ("e24", "e_heizung_24"),
    "1759772238012-9d5ad59ae637": ("Illia Horokhovsky", "fili_ja"),
    "1676210134188-4c05dd172f89": ("Timur Shakerzianov", "shaker_jpg"),
    "1639751898256-e80ef909ea8d": ("Lotus Design N Print", "lotusdnp"),
    "1618840626133-54463084a141": ("Peter Herrmann", "tama66"),
    "1762341123870-d706f257a12e": ("Zulfugar Karimov", "zulfugarkarimov"),
    "1638799869566-b17fa794c4de": ("Lotus Design N Print", "lotusdnp"),
    "1676210134190-3f2c0d5cf58d": ("Timur Shakerzianov", "shaker_jpg"),
    "1692052626528-cb97a934a63b": ("Evnex Ltd", "evnex"),
    "1754322449185-31f56117ed87": ("Zack Masters", "masters25"),
    "1657730391002-bf55ff069a80": ("Thomas Kinto", "thomaskinto"),
    "1683115099860-5379ac101bce": ("Ryno Marais", "ryno_marais"),
    "1701421047804-956d0988a237": ("Tile Merchant Ireland", "tilemerchant"),
    "1683115099191-51e617fc5ff1": ("Ryno Marais", "ryno_marais"),
}
UTM = "?utm_source=simonrobert_web_design&utm_medium=referral"


def credits(ids):
    seen = []
    for i in ids:
        p = PH[i]
        if p not in seen:
            seen.append(p)
    links = [f'<a href="https://unsplash.com/@{u}{UTM}">{n}</a>' for n, u in seen]
    names = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]
    return f'Stock photos for this preview by {names} on <a href="https://unsplash.com/{UTM}">Unsplash</a>'


def svc(title, text, icon, img=None, alt="", tag=None):
    s = {"title": title, "text": text, "icon": icon}
    if img:
        s["image"] = U.format(img, 1400)
        s["image_alt"] = alt
    if tag:
        s["tag"] = tag
    return s


def rev(text, where, who=None):
    return {"text": text, "who": who or f"Customer in {where}", "label": "Which? review"}


STEPS = [
    {"title": "Get in touch", "text": "Call, or send the quote form with a few details. Photos help."},
    {"title": "We take a look", "text": "We talk it through, look at the job and give you a clear quote."},
    {"title": "Job done properly", "text": "The work is done with care and the site left clean and tidy."},
]
REV_INTRO = "Real reviews from customers on Which? Trusted Traders."


def lead(slug, accent, biz, seo, hero, pills, marquee, services, reviews, jobs, faqs, cta, areas, photos, free_quotes=False):
    hero_img, hero_alt = hero.pop("img")
    d = {
        "slug": slug,
        "mode": "preview",
        "accent": accent,
        "business": biz,
        "seo": seo,
        "hero": {**hero, "image": U.format(hero_img, 2000), "image_alt": hero_alt},
        "pills": pills,
        "marquee": marquee,
        "services": services,
        "work": {"enabled": False},
        "steps": STEPS,
        "reviews": {"heading": ["What customers", "say about us."], "intro": REV_INTRO, "items": reviews},
        "quote": {"intro": "Three quick steps and we’ll get back to you.", "jobs": jobs},
        "faqs": faqs,
        "cta": {"heading": cta},
        "areas": areas,
        "credits": credits([hero_img] + photos),
    }
    if free_quotes:
        d["free_quotes"] = True
    (DATA / f"{slug}.json").write_text(json.dumps(d, indent=2, ensure_ascii=False))
    return slug


WHICH_FAQ = lambda name: {"q": "Can I read more reviews?", "a": f"Yes. {name} is a Which? Trusted Trader, and you can read all our customer reviews on our Which? page."}
QUOTE_FAQ = lambda phone: {"q": "How do I get a quote?", "a": f"Use the quote form on this page or call {phone}. A few photos of the job help us give you an accurate price."}


made = []

# 1. Artful Painters Limited (Sutton, Surrey) -------------------------------------
made.append(lead(
    "artful-painters", "#7A3E6B",
    {"name": "Artful Painters", "short": "Artful", "sub": "Painters", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Sutton", "county": "Surrey",
     "phone": "07958 088677", "phone_tel": "07958088677", "email": "mark@artfulpainters.co.uk",
     "hours": "", "company_line": "Artful Painters Limited · Company no. 06590078"},
    {"title": "Artful Painters – Painters & Decorators in Sutton, Surrey",
     "description": "A family run painting and decorating business established in 1998, working across Sutton, Banstead, Cheam, Wallington, Worcester Park, Wimbledon and beyond."},
    {"eyebrow": "Sutton · Surrey", "h1": "Family run decorators", "h1_accent": "since 1998.",
     "lead": "Established in 1998, Artful Painters is a family run business that aims to always provide a professional, reliable, trustworthy, quality service with work completed to the highest standard.",
     "img": ("1693985120993-e9b203ce7631", "Painter using a roller on a wall")},
    ["Which? Trusted Trader", "Established in 1998", "Family run", "Network of skilled tradesmen"],
    ["Painting", "Decorating", "Wallpapering", "Woodwork", "Whole house refurbishments", "Home improvements"],
    {"eyebrow": "What we do", "heading": ["Decorating done", "to a high standard."],
     "intro": "From one room to a full refurbishment, with a network of highly skilled and reputable tradesmen we can call on.",
     "items": [
         svc("Painting & decorating", "Walls, ceilings and woodwork, from a single room to a whole house.", "brush", "1562259949-e8e7689d7828", "Paint roller applying blue paint to a white wall"),
         svc("Wallpapering", "Wallpaper hanging as part of your decorating job.", "board"),
         svc("Refurbishments", "Through our network of highly skilled and reputable tradesmen we can help with all your home improvement needs.", "house"),
         svc("Local to you", "Sutton, Banstead, Cheam, Wallington, Worcester Park, Wimbledon and beyond.", "check"),
     ]},
    [rev("This is the 4th time we’ve used Artful Painters and we unreservedly recommend them. … Mark is excellent at communicating progress, sorting the various trades out and making sure everything is considered. All of his team are friendly, considerate and keep the site as clean as possible.", "Greater London"),
     rev("Preparing and decorating stairwell across three floors of Edwardian house, including shoring up stairs, significant repairs to plasterwork and ceiling, wallpapering and lots of gloss work … their work is superb. Extensive preparation and skilled finishing. No corners cut, more filling where necessary, more coats where needed, all the right products.", "Greater London", "Daniel in Greater London"),
     rev("Mark and his team did an amazing job. Very professional outfit who get the job done fast and to the highest quality.", "Greater London")],
    [["One room", "brush"], ["Whole house", "house"], ["Wallpapering", "board"], ["Refurbishment", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Artful Painters"),
     {"q": "How long have you been going?", "a": "Artful Painters was established in 1998 and is still a family run business."},
     {"q": "Which areas do you cover?", "a": "We started in Sutton, Banstead, Cheam, Wallington, Worcester Park and Wimbledon, and now also work in Purley, Caterham, Cobham, Kingston, New Malden, Kingswood, Epsom, Ashtead, Reigate and beyond."},
     {"q": "Can you help with more than decorating?", "a": "Yes. We have a network of highly skilled and reputable tradesmen that we can call on to satisfy all your home improvement needs."},
     QUOTE_FAQ("07958 088677")],
    "Planning some decorating?",
    ["Sutton", "Banstead", "Cheam", "Wallington", "Worcester Park", "Wimbledon", "Epsom", "Reigate"],
    ["1562259949-e8e7689d7828"],
))

# 2. Pass And Totterdell Limited (Yate, Bristol) ----------------------------------
made.append(lead(
    "pass-and-totterdell", "#1F5FA8",
    {"name": "Pass & Totterdell", "short": "Pass & Totterdell", "sub": "Plumbing, Heating & Gas", "logo_icon": "flame",
     "trade": "Plumbing & heating engineers", "town": "Yate", "county": "South Gloucestershire",
     "phone": "01454 800114", "phone_tel": "01454800114", "email": "info@patplumbing.co.uk",
     "hours": "", "company_line": "Pass And Totterdell Limited · Company no. 08434536"},
    {"title": "Pass & Totterdell – Plumbing, Heating & Gas Services in Yate, Bristol",
     "description": "Gas Safe, OFTEC and REFCOM registered plumbing, heating, gas and air conditioning engineers in Yate, working throughout Bristol, South Gloucestershire and the surrounding areas."},
    {"eyebrow": "Yate · Bristol · South Gloucestershire", "h1": "No job too large", "h1_accent": "or too small.",
     "lead": "We cover everything from a dripping tap to full central heating system installations, for domestic and business customers throughout Bristol, South Gloucestershire and the surrounding areas.",
     "img": ("1650551182991-b07558247564", "Pipes and valves on a heating system")},
    ["Which? Trusted Trader", "Gas Safe registered", "OFTEC registered", "Free quotations"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Power flushing", "Bathrooms", "Landlords gas safety", "Air conditioning", "Natural gas", "LPG", "Oil", "Unvented cylinders"],
    {"eyebrow": "What we do", "heading": ["Plumbing, heating, gas", "and air conditioning."],
     "intro": "Being Gas Safe and OFTEC registered, we can work on all natural gas, LPG and oil appliances.",
     "items": [
         svc("Boilers", "Boiler installation, servicing and repair for natural gas, LPG and oil.", "flame"),
         svc("Central heating", "Central heating installations, radiators, power flushing and upgrades.", "house", "1669725341213-7379ff6c90d5", "White radiator under a window"),
         svc("Bathrooms", "Bathroom installations and refurbishments.", "drop"),
         svc("Air conditioning", "We are REFCOM registered for air conditioning work.", "sparkle", "1759772238012-9d5ad59ae637", "Air conditioning unit on a wall"),
         svc("Landlords", "Landlords gas safety inspections and servicing.", "shield"),
         svc("Plumbing", "Emergency plumbing, unvented cylinders and water softeners.", "wrench"),
     ]},
    [rev("We met Geoff initially, who came to give a quote; he seemed more knowledgeable than other people who quoted and highlighted things others hadn't picked up on. … we couldn't ask for a better service from Geoff & Mark and their whole team who delivered a first-class service.", "South Gloucestershire"),
     rev("We received excellent service from requesting a quote for a replacement boiler in our 3-storey house, to the job being completed! … Even the brickwork to block the previous vent outlet was chosen to match almost exactly, such was the attention to detail. Based on this, I wouldn’t hesitate to recommend Pass and Totterdell.", "Bristol City"),
     rev("I've been so impressed by this company. From initial viewing and quote to complete transformation of shower room everything was done efficiently and well. Nothing was too much trouble and I was always kept informed too. I am delighted with my new shower room. Thank you Pass & Totterdell.", "South Gloucestershire")],
    [["Boiler", "flame"], ["Central heating", "house"], ["Bathroom", "drop"], ["Air conditioning", "sparkle"], ["Gas safety check", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("Pass & Totterdell"),
     {"q": "Which fuels do you work with?", "a": "Being Gas Safe Registered and OFTEC registered we can work on all Natural Gas, LPG and Oil appliances."},
     {"q": "Do you install air conditioning?", "a": "Yes. We are also REFCOM registered for Air Conditioning work."},
     {"q": "Which areas do you cover?", "a": "We work throughout Bristol, South Gloucestershire and the surrounding areas, covering all of GL, BS and further."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01454 800114 for a free quotation."}],
    "Need a plumber or heating engineer?",
    ["Yate", "Bristol", "Thornbury", "Wotton Under Edge", "Almondsbury", "Portishead", "Dursley", "Clevedon", "Weston Super Mare", "Stroud"],
    ["1669725341213-7379ff6c90d5", "1759772238012-9d5ad59ae637"],
    free_quotes=True,
))

# 3. Vears Decorating Ltd (Bristol) -----------------------------------------------
made.append(lead(
    "vears-decorating", "#2F6B5E",
    {"name": "Vears Decorating", "short": "Vears", "sub": "Decorating", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Bristol", "county": "Avon",
     "phone": "07770 636395", "phone_tel": "07770636395", "email": "decorating@vears.co.uk",
     "hours": "", "company_line": "Vears Decorating Ltd · Company no. 04946263"},
    {"title": "Vears Decorating – Painters & Decorators in Bristol",
     "description": "Established in 1993. Interior and exterior decorating of all types and styles of properties, from one room to entire properties, wallpaper hanging and commercial work."},
    {"eyebrow": "Bristol · Since 1993", "h1": "Decorating every type", "h1_accent": "of property.",
     "lead": "Vears Decorating Limited was established in 1993 and since then has gained extensive experience with decorating all types and styles of properties, external and internal.",
     "img": ("1789841417999-67a24a247c90", "Person painting a pale wall with a roller")},
    ["Which? Trusted Trader", "Established in 1993", "Interior & exterior", "Commercial work too"],
    ["Interior decorating", "Exterior decorating", "Wallpaper", "Muraspec wall coverings", "Eco friendly paints", "Period properties", "Barn conversions", "Commercial work"],
    {"eyebrow": "What we do", "heading": ["One room or", "the whole property."],
     "intro": "We can carry out decoration of one room or entire properties, inside and out.",
     "items": [
         svc("Interior decorating", "Decoration of one room or entire properties.", "brush", "1652829069862-87874e119527", "Paint roller close-up"),
         svc("Exterior decorating", "External decoration of all types and styles of properties.", "house"),
         svc("Wallpaper", "Our staff are fully trained to hang all types of wallpaper, with extensive experience in hanging Muraspec wall coverings.", "board"),
         svc("Your choice of paint", "Eco friendly and organic paints as well as the more conventional oil based paints.", "leaf"),
         svc("Commercial", "We also carry out works for the commercial sector, both external and internal.", "shield"),
     ]},
    [rev("Richard painted the woodwork, walls and ceilings in every room. … I am very impressed with the quality of workmanship. The house is now decorated to a very high standard. He cleaned up completely after the work was completed. I would have no hesitation in recommending Vears Decorating.", "Bristol City"),
     rev("First time using a professional decorator and amazed by the difference compared to DIY. Rich is a pleasure to deal with - friendly, reliable, knowledgeable and very professional. … The attention to detail and quality of finish has been of the highest standard.", "North Somerset"),
     rev("Richard and his team fully decorated our two bedroom property before we moved in. He was very helpful when it came to suggesting finishes on the colours that we had chosen. The job was completed on time and we are delighted with the final result. I would definitely use Vears again and recommend them highly.", "Bristol City")],
    [["One room", "brush"], ["Whole house", "house"], ["Exterior", "sparkle"], ["Wallpaper", "board"], ["Commercial", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("Vears Decorating"),
     {"q": "How long have you been decorating?", "a": "Vears Decorating Limited was established in 1993."},
     {"q": "Do you hang wallpaper?", "a": "Yes. Our staff are fully trained to hang all types of wallpaper, and we have extensive experience in hanging Muraspec wall coverings."},
     {"q": "Can you use eco friendly paints?", "a": "Yes. We have the knowledge and experience required to use eco friendly and organic paints as well as the more conventional oil based paints."},
     QUOTE_FAQ("07770 636395")],
    "Planning some decorating?",
    ["Bristol", "Surrounding areas"],
    ["1652829069862-87874e119527"],
))

# 4. P R C Electrical Services Limited (Waterlooville) ----------------------------
made.append(lead(
    "prc-electrical", "#0E7C86",
    {"name": "PRC Electrical Services", "short": "PRC", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Waterlooville", "county": "Hampshire",
     "phone": "07795 410141", "phone_tel": "07795410141", "email": "paulprcelectrical@hotmail.co.uk",
     "hours": "", "company_line": "P R C Electrical Services Limited · Company no. 06277685"},
    {"title": "PRC Electrical Services – Electricians in Waterlooville, Hampshire",
     "description": "A small family run electrical business founded in 2004. NAPIT registered and Trading Standards Approved. Testing and inspection, rewiring, fuse boards, EV charging points, solar PV and battery storage."},
    {"eyebrow": "Waterlooville · Hampshire", "h1": "A small family run", "h1_accent": "electrical business.",
     "lead": "Founded in 2004, we are Full Scope Part P, 18th edition and City & Guilds qualified, registered with NAPIT, and cover all aspects of repair, maintenance and installation.",
     "img": ("1692052626528-cb97a934a63b", "Electric car plugged into a charger")},
    ["Which? Trusted Trader", "NAPIT registered", "Trading Standards Approved", "Founded in 2004"],
    ["Testing & inspection", "Landlord reports", "PAT testing", "Fire alarm testing", "Emergency lighting testing", "Rewiring", "Fuse boards", "Single & 3 phase", "EV charging points", "Solar PV", "Battery storage"],
    {"eyebrow": "What we do", "heading": ["Repair, maintenance", "and installation."],
     "intro": "Domestic, commercial and industrial electrical works. We never leave a site untidy.",
     "items": [
         svc("Testing & inspection", "Condition reports on the electrics in your property, landlord reports, and PAT testing for landlords and estate/letting agencies.", "check"),
         svc("EV charging points", "Electric vehicle charging point installation.", "car"),
         svc("Solar PV & batteries", "Solar PV installation and battery storage installation.", "sparkle"),
         svc("Rewiring & fuse boards", "Rewiring, fuse boards and electrical installations.", "bolt"),
         svc("Commercial & industrial", "Single phase and 3 phase installations, plus fire alarm and emergency lighting testing.", "board"),
         svc("Repairs & emergencies", "Electrical repairs and electrical emergency services.", "wrench"),
     ]},
    [rev("Paul is absolutely incredible. He is professional, knowledgeable and trustworthy. His work is first class! Paul goes the extra mile and makes sure you feel satisfied. With Paul you are in safe hands.", "West Sussex"),
     rev("Paul recently fitted an Alpha 10kw battery storage system consisting of 2 Alpha Smile B3 plus 5kw batteries. He also installed a Zappi smart car charger and an Eddi power diverter for our hot water system. He was extremely polite, efficient, knowledgeable and helpful throughout. … I cannot recommend him highly enough. Thank you Paul!", "West Sussex"),
     rev("Exceptional customer service, professionalism and attention to detail. Nothing was too much trouble - a perfect installation. I would not hesitate to recommend PRC Electrical Services for this type of work or any other for that matter.", "Hampshire")],
    [["EV charger", "car"], ["Solar or battery", "sparkle"], ["Testing or EICR", "check"], ["Rewire or fuse board", "bolt"], ["Repair", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("PRC Electrical Services"),
     {"q": "Are you qualified and registered?", "a": "Yes. We are Full Scope Part P, 18th edition and City & Guilds qualified, registered with electrical organisation NAPIT. We are also Trading Standards Approved."},
     {"q": "Do you install EV chargers and batteries?", "a": "Yes. We install EV electric vehicle charging points, solar PV and battery storage."},
     {"q": "Do you work for landlords?", "a": "Yes. We do all testing, including landlord reports and PAT testing for landlords and estate/letting agencies."},
     QUOTE_FAQ("07795 410141")],
    "Need an electrician?",
    ["Waterlooville", "Hampshire"],
    [],
))

# 5. Carringtons Tree Surgery Limited (Benfleet, Essex) ---------------------------
made.append(lead(
    "carringtons-tree-surgery", "#3E6B2F",
    {"name": "Carringtons Tree Surgery", "short": "Carringtons", "sub": "Tree Surgery", "logo_icon": "leaf",
     "trade": "Tree surgeons", "town": "Benfleet", "county": "Essex",
     "phone": "01268 565030", "phone_tel": "01268565030", "email": "nigelstrees@aol.com",
     "hours": "", "company_line": "Carringtons Tree Surgery Limited · Company no. 13955157"},
    {"title": "Carringtons Tree Surgery – Tree Surgeons in Benfleet, Essex",
     "description": "Tree surgery for homeowners and commercial clients throughout Essex since 2003. Work to BS3998:2010, qualified workforce, £5m public liability. Crown reductions, pollarding, stump grinding and more."},
    {"eyebrow": "Benfleet · Essex", "h1": "Tree surgery in Essex", "h1_accent": "since 2003.",
     "lead": "Carrington’s Tree Surgery Ltd have successfully undertaken all aspects of tree surgery operations for both the homeowner & for commercial clients throughout Essex.",
     "img": ("1754322449185-31f56117ed87", "Tree surgeon cutting a branch high in a tree")},
    ["Which? Trusted Trader", "Since 2003", "Work to BS3998:2010", "£5m public liability"],
    ["Crown reduction", "Crown lifting", "Pollarding", "Stump grinding", "Tree removal", "Tree planting", "Tree reports", "Tree preservation orders", "Hedge trimming", "Shrub pruning", "Garden clearance"],
    {"eyebrow": "What we do", "heading": ["The tree's health", "comes first."],
     "intro": "All pruning or limb removal is carried out with the well-being of the tree of paramount importance.",
     "items": [
         svc("Crown reduction & lifting", "Reducing, lifting or reshaping the crown of a tree, always back to growing points or branch junctions.", "leaf", "1657730391002-bf55ff069a80", "Tree surgeon climbing a tree with ropes"),
         svc("Tree removal", "From removing a single limb to dismantling trees over greenhouses, sheds and other awkward spots.", "scissors"),
         svc("Pollarding & thinning", "Pollarding and tree thinning, for example when a tree has outgrown the space it was planted in.", "sparkle"),
         svc("Stump grinding", "Stump grinding once a tree has been taken down.", "wrench"),
         svc("Tree reports & TPOs", "Tree reports, tree preservation orders, and advice on pests & diseases.", "check"),
         svc("Hedges & shrubs", "Hedge trimming, hedgerows, shrub pruning and garden clearance.", "house"),
     ]},
    [rev("Nigel and his team came bang on time, all polite and professional. They cut back a 25 foot overgrown tree and left it with a nice shape. … They took pride in leaving the garden looking spotless, no mess to be seen, and regularly checked with me that I was happy.", "Essex"),
     rev("During the initial consultation, Nigel’s expertise and friendly approach gave us complete confidence in choosing them. On the day, the team arrived on time, carried out the work professionally, and left our garden spotless, which we greatly appreciated.", "Southend-on-Sea"),
     rev("Nigel and team reduced height and tidied a range of deciduous and evergreen trees in my garden. Advice was given on what was best to do and when to undertake with weather and wildlife considerations. The work was completed to a very high standard and all areas tidied on completion.", "Essex")],
    [["Crown reduction", "leaf"], ["Tree removal", "scissors"], ["Stump grinding", "wrench"], ["Hedges", "sparkle"], ["Tree report", "check"], ["Something else", "other"]],
    [WHICH_FAQ("Carringtons Tree Surgery"),
     {"q": "Are you insured?", "a": "Yes. We carry £5m Public Liability and £10m Employers Liability, and Carringtons are a registered green waste carrier."},
     {"q": "What standards do you work to?", "a": "Carrington's ensure working standards adhere to BS3998:2010 Recommendations for Tree Work. Risk assessments are carried out at the initial meeting & repeated on the day the work is undertaken."},
     {"q": "What happens at the first visit?", "a": "You can arrange a free consultation. The initial visit is followed by a written specification and costing for the work to be carried out."},
     QUOTE_FAQ("01268 565030")],
    "Need a tree surgeon?",
    ["Benfleet", "Essex"],
    ["1657730391002-bf55ff069a80"],
))

# 6. DRH Plumbing & Heating Limited (Bristol) -------------------------------------
made.append(lead(
    "drh-plumbing", "#C2462E",
    {"name": "DRH Plumbing & Heating", "short": "DRH", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Plumbing & heating engineers", "town": "Bristol", "county": "Avon",
     "phone": "07921 858277", "phone_tel": "07921858277", "email": "drhplumbing@icloud.com",
     "hours": "", "company_line": "DRH Plumbing & Heating Limited · Company no. 06391340"},
    {"title": "DRH Plumbing & Heating – Local Plumber & Heating Engineer in Bristol",
     "description": "Dave and the DRH team: reliable plumbing and heating for Bristol homes. Boiler servicing, repairs and installations, landlord certificates, radiators, and bathroom and kitchen plumbing."},
    {"eyebrow": "Bristol", "h1": "Your trusted local", "h1_accent": "plumber in Bristol.",
     "lead": "We keep homes warm, safe, and running smoothly with reliable plumbing and heating services delivered by a friendly local expert.",
     "img": ("1676210134188-4c05dd172f89", "Plumber working on pipework in a wall")},
    ["Which? Trusted Trader", "Fully qualified & insured", "Clear, upfront pricing", "Vaillant, Worcester & Baxi"],
    ["Boiler servicing", "Boiler repairs", "Boiler installations", "Landlord certificates", "Radiators", "Smart heating", "Bathroom plumbing", "Kitchen plumbing", "Leaks & drips", "Unvented cylinders"],
    {"eyebrow": "What we do", "heading": ["Plumbing and heating", "you can rely on."],
     "intro": "From small fixes to full system upgrades, we handle every job with care, clarity, and professionalism.",
     "items": [
         svc("Boiler servicing", "Annual checks to keep your system running safely.", "flame"),
         svc("Boiler repairs & installations", "Quick diagnosis and reliable fixes, and energy-efficient upgrades tailored to your home.", "wrench", "1650551182991-b07558247564", "Pipes and valves on a heating system"),
         svc("Radiators & heating", "Bleeding, flushing, balancing, replacements and smart heating.", "house"),
         svc("Bathroom plumbing", "Taps, toilets, sinks, showers, baths, installations and repairs.", "drop", "1639751898256-e80ef909ea8d", "Bathroom with a shower, basin and mirror"),
         svc("Kitchen plumbing", "Taps, waste pipes, water pressure issues and appliance installations.", "board"),
         svc("Landlord certificates", "An annual check to ensure your rental property is safe for tenants.", "shield"),
     ]},
    [rev("I emailed David at 15:29 and received his quote at 19:16. … On the day, David turned up on time (15 minutes early) and explained what he was going to do. … David was affable, competent and thorough. He did the work and tided-up afterwards. To top it off, he charged us less than his quote.", "Bristol City"),
     rev("Dave and Brandon fitted my new boiler and completely serviced my heating system. They were totally reliable, worked cleanly and efficiently and explained everything they did. I would definitely recommend them.", "Bristol City"),
     rev("We had an old gas back boiler in the chimney which needed replacing. David’s quote was very reasonable and we were impressed by his knowledge and attention to detail. … He minimised the disruption as much as possible and tidied everything up as he went along.", "Bath and North East Somerset")],
    [["Boiler service", "flame"], ["Boiler repair", "wrench"], ["New boiler", "sparkle"], ["Radiators", "house"], ["Bathroom or kitchen", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("DRH Plumbing & Heating"),
     {"q": "Are you qualified and insured?", "a": "Yes. We're fully qualified & insured, with Public Liability Insurance and Employers’ Liability Insurance."},
     {"q": "Which boiler brands do you work with?", "a": "We work with leading brands Vaillant, Worcester, Baxi and more."},
     {"q": "Do you do landlord certificates?", "a": "Yes. An annual check to ensure your rental property is safe for tenants."},
     QUOTE_FAQ("07921 858277")],
    "Need a plumber or heating engineer?",
    ["Bristol"],
    ["1650551182991-b07558247564", "1639751898256-e80ef909ea8d"],
))

# 7. R.J. Mitchell And Son Limited (Bath) -----------------------------------------
made.append(lead(
    "rj-mitchell-and-son", "#8B2E3C",
    {"name": "R.J. Mitchell & Son", "short": "RJ Mitchell", "sub": "& Son", "logo_icon": "flame",
     "trade": "Heating engineers", "town": "Bath", "county": "Somerset",
     "phone": "01225 424089", "phone_tel": "01225424089", "email": "info@plumbersofbath.co.uk",
     "hours": "", "company_line": "R.J. Mitchell And Son Limited · Company no. 04685599"},
    {"title": "R.J. Mitchell & Son – Heating Engineers & Plumbers in Bath",
     "description": "Family-run heating engineers in Bath for over 40 years. Worcester Accredited Installers for boiler installation, servicing and repairs, plus central heating, air conditioning and plumbing."},
    {"eyebrow": "Bath · Somerset", "h1": "Over 40 years of", "h1_accent": "keeping Bath warm.",
     "lead": "As a family-run business, we believe in doing things properly, with honesty, reliability, and the highest standards of workmanship. That’s the Mitchell way.",
     "img": ("1618840626133-54463084a141", "Close-up of metal heating pipework")},
    ["Which? Trusted Trader", "Family-run", "Over 40 years", "Worcester Accredited Installers"],
    ["Boiler installation", "Boiler servicing", "Boiler repairs", "Central heating", "Radiators", "Underfloor heating", "Power flushing", "Immersion heaters", "Unvented cylinders", "Water softeners", "Air conditioning"],
    {"eyebrow": "What we do", "heading": ["Heating, air conditioning", "and plumbing."],
     "intro": "Expert heating and plumbing services to homes across Bath and the surrounding areas.",
     "items": [
         svc("Boiler installation", "Efficient, high-performance boilers to keep your home warm and your energy bills low, fitted by Worcester Accredited Installers.", "flame"),
         svc("Servicing & repairs", "Expert servicing and responsive repairs to keep your system running safely and efficiently.", "wrench"),
         svc("Air conditioning", "Worcester Bosch air conditioning systems that cool your home in summer and provide energy-efficient heating in colder months.", "sparkle", "1762341123870-d706f257a12e", "Air conditioning unit on a wall"),
         svc("Central heating", "New installations and upgrades, troubleshooting and balancing.", "house", "1669725341213-7379ff6c90d5", "White radiator under a window"),
         svc("Plumbing", "Unvented cylinders, immersion heaters and water softeners.", "drop"),
     ]},
    [rev("John arrived at the exact time he had told me he would arrive, and proceeded in a quietly efficient manner to install a new boiler in place of the old one. I would recommend him to anyone because he did a very good job quietly, and was very tidy and considerate in his comings and goings through the house.", "Bath and North East Somerset"),
     rev("Nothing but the highest praise for this company. Had John in to replace an old boiler and couldn't be happier with the experience. Arrived on time. Protected the house and kept it clean. … One of life's challenges is finding tradesmen you can trust and who are competent. R.J Mitchell are one such company.", "Bath and North East Somerset"),
     rev("After 15 years my existing boiler was nearing its end. John fitted a new Combi boiler and we are delighted with every aspect of his work. … John was professional, helpful and reliable.", "Bath and North East Somerset")],
    [["New boiler", "flame"], ["Service or repair", "wrench"], ["Air conditioning", "sparkle"], ["Central heating", "house"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("R.J. Mitchell & Son"),
     {"q": "How long have you been going?", "a": "We’ve been delivering expert heating and plumbing services to homes across Bath and the surrounding areas for over 40 years."},
     {"q": "Are your engineers Gas Safe?", "a": "Yes. Our engineers are Gas Safe and industry-accredited, and we are Worcester Accredited Installers."},
     {"q": "Do you install air conditioning?", "a": "Yes. We install Worcester Bosch air conditioning systems designed to cool your home during summer while also providing energy-efficient heating in colder months."},
     QUOTE_FAQ("01225 424089")],
    "Need a heating engineer?",
    ["Bath", "Surrounding areas"],
    ["1762341123870-d706f257a12e", "1669725341213-7379ff6c90d5"],
))

# 8. Newmans Heating & Plumbing Ltd (Fair Oak, Eastleigh) -------------------------
made.append(lead(
    "newmans-heating", "#2B4C7E",
    {"name": "Newmans Heating & Plumbing", "short": "Newmans", "sub": "Heating & Plumbing", "logo_icon": "drop",
     "trade": "Plumbing & heating engineers", "town": "Eastleigh", "county": "Hampshire",
     "phone": "07730 166003", "phone_tel": "07730166003", "email": "jamie@newmansheating.co.uk",
     "hours": "", "company_line": "Newmans Heating & Plumbing Ltd · Company no. 10471743"},
    {"title": "Newmans Heating & Plumbing – Plumbers & Heating Engineers in Eastleigh, Hampshire",
     "description": "Heating, plumbing and bathroom services for homeowners across Eastleigh and the surrounding areas, with over 20 years of experience. Boilers, bathrooms, repairs and emergency plumbing."},
    {"eyebrow": "Fair Oak · Eastleigh · Hampshire", "h1": "Your trusted local", "h1_accent": "experts in Eastleigh.",
     "lead": "High-quality heating, plumbing, and bathroom services for homeowners across Eastleigh and the surrounding areas. With over 20 years of experience, our professional team provides expert installations, repairs, and maintenance.",
     "img": ("1638799869566-b17fa794c4de", "Bathroom with bath and walk-in shower")},
    ["Which? Trusted Trader", "Over 20 years’ experience", "Gas Safe registered", "Free quotes"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Bathroom installation", "Toilets & sinks", "Pipe repair", "Power flushing", "Gas safety checks", "Unvented cylinders", "Water softeners", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["From dripping taps", "to new bathrooms."],
     "intro": "We do everything from fixing dripping taps to complete overhauls and new builds.",
     "items": [
         svc("Boilers", "Boiler installation, servicing and repair with top brands and extended warranty.", "flame"),
         svc("Bathroom installation", "We create the perfect bathroom, working closely with you to design and fit it to your taste.", "drop", "1639751898256-e80ef909ea8d", "Bathroom with a shower, basin and mirror"),
         svc("Toilets & sinks", "New installations and repair/upgrades.", "wrench"),
         svc("Pipe repair", "Gas Safe registered for safe operation and customer peace of mind.", "shield", "1676210134188-4c05dd172f89", "Plumber working on pipework in a wall"),
         svc("Emergency plumbing", "Call us for a quote or for emergency repairs.", "clock"),
     ]},
    [rev("I called first thing in the morning about a water heater leak that had developed overnight and I needed sorting out urgently and left a voice message. They called back within the hour and agreed to send someone later that day. … Very efficient service, polite and capable tradesman and the invoice was for a reasonable amount.", "Hampshire"),
     rev("Jamie and his team were excellent removed all old Pink cast iron bath, sink and WC, replaced with walk in shower floor to ceiling tiling and new sink and WC With built in units. Left each day clean tidy and hoovered, would highly recommend", "Hampshire"),
     rev("We asked Jamie to replace our old boiler like for like with a new one and also replace a radiator that hadn't got hot for a long time. We were kept up to date with timescales and arrival times. They were efficient, clean and tidy and explained what was happening as they went along.", "Hampshire")],
    [["Boiler", "flame"], ["Bathroom", "drop"], ["Leak or repair", "wrench"], ["Toilet or sink", "house"], ["Emergency", "clock"], ["Something else", "other"]],
    [WHICH_FAQ("Newmans Heating & Plumbing"),
     {"q": "How much experience do you have?", "a": "Over 20 years. Our team of fully certified professionals provides expert installations, repairs, and maintenance."},
     {"q": "Do you do emergency repairs?", "a": "Yes. Call us on 07730 166003 for a quote or for emergency repairs."},
     {"q": "Which areas do you cover?", "a": "Eastleigh and the surrounding areas."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07730 166003 for a free quote."}],
    "Need a plumber or heating engineer?",
    ["Eastleigh", "Fair Oak", "Surrounding areas"],
    ["1639751898256-e80ef909ea8d", "1676210134188-4c05dd172f89"],
    free_quotes=True,
))

# 9. Paul Williams Plumbing & Heating Limited (Cinderford, Forest of Dean) --------
made.append(lead(
    "paul-williams-plumbing", "#A0522D",
    {"name": "Paul Williams Plumbing & Heating", "short": "Paul Williams", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Plumbing & heating engineers", "town": "Cinderford", "county": "Gloucestershire",
     "phone": "01594 829138", "phone_tel": "01594829138", "email": "info@paulwilliamsplumbing.co.uk",
     "hours": "", "company_line": "Paul Williams Plumbing & Heating Limited · Company no. 08237971"},
    {"title": "Paul Williams Plumbing & Heating – Gas, Oil & LPG Heating in the Forest of Dean",
     "description": "Worcester Bosch accredited partners with over 20 years' experience. Boiler upgrades, servicing and repairs for gas, LPG and oil, central heating and plumbing across the Forest of Dean."},
    {"eyebrow": "Cinderford · Forest of Dean · Gloucestershire", "h1": "Boiler upgrades are", "h1_accent": "what we specialise in.",
     "lead": "Cost effective, reliable heating and plumbing engineers for domestic and business customers: central heating systems, gas, LPG & oil services and plumbing.",
     "img": ("1676210134190-3f2c0d5cf58d", "Heating engineer working on a hot water cylinder")},
    ["Which? Trusted Trader", "Worcester Bosch accredited partners", "Over 20 years’ experience", "Gas, LPG & oil"],
    ["Boiler installations", "Boiler servicing", "Boiler repairs", "Gas", "LPG", "Oil", "Central heating", "Radiators", "Power flushing", "Unvented cylinders", "Landlord safety certificates", "Emergency plumbing", "Gas cookers"],
    {"eyebrow": "What we do", "heading": ["Gas, LPG and oil", "heating and plumbing."],
     "intro": "With over 20 years' experience, we have the knowledge and expertise to look after your heating and plumbing.",
     "items": [
         svc("Boiler upgrades", "Boiler upgrades is what we specialise in, as Worcester Bosch accredited partners.", "flame"),
         svc("Servicing & repairs", "Gas, LPG & oil boiler servicing and repairs.", "wrench"),
         svc("Central heating", "Radiators and central heating, power flushing and under floor heating.", "house", "1669725341213-7379ff6c90d5", "White radiator under a window"),
         svc("Plumbing", "Emergency plumbing, burst pipes, leaks and unvented cylinders.", "drop"),
         svc("Gas appliances", "Gas cooker installation, hob & gas oven fitting and gas water heaters.", "sparkle"),
         svc("Landlords", "Landlord safety certificates and gas & oil safety inspections.", "shield"),
     ]},
    [rev("We desperately needed a replacement Worcester Bosch boiler for our oil fueled system. Paul provided us with a detailed estimate and a date for completion. On the day of the fitting he arrived before 8am and worked solidly and efficiently to get the job completed in good time. … Highly recommended.", "Gloucestershire"),
     rev("Excellent service from initial contact via Bosch. New boiler and controls fitted and fully explained to me. Paul arrived at 8 45am, work completed and up and running by 12.30pm. No mess to clean up afterwards. Would thoroughly recommend him.", "Herefordshire"),
     rev("I've used Paul's plumbing and heating services for years. Whether repairing and servicing my boiler or responding to an emergency plumbing problem, he is always prompt, reliable, trustworthy, knowledgeable, efficient and safe. … He's an unsung gem who'll happily go the extra mile to make sure you're never without heat or water.", "Gloucestershire")],
    [["New boiler", "flame"], ["Service or repair", "wrench"], ["Central heating", "house"], ["Plumbing", "drop"], ["Landlord certificate", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("Paul Williams Plumbing & Heating"),
     {"q": "Do you work on oil and LPG as well as gas?", "a": "Yes. We cater to central heating systems, gas, LPG & oil services and plumbing requirements."},
     {"q": "Are you Worcester Bosch accredited?", "a": "Yes. We are Worcester Bosch accredited partners."},
     {"q": "Which areas do you cover?", "a": "We provide gas & central heating services to homes and businesses across the Forest of Dean and the surrounding areas."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01594 829138 for a free estimate or quotation."}],
    "Need a heating engineer?",
    ["Cinderford", "Forest of Dean", "Gloucestershire"],
    ["1669725341213-7379ff6c90d5"],
    free_quotes=True,
))

# 10. E Vaughan Limited – Errol Vaughan Carpentry (Pinner) ------------------------
made.append(lead(
    "errol-vaughan-carpentry", "#6B4F2A",
    {"name": "Errol Vaughan Carpentry", "short": "Errol Vaughan", "sub": "Carpentry & Joinery", "logo_icon": "hammer",
     "trade": "Carpenters", "town": "Pinner", "county": "Middlesex",
     "phone": "07958 482668", "phone_tel": "07958482668", "email": "errol@errolvaughan.co.uk",
     "hours": "", "company_line": "E Vaughan Limited · Company no. 03355865"},
    {"title": "Errol Vaughan Carpentry – Carpenter & Joiner in Pinner, Middlesex",
     "description": "Carpentry and joinery in the home and office. Bespoke kitchens and bedroom furniture designed, built and installed, plus doors, fire doors, windows and fitted storage across Greater London."},
    {"eyebrow": "Pinner · Harrow · Greater London", "h1": "Carpentry and joinery,", "h1_accent": "made to measure.",
     "lead": "We specialise in all aspects of carpentry and joinery in the home and office, and can design, build and install bespoke kitchens and bedroom furniture to suit your taste, style and budget.",
     "img": ("1683115099860-5379ac101bce", "Carpenter cutting wood with a circular saw")},
    ["Which? Trusted Trader", "Bespoke kitchens & bedrooms", "Doors & fire doors", "Homes & offices"],
    ["Bespoke kitchens", "Kitchen fitting", "Bedroom furniture", "Fitted storage", "Internal doors", "Fire doors", "Bi-fold doors", "French doors", "Double glazing", "Windows", "Floors", "Worktops"],
    {"eyebrow": "What we do", "heading": ["Bespoke work,", "fitted properly."],
     "intro": "Bespoke carpentry, a new kitchen or made-to-measure furniture, designed around your style, requirements and budget.",
     "items": [
         svc("Bespoke kitchens", "Kitchens designed, built and installed to suit your taste, style and budget, or your ready made kitchen fitted.", "house", "1701421047804-956d0988a237", "Kitchen with white cabinets"),
         svc("Bedroom furniture", "Bespoke and made-to-measure bedroom furniture, or your ready made furniture installed.", "board"),
         svc("Doors", "Internal, timber, fire, patio, French and bi-fold doors.", "shield"),
         svc("Windows & double glazing", "UPVC, aluminium and timber double-glazed windows and doors.", "sparkle"),
         svc("General carpentry", "Carpentry, joinery and partitioning for homes and offices.", "hammer", "1683115099191-51e617fc5ff1", "Woodworking tools hanging on a wall"),
     ]},
    [rev("We recently hired Errol to build fitted alcove storage (cabinets with bookcase on top) on either side of our chimney breast, and we couldn’t be happier with the outcome. … The quality of his work is fantastic, and he left the area clean and tidy when he finished.", "Greater London"),
     rev("Errol came and fitted a batch of new internal doors to our house. He did an excellent job, kept disruption to a minimum, and made sure we were happy with everything when potential issues came up. … Would highly recommend Errol based on our experience and will use him again in the future for any of our carpentry needs!", "Greater London"),
     rev("We had various quotes but as Errol had done some work for us previously we knew his work was of high quality. He arrived early and worked all day until the job was completed. … The wardrobes look great and he managed to get them to fit exactly in the space even though it is an old building and not completely level.", "Greater London")],
    [["Kitchen", "house"], ["Bedroom furniture", "board"], ["Doors", "shield"], ["Windows", "sparkle"], ["Fitted storage", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Errol Vaughan Carpentry"),
     {"q": "Can you fit a kitchen I've already bought?", "a": "Yes. We can also install your ready made kitchen or bedroom furniture."},
     {"q": "Do you do windows and doors?", "a": "Yes. Alongside carpentry and joinery we supply and install UPVC, aluminium and timber double-glazed windows and doors."},
     {"q": "Where do you work?", "a": "We're based in Pinner and work for homes and offices across Greater London."},
     QUOTE_FAQ("07958 482668")],
    "Planning some carpentry work?",
    ["Pinner", "Harrow", "Greater London"],
    ["1701421047804-956d0988a237", "1683115099191-51e617fc5ff1"],
))

print("\n".join(made))
