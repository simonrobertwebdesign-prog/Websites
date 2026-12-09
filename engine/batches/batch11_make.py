"""Write engine/data/<slug>.json for batch 11 of preview leads (9 Dec 2026).

5 new leads from the scheduled evening run (fired 9 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1726589004565-bedfba94d3a2": ("Christer Lässman", "lassman"),
    "1562259949-e8e7689d7828": ("Theme Photos", "themephotos"),
    "1682345262055-8f95f3c513ea": ("Jimmy Nilsson Masth", "jimmynilssonmasth"),
    "1696987007764-7f8b85dd3033": ("Clay Banks", "claybanks"),
    "1732660513320-a6b489f3fece": ("Marc Zeman", "der_zeman"),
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

# 1. Allied Builders UK Limited (Towcester, Northamptonshire) ------------------------
made.append(lead(
    "allied-builders", "#8C3B2B",
    {"name": "Allied Builders UK", "short": "Allied Builders", "sub": "Building & Roofing", "logo_icon": "roof",
     "trade": "Builders & roofers", "town": "Towcester", "county": "Northamptonshire",
     "phone": "01327 362720", "phone_tel": "01327362720", "email": "enquiries@alliedbuildersuk.co.uk",
     "hours": "", "company_line": "Allied Builders UK Limited · Company no. 06125790"},
    {"title": "Allied Builders UK – Building & Roofing in Towcester, Northamptonshire",
     "description": "A small family run building and roofing business in Towcester with over 30 years in the trade, covering Northamptonshire and the surrounding areas."},
    {"eyebrow": "Towcester · Northamptonshire", "h1": "Building and roofing,", "h1_accent": "30 years in the trade.",
     "lead": "We are a small family run business situated in Towcester, Northamptonshire. With over 30 years in the trade we bring competent in-depth knowledge to all aspects of our work.",
     "img": ("1726589004565-bedfba94d3a2", "Roofer at work on a house roof")},
    ["Which? Trusted Trader", "Family run business", "Over 30 years in the trade", "Free estimates"],
    ["Roofing", "Flat roofing", "Rubber roofing", "Chimneys", "Lead work", "Guttering", "Fascias & soffits", "Conservatory roofs", "Extensions", "Garage conversions", "Groundworks", "Plastering"],
    {"eyebrow": "What we do", "heading": ["All aspects of building", "and roofing works."],
     "intro": "Allied Builders UK specialise in all aspects of roofing and building services, with all the skills and experience to carry out whatever works you need completing on your home.",
     "items": [
         svc("Roofing", "Roof repairs, tiling, chimneys, lead work and an emergency roofing service.", "roof"),
         svc("Flat & rubber roofing", "Flat roofing, GRP and rubber (EPDM) roofing.", "shield"),
         svc("Guttering & roofline", "Guttering, fascias and soffits.", "drop"),
         svc("Conservatory roofs", "Repair or replace your existing conservatory roof, or a tiled conservatory roof.", "sparkle"),
         svc("General building", "Extensions, garage and loft conversions, porches and plastering.", "house"),
         svc("Groundworks", "Professional and efficient groundwork.", "hammer"),
     ]},
    [rev("I recently had my rather large conservatory roof replaced by Allied Builders. I was happy with the price as l'd previously been quoted double. The guys were conscientious, punctual, and worked around my needs without question. … I would recommend this company 100%", "West Northamptonshire"),
     rev("Allied Builders, aka Joe Snr & Joe Jnr, repaired our 4 dormers, replaced the facias & soffits to both house and garage, repaired the roof tiles, removed the moss growth, repointed the chimneys and checked fixtures. … They were reliable, honest, experienced, professional, competent & friendly. … It was a pleasure to work with Joe & Joe and their team.", "", "Business Customer in West Northamptonshire")],
    [["Roof repair", "roof"], ["Flat roof", "shield"], ["Guttering", "drop"], ["Conservatory roof", "sparkle"], ["Building work", "house"], ["Something else", "other"]],
    [WHICH_FAQ("Allied Builders UK"),
     {"q": "How long have you been going?", "a": "Allied Builders UK is an established and reliable company with over 30 years’ experience in the building trade."},
     {"q": "Which areas do you cover?", "a": "Based in Towcester, we cover Northamptonshire and the surrounding areas, including Northampton."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01327 362720 to set up a free, no obligation survey."}],
    "Need a builder or roofer?",
    ["Towcester", "Northampton", "Northamptonshire"],
    [],
    free_quotes=True,
))

# 2. MakoExpert Ltd (London) ----------------------------------------------------------
made.append(lead(
    "makoexpert", "#6B4E9B",
    {"name": "MakoExpert", "short": "MakoExpert", "sub": "Painting, Decorating & Refurbishment", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "London", "county": "Greater London",
     "phone": "07445 258725", "phone_tel": "07445258725", "email": "info@makoexpert.com",
     "hours": "", "company_line": "MakoExpert Ltd · Company no. 10631160"},
    {"title": "MakoExpert – Painting, Decorating & Refurbishment in London",
     "description": "Premium interior and exterior painting and decorating, bespoke decorative finishes and property refurbishment, with 20 years of professional experience."},
    {"eyebrow": "London · Painting & Decorating", "h1": "Every property deserves", "h1_accent": "an exceptional finish.",
     "lead": "From a single room to a grand country estate, a historic castle or an exclusive luxury penthouse, MakoExpert Ltd brings exceptional care and craftsmanship to every project.",
     "img": ("1562259949-e8e7689d7828", "Paint roller applying blue paint to a white wall")},
    ["Which? Trusted Trader", "20 years of professional experience", "450 completed projects", "Bespoke decorative finishes"],
    ["Interior decorating", "Exterior decorating", "Wallpapering", "Venetian plaster", "Marmorino", "Microcement", "Marble effects", "Feature walls", "Plastering", "Refurbishment", "Carpentry", "Flooring"],
    {"eyebrow": "What we do", "heading": ["Premium painting", "and decorating."],
     "intro": "We specialise in premium interior and exterior painting and decorating, combining meticulous preparation, skilled workmanship and a genuine passion for beautiful, lasting finishes.",
     "items": [
         svc("Interior decorating", "Professional painting contracts and complete redecoration.", "brush"),
         svc("Exterior decorating", "Exterior painting and decorating.", "house"),
         svc("Decorative finishes", "Venetian plaster, Marmorino, microcement, marble effects and artistic feature walls.", "sparkle"),
         svc("Plastering", "Skimming, flat ceilings, rendering, lime plastering and coving.", "board"),
         svc("Refurbishment", "Property refurbishment, extensions and loft conversions.", "hammer"),
         svc("Carpentry & flooring", "Carpentry, laminate flooring and tiling.", "check"),
     ]},
    [rev("Mario restored our bathroom ceiling to a very high level, it was in a very poor state after a bathroom renovation. He and Costa re plastered and painted it. … They protected everything and cleaned up thoroughly every day. … They are punctual, hard working and communication was excellent. Very professional service and we are very pleased with the result.", "Greater London"),
     rev("Mario did plastering, painting, and limewash painting for us. He was very reliable and tidy. We lived in the flat while he did all the works, and he was very considerate to cause minimal disruption for us. … We used Bauwerk limewash paint for our bedroom, which requires special technique and more diligence. He did it amazingly.", "Greater London"),
     rev("MakoExpert are a professional team who provided an estimate for works needed, quickly and at a very reasonable cost. All work was carried out to a high standard. Workers were on time and reliable, extremely helpful polite and friendly, completing additional work in discussion and agreement with us. We are very happy with MakoExpert and would recommend the company without reservation.", "Greater London")],
    [["Interior painting", "brush"], ["Exterior painting", "house"], ["Decorative finish", "sparkle"], ["Plastering", "board"], ["Refurbishment", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("MakoExpert"),
     {"q": "What decorative finishes do you offer?", "a": "Bespoke decorative finishes including Venetian plaster, Marmorino, microcement, marble effects and artistic feature walls."},
     {"q": "How much experience do you have?", "a": "20 years of professional experience and 450 successfully completed projects."},
     QUOTE_FAQ("07445 258725")],
    "Planning a redecoration?",
    ["London"],
    [],
))

# 3. REDSS (UK) Ltd (Solihull) --------------------------------------------------------
made.append(lead(
    "redss", "#B3261E",
    {"name": "REDSS Electrical & Data", "short": "REDSS", "sub": "Electrical & Data", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Solihull", "county": "West Midlands",
     "phone": "0121 517 0868", "phone_tel": "01215170868", "email": "info@redss.uk",
     "hours": "", "company_line": "REDSS (UK) Ltd · Company no. 13098104"},
    {"title": "REDSS Electrical & Data – Electricians in Solihull, West Midlands",
     "description": "A well-established electrical contracting company serving the domestic, commercial and industrial markets: installations, upgrades, repairs, EICRs, EV chargers and data."},
    {"eyebrow": "Solihull · West Midlands", "h1": "Electrical work,", "h1_accent": "done safely and well.",
     "lead": "REDSS Electrical and Data is a well-established electrical contracting company serving the domestic, commercial, and industrial markets, with a team of highly skilled electricians.",
     "img": ("1682345262055-8f95f3c513ea", "Electrician in work gloves holding a wire")},
    ["Which? Trusted Trader", "Domestic, commercial & industrial", "EICR inspections", "EV chargers"],
    ["Installations", "Rewiring", "Upgrades", "Fuse boards", "Repairs", "EICRs", "Landlord certificates", "EV chargers", "Solar & renewables", "LED lighting", "Data points", "Security alarms"],
    {"eyebrow": "What we do", "heading": ["A wide range of", "electrical services."],
     "intro": "From installing electrical systems in a new home to upgrading existing systems or maintaining industrial equipment, we deliver high-quality, efficient and cost-effective work.",
     "items": [
         svc("Installations", "Electrical installations for new construction projects, including homes, commercial buildings and industrial facilities.", "bolt"),
         svc("Upgrades & rewiring", "Upgrades and retrofits for existing systems, including adding new circuits and replacing old wiring.", "wrench"),
         svc("EICR inspections", "Electrical safety inspections (EICR) to identify potential hazards and check systems are up to current standards.", "search"),
         svc("Maintenance & repairs", "Maintenance and repair services for all types of electrical systems and equipment.", "shield"),
         svc("EV chargers & solar", "Electric vehicle charging points, solar and renewables.", "car"),
         svc("Data & security", "Data networks, telephone systems and security systems.", "phone"),
     ]},
    [rev("It's a pleasure to provide another 5* review for this excellent firm. This is the third project REDSS Electrical & Data has undertaken for me. … Ronan is meticulous and works to the highest professional standards. Every aspect of this latest project has been done with care and precision and I could not be more pleased.", "Warwickshire"),
     rev("Ronan and Eamon offer a fantastic service , we needed electrics checking , some rewiring and an EV charger fitting. Great workmen , very professional, they really know their trade . Can’t fault their workmanship and service . Highly recommended", "West Midlands"),
     rev("Ronan & Eamon carried out a full electrical check plus they moved a socket and fitted a spotlight track in the kitchen. All the work was carried out to a high standard, they were extremely helpful and generally very nice to deal with. … I would not hesitate to recommend them to anyone and will be using them for any electrical work I need in the future.", "Warwickshire")],
    [["Installation", "bolt"], ["Rewire / upgrade", "wrench"], ["EICR", "search"], ["Repair", "shield"], ["EV charger", "car"], ["Something else", "other"]],
    [WHICH_FAQ("REDSS"),
     {"q": "Who do you work for?", "a": "We serve the domestic, commercial and industrial markets."},
     {"q": "Do you carry out EICRs?", "a": "Yes. We conduct electrical safety inspections (EICR) to identify any potential hazards or issues and to ensure that systems and equipment are up to current standards."},
     QUOTE_FAQ("0121 517 0868")],
    "Need an electrician?",
    ["Solihull", "West Midlands"],
    [],
))

# 4. MTN Property Solutions Group Ltd (Newent, Gloucestershire) -----------------------
made.append(lead(
    "mtn-property-solutions", "#1F6F8B",
    {"name": "MTN Property Solutions Group", "short": "MTN", "sub": "Plumbing & Bathrooms", "logo_icon": "drop",
     "trade": "Plumbers & bathroom fitters", "town": "Newent", "county": "Gloucestershire",
     "phone": "07745 308648", "phone_tel": "07745308648", "email": "info@mtnpropertygroup.co.uk",
     "hours": "", "company_line": "MTN Property Solutions Group Ltd · Company no. 15505770"},
    {"title": "MTN Property Solutions Group – Plumbing & Bathrooms in Gloucestershire",
     "description": "A Gloucestershire based plumbing and maintenance business with over 25 years’ experience: plumbing repairs, leaks, bathrooms, wet rooms and heating."},
    {"eyebrow": "Newent · Gloucestershire", "h1": "Plumbing and bathrooms,", "h1_accent": "done to a high standard.",
     "lead": "We are a Gloucestershire based business, with over 25 years’ experience, and an excellent reputation in all areas of Plumbing and Maintenance.",
     "img": ("1696987007764-7f8b85dd3033", "Bathroom with two sinks and a walk-in shower")},
    ["Which? Trusted Trader", "Over 25 years’ experience", "Gloucestershire based", "Full written quotations"],
    ["Taps", "Showers", "Leak repairs", "Blockages", "Bathrooms", "Wet rooms", "Tiling", "Shower panels", "Radiators", "Unvented cylinders", "Water softeners", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["All plumbing works,", "big and small."],
     "intro": "We undertake all plumbing works, from the replacement of taps and showers to trace, access and repair of leaks and blockages.",
     "items": [
         svc("Plumbing repairs", "Taps, showers, leaks and blockages traced, accessed and repaired.", "wrench"),
         svc("Bathrooms", "We design and install bathrooms and complete the look with shower panel or tiles to suit you.", "drop"),
         svc("Wet rooms & accessible bathrooms", "Wet rooms, and accessible bathrooms and showers.", "check"),
         svc("Heating", "Heating system installation and radiators.", "flame"),
         svc("Cylinders & softeners", "Unvented cylinder installation and maintenance, and water softeners.", "shield"),
         svc("Emergency plumbing", "Emergency plumbing services.", "clock"),
     ]},
    [rev("Martin and his team provided a first class service, replacing all radiators in our home. We are delighted 🤩 Audrey was extremely helpful and kept us fully updated leading up to the job. The pipe work is so neat and the new radiators look fabulous - exceeded expectations - thank you.", "Gloucestershire"),
     rev("Brilliant from start to finish. Excellent front desk experience from the administrator (Audrey) who is an expert in customer relations, right through installation (thanks Andy!), to invoicing. Completely reliable, punctual and experts in their field, great value for money too. A pleasure to employ!", "Gloucestershire")],
    [["Plumbing repair", "wrench"], ["Bathroom", "drop"], ["Wet room", "check"], ["Heating / radiators", "flame"], ["Leak or blockage", "search"], ["Something else", "other"]],
    [WHICH_FAQ("MTN Property Solutions Group"),
     {"q": "Do you give written quotes?", "a": "Yes. We will happily provide you with a full written quotation of works required and liaise with you throughout to ensure that all work meets with your requirements."},
     {"q": "How much experience do you have?", "a": "We are a Gloucestershire based business with over 25 years’ experience."},
     QUOTE_FAQ("07745 308648")],
    "Need a plumber?",
    ["Newent", "Gloucestershire"],
    [],
))

# 5. Sheldons Electrical & Plumbing Limited (Atherstone, Warwickshire) ----------------
made.append(lead(
    "sheldons-electrical-plumbing", "#2E5E3E",
    {"name": "Sheldon’s Electrical & Plumbing", "short": "Sheldon’s", "sub": "Electrical & Plumbing", "logo_icon": "flame",
     "trade": "Heating engineers, plumbers & electricians", "town": "Atherstone", "county": "Warwickshire",
     "phone": "01827 247050", "phone_tel": "01827247050", "email": "mark@sep-electricalplumbing.co.uk",
     "hours": "", "company_line": "Sheldons Electrical & Plumbing Limited · Company no. 07618623"},
    {"title": "Sheldon’s Electrical & Plumbing – Boilers, Heating & Electrics in Atherstone, Warwickshire",
     "description": "A small family run business offering electrical, plumbing, heating, air conditioning and renewable energy solutions. Gas Safe & OFTEC registered, NICEIC Approved Contractor."},
    {"eyebrow": "Atherstone · Warwickshire", "h1": "The complete electrical,", "h1_accent": "plumbing & heating solution.",
     "lead": "SEP is a small family run business who aim to provide a friendly, speedy and efficient service to all customers, at very competitive prices.",
     "img": ("1732660513320-a6b489f3fece", "Tradesman working on underfloor heating pipes")},
    ["Which? Trusted Trader", "Gas Safe & OFTEC registered", "NICEIC Approved Contractor", "Worcester Bosch Accredited Installer"],
    ["Gas boilers", "LPG boilers", "Oil boilers", "Boiler servicing", "Boiler repairs", "Air source heat pumps", "Air conditioning", "Underfloor heating", "Electrical installations", "Electrical testing", "Plumbing", "Water softeners"],
    {"eyebrow": "What we do", "heading": ["Electrical, plumbing,", "heating and renewables."],
     "intro": "Whatever your project we strive to make it run smoothly with minimal disruption.",
     "items": [
         svc("Boilers", "Gas, LPG and oil boiler installation, servicing and repair. Worcester Bosch Accredited Installer.", "flame"),
         svc("Heat pumps", "MCS compliant air source heat pumps, as an Alto Energy Partner Installer.", "leaf"),
         svc("Air conditioning", "Refcom F-Gas certified for all your air conditioning requirements.", "sparkle"),
         svc("Electrical", "Electrical installations, testing and emergency call-outs, as a NICEIC Approved Contractor.", "bolt"),
         svc("Plumbing", "Plumbing, unvented cylinders and water softeners.", "drop"),
         svc("Underfloor heating", "Underfloor heating installation.", "house"),
     ]},
    [rev("WOULD HIGHLY RECOMMEND !!! Mark and Elliott are expert professionals in plumbing and electrical work and can turn their hand to varied and complex jobs. … Sheldon’s carried out all of the plumbing & electrical work for us - and to a very high standard. Always punctual and always polite and respectful.", "Leicestershire"),
     rev("Mark did a great job installing my new boiler. Everything was first class, he arrived exactly when he promised, he did exactly what he said he would do and, left the job clean, tidy and working. Great to have around and always very helpful both pre and post installation - First class", "Warwickshire"),
     rev("Mark and his colleague provided an excellent job throughout from start to finish. Everything was professionally done including the extra remedial work required for the installation. … We will be using Mark again for many more years to come to carry out the routine annual service …", "Warwickshire")],
    [["Boiler", "flame"], ["Heat pump", "leaf"], ["Air conditioning", "sparkle"], ["Electrical", "bolt"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Sheldon’s Electrical & Plumbing"),
     {"q": "Are you registered?", "a": "Yes. Mark Sheldon is Gas Safe & OFTEC registered and a Worcester Bosch Accredited Installer, a fully qualified electrician and NICEIC Approved Contractor, and Refcom F-Gas certified for air conditioning."},
     {"q": "Do you install heat pumps?", "a": "Yes. As an Alto Energy Partner Installer we provide MCS compliant air source heat pumps."},
     QUOTE_FAQ("01827 247050")],
    "Need a heating engineer or electrician?",
    ["Atherstone", "Warwickshire"],
    [],
))

print("\n".join(made))
