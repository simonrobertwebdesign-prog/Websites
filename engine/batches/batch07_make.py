"""Write engine/data/<slug>.json for batch 7 of preview leads (29 Nov 2026).

8 new leads from the scheduled evening run.
Every fact comes from the business's own Which? Trusted Traders page or its own website.
Reviews are real 5-star Which? reviews, word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1726589004565-bedfba94d3a2": ("Christer Lässman", "lassman"),
    "1548254689-2d7a62331d96": ("DDP", "moino007"),
    "1635424824849-1b09bdcc55b1": ("Raze Solar", "razesolar"),
    "1635424709961-f3a150459ad4": ("Raze Solar", "razesolar"),
    "1789265176945-f8eda3e598a6": ("Mark Stuckey", "m_stuckey"),
    "1632759145351-1d592919f522": ("Zohair Mirza", "zamclicks"),
    "1635424824800-692767998d07": ("Raze Solar", "razesolar"),
    "1701850009190-2859ba2aeea6": ("Solømen", "solomen"),
    "1603517431529-6ba96d7525bb": ("Greg Rosenke", "greg_rosenke"),
    "1751486289950-5c4898a4c773": ("Fabian Kleiser", "fabiankleiser"),
    "1669725341213-7379ff6c90d5": ("e24", "e_heizung_24"),
    "1732660513320-a6b489f3fece": ("Marc Zeman", "der_zeman"),
    "1650551182991-b07558247564": ("Immo Wegmann", "tinkerman"),
    "1618840626133-54463084a141": ("Peter Herrmann", "tama66"),
    "1776928161455-420d318efbb8": ("Jonathan Cosens Photography", "jcosens"),
    "1621905251189-08b45d6a269e": ("Emmanuel Ikwuegbu", "emmages"),
    "1635335874521-7987db781153": ("mostafa mahmoudi", "mostafa_mahmoudi24"),
    "1758101755915-462eddc23f57": ("Toolmash Expo", "toolmash"),
    "1562259949-e8e7689d7828": ("Theme Photos", "themephotos"),
    "1693985120993-e9b203ce7631": ("Andrew Itaga", "and73w"),
    "1652829069862-87874e119527": ("Callum Hill", "inkyhills"),
    "1697807713050-b0e7d00956a2": ("Clay Banks", "claybanks"),
    "1696986951858-05c9ae004463": ("Clay Banks", "claybanks"),
    "1507647185148-e27abccb6be5": ("CHUTTERSNAP", "chuttersnap"),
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

# 1. JLR Roofing Solutions Ltd (Wokingham) ----------------------------------------
made.append(lead(
    "jlr-roofing-solutions", "#3A6EA5",
    {"name": "JLR Roofing Solutions", "short": "JLR", "sub": "Roofing Solutions", "logo_icon": "roof",
     "trade": "Roofers", "town": "Wokingham", "county": "Berkshire",
     "phone": "07432 157437", "phone_tel": "07432157437", "email": "joe@jlrroofingsolutions.co.uk",
     "hours": "", "company_line": "JLR Roofing Solutions Ltd · Company no. 14795666"},
    {"title": "JLR Roofing Solutions – Pitched & Flat Roofing in Wokingham, Berkshire",
     "description": "Pitched and flat roofing specialists based in Wokingham, with over 10 years’ experience. Fully insured. Re-roofs, roof repairs, EPDM rubber roofing, chimneys and lead work."},
    {"eyebrow": "Wokingham · Berkshire", "h1": "Quality roofing", "h1_accent": "solutions.",
     "lead": "We install brilliant pitched and flat roofs. With over 10 years’ experience and many happy and returning clients, we are a reliable roofing business who provide a professional service.",
     "img": ("1726589004565-bedfba94d3a2", "Roofer working on a house roof")},
    ["Which? Trusted Trader", "Over 10 years’ experience", "Fully insured", "Pitched & flat roofs"],
    ["Pitched roofs", "Flat roofs", "Re-roofs", "Roof repairs", "Rubber roofing (EPDM)", "Lead work", "Chimneys", "Guttering, fascias & soffits", "Skylights", "Tiled conservatory roofs", "Emergency roofing"],
    {"eyebrow": "What we do", "heading": ["Pitched and flat", "roofs, done right."],
     "intro": "Specialising in both pitched and flat roofs, we always use the best quality materials and keep up with building regs.",
     "items": [
         svc("Pitched roofing", "New pitched roofs and re-roofs, using the best quality materials.", "roof", "1548254689-2d7a62331d96", "Slate roof tiles"),
         svc("Flat roofing", "Flat roof replacements, including rubber roofing (EPDM).", "house", "1635424824849-1b09bdcc55b1", "Roofer fixing a roof with a power drill"),
         svc("Roof repairs", "Roof repairs and re-roofs for homeowners, plus an emergency roofing service.", "wrench"),
         svc("Chimneys & lead work", "Chimney work and lead work.", "shield"),
         svc("Guttering & roofline", "Guttering, fascias and soffits.", "drop"),
         svc("Skylights & conservatory roofs", "Roof lights, skylights and tiled conservatory roofs.", "sparkle"),
     ]},
    [rev("Joe and his team carried out a complete replacement of a leaking flat roof. Neat, professional work and they even caught and fixed a couple of problems with the roof I didn't know about! Good communication throughout and kept to the quoted price.", "Surrey"),
     rev("Joe and his team completed all the work to a very high standard and were very considerate whilst working on my house. Arrived exactly when they said they would and left everything clean and tidy at the end of each day. They were very helpful throughout all the work and would highly recommend them.", "Berkshire"),
     rev("I recently hired JLR for roofing/chimney work and was thoroughly impressed from start to finish. Joe was polite, professional, and took real care to explain each stage of the job clearly, offering sensible options without any pressure. … Nothing was too much trouble, and that’s what truly stood out.", "Berkshire")],
    [["Roof repair", "wrench"], ["New roof", "roof"], ["Flat roof", "house"], ["Chimney or lead work", "shield"], ["Guttering", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("JLR Roofing Solutions"),
     {"q": "Are you insured?", "a": "Yes, we are fully insured."},
     {"q": "Do you work for builders and developers?", "a": "Yes. We work with developers and builders on new build sites, as well as for homeowners doing re-roofs and roof repairs."},
     {"q": "Do you offer an emergency service?", "a": "Yes. We offer an emergency roofing service."},
     QUOTE_FAQ("07432 157437")],
    "Need work on your roof?",
    ["Wokingham", "Berkshire"],
    ["1548254689-2d7a62331d96", "1635424824849-1b09bdcc55b1"],
))

# 2. Henry Green Plumbing & Heating Solutions Ltd (Wokingham) ---------------------
made.append(lead(
    "henry-green-plumbing", "#1565C0",
    {"name": "Henry Green Plumbing & Heating", "short": "Henry Green", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Plumbing & heating engineers", "town": "Wokingham", "county": "Berkshire",
     "phone": "07500 700275", "phone_tel": "07500700275", "email": "info@henrygreenplumbing.com",
     "hours": "Mon–Fri 8am–6pm", "company_line": "Henry Green Plumbing & Heating Solutions Ltd · Company no. 11220485"},
    {"title": "Henry Green Plumbing & Heating – Boilers & Central Heating in Wokingham, Berkshire",
     "description": "Gas Safe, OFTEC and F-Gas registered. Boiler replacement, servicing and repairs, central heating, air conditioning and plumbing across Berkshire and Oxfordshire since 2009."},
    {"eyebrow": "Wokingham · Berkshire · Oxfordshire", "h1": "Heating and plumbing", "h1_accent": "since 2009.",
     "lead": "A recognised service across Berkshire and Oxfordshire: boiler replacement, central heating upgrades, servicing, breakdowns and landlord safety certificates. We work on Gas, Oil and LPG.",
     "img": ("1751486289950-5c4898a4c773", "Heating pipework with a pressure gauge")},
    ["Which? Trusted Trader", "Gas Safe registered", "OFTEC & F-Gas registered", "Worcester Accredited Installer"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Central heating", "Radiators", "Power flushing", "Landlord safety certificates", "Unvented cylinders", "Water softeners", "Air conditioning", "Gas, Oil & LPG", "General plumbing"],
    {"eyebrow": "What we do", "heading": ["Boilers, heating", "and plumbing."],
     "intro": "From full central heating installations and boiler replacements to all types of general plumbing work.",
     "items": [
         svc("Boiler replacement", "Specialists in boiler replacement, and a Worcester Accredited Installer.", "flame", "1732660513320-a6b489f3fece", "Heating engineer at work"),
         svc("Servicing & breakdowns", "Boiler servicing, breakdowns and repairs on Gas, Oil and LPG.", "wrench"),
         svc("Central heating", "Full central heating installations, upgrades, radiators and system cleaning, including power flushing.", "house", "1669725341213-7379ff6c90d5", "White radiator under a window"),
         svc("Landlord safety checks", "We work with letting agents and private landlords to provide safe and well maintained gas installations for their tenants.", "shield"),
         svc("Air conditioning", "Air conditioning for homes and small commercial properties, from single rooms to whole house installations.", "sparkle"),
         svc("Plumbing", "All types of general plumbing work, plus unvented cylinders and water softeners.", "drop"),
     ]},
    [rev("Ben and Richard replaced my very tired and broken combi boiler with a new Worcester Bosch boiler. They were very patient and friendly, answering all of my questions. I was very impressed with the high standard of their work and all round professionalism. I highly recommend.", "Wokingham"),
     rev("Before commencing the installation of the new boiler, Richard identified a potential problem with the gas supply. He quickly came up with a solution, and all work was subsequently completed effectively and efficiently. Richard demonstrated a thorough knowledge of his trade, and his service was friendly courteous and reliable.", "Wokingham"),
     rev("We have been using Ben and Richard of Henry Green Plumbing since 2011 and they have always been professional, courteous and knowledgeable. Most highly recommended!", "Windsor and Maidenhead")],
    [["New boiler", "flame"], ["Boiler service or repair", "wrench"], ["Central heating", "house"], ["Landlord certificate", "shield"], ["Air conditioning", "sparkle"], ["Something else", "other"]],
    [WHICH_FAQ("Henry Green Plumbing & Heating"),
     {"q": "Which fuels do you work on?", "a": "We work on Gas, Oil and LPG. We are Gas Safe, OFTEC and F-Gas registered."},
     {"q": "Which areas do you cover?", "a": "We're based in Wokingham and cover Berkshire and Oxfordshire."},
     {"q": "Do you work with landlords?", "a": "Yes. We work with letting agents and private landlords to provide safe and well maintained gas installations for their tenants."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07500 700275 for a free quote."}],
    "Need a new boiler or a heating engineer?",
    ["Wokingham", "Berkshire", "Oxfordshire"],
    ["1732660513320-a6b489f3fece", "1669725341213-7379ff6c90d5"],
    free_quotes=True,
))

# 3. Archers Heating & Plumbing Limited (Swindon) ---------------------------------
made.append(lead(
    "archers-heating-plumbing", "#C62828",
    {"name": "Archers Heating & Plumbing", "short": "Archers", "sub": "Heating & Plumbing", "logo_icon": "flame",
     "trade": "Heating engineers & plumbers", "town": "Swindon", "county": "Wiltshire",
     "phone": "01793 871558", "phone_tel": "01793871558", "email": "sales@archersheating.co.uk",
     "hours": "", "company_line": "Archers Heating & Plumbing Limited · Company no. 08300659"},
    {"title": "Archers Heating & Plumbing – Gas Safe Engineers & Plumbers in Swindon",
     "description": "Domestic heating and plumbing specialists in Swindon. Accredited Worcester Bosch installer and Buy with Confidence member. Boilers, central heating, bathrooms and 24 hour emergency call outs."},
    {"eyebrow": "Swindon · Wiltshire", "h1": "Heating and plumbing,", "h1_accent": "big or small.",
     "lead": "If you’re looking for reliable gas safe engineers and plumbers to tackle anything from fitting a brand new central heating system to fixing a leaky tap, you need look no further than Archers Heating & Plumbing Ltd.",
     "img": ("1650551182991-b07558247564", "Heating pipes and valves")},
    ["Which? Trusted Trader", "Accredited Worcester Bosch installer", "Buy with Confidence member", "Gas Safe registered"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Power flushing", "Landlord safety certificates", "Gas fires", "Gas cookers", "Bathrooms", "Unvented cylinders", "Air conditioning", "24 hour emergency"],
    {"eyebrow": "What we do", "heading": ["Domestic heating", "and plumbing."],
     "intro": "As domestic heating and plumbing specialists, we offer our customers a comprehensive range of services.",
     "items": [
         svc("Boilers", "Gas boiler installations, servicing and repairs. Our installations are always under manufacturer’s warranty.", "flame", "1618840626133-54463084a141", "Close-up of heating pipework"),
         svc("Central heating", "Central heating installation, servicing and repair, radiators and power flushing.", "house", "1776928161455-420d318efbb8", "Radiator in a home"),
         svc("Landlords", "Landlord gas safety certificates and gas safety testing.", "shield"),
         svc("Gas fires & cookers", "Gas fire installation and servicing, and gas cooker installation.", "check"),
         svc("Bathrooms", "Bathroom installation and refurbishment, including accessible bathrooms and showers.", "drop"),
         svc("Emergency call outs", "A 24 hour emergency plumbing service.", "wrench"),
     ]},
    [rev("I have used Archers for years and have always found them to offer a first-class service. They have just fitted a new boiler into my 200 year old cottage. … Two days later and I have a brand new boiler, which is super efficient and all the work is done! I would highly recommend this company to anyone.", "Swindon"),
     rev("Phoned Keith on Friday as my boiler wasn't igniting. He gave me a very reasonable quote, for a Worcester Bosch boiler and told me Mathew would be able to install it on Monday. Mathew arrived on time, explained the workings of the boiler and his schedule of fitting. … Would highly recommend Archers Heating and Plumbing.", "Swindon"),
     rev("Very pleased with the work carried out by Kevin and Matt. The work was as we agreed, at a reasonable price for a high-quality product and installation. Will definitely use Archer’s Heating and Plumbing again for future work and will happily recommend to others looking to replace their boiler or radiators.", "", who="Which? customer")],
    [["New boiler", "flame"], ["Boiler service or repair", "wrench"], ["Central heating", "house"], ["Landlord certificate", "shield"], ["Bathroom", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Archers Heating & Plumbing"),
     {"q": "Do you offer emergency call outs?", "a": "Yes. We offer a 24 hour emergency service on 0788 200 9058."},
     {"q": "How will I be charged?", "a": "All our costs are straightforward and honest. When you book your work with us we will tell you exactly how you will be charged before we start, and our price includes all aspects of the job."},
     {"q": "Are you accredited?", "a": "Yes. We are an accredited Worcester Bosch installer and accredited to Swindon Trading Standards’ Buy with Confidence scheme."},
     QUOTE_FAQ("01793 871558")],
    "Need a heating engineer or plumber?",
    ["Swindon", "Royal Wootton Bassett", "Chippenham", "Wiltshire"],
    ["1618840626133-54463084a141", "1776928161455-420d318efbb8"],
))

# 4. Mcmahon Roofing & Cladding Ltd (Balsall Common, Solihull) --------------------
made.append(lead(
    "mcmahon-roofing", "#1E5AA8",
    {"name": "McMahon Roofing & Cladding", "short": "McMahon", "sub": "Roofing & Cladding", "logo_icon": "roof",
     "trade": "Roofers", "town": "Solihull", "county": "West Midlands",
     "phone": "0121 562 1756", "phone_tel": "01215621756", "email": "mcmahonroofingandcladding@gmail.com",
     "hours": "", "company_line": "McMahon Roofing & Cladding Ltd · Company no. 12538802"},
    {"title": "McMahon Roofing & Cladding – Roofers in Solihull & the West Midlands",
     "description": "Local roofing and cladding specialists across Solihull and the West Midlands. New roofs, flat roofs, repairs, cladding, chimneys and lead work. City & Guilds qualified and fully insured."},
    {"eyebrow": "Solihull · Balsall Common · West Midlands", "h1": "Roofing & cladding", "h1_accent": "professionals.",
     "lead": "Your reputable, local roofing and cladding specialists offering our services throughout the West Midlands. New roofs are our speciality.",
     "img": ("1635424709961-f3a150459ad4", "Two roofers working on a house roof")},
    ["Which? Trusted Trader", "City & Guilds qualified", "Fully insured", "Free quotations"],
    ["New roofs", "Flat roofs", "Roof repairs", "Cladding", "Rubber roofing (EPDM)", "Chimneys", "Lead work", "Roof lights", "Conservatory roof conversions", "Guttering, fascias & soffits", "Emergency roofing"],
    {"eyebrow": "What we do", "heading": ["Every kind of roof,", "big or small."],
     "intro": "From an industrial roof down to a shed roof and everything in-between, in a choice of materials including asphalt, felt, fibreglass, metal and rubber.",
     "items": [
         svc("New roofs", "New roofs are our speciality, including zinc alternative 0.7 steel roofs.", "roof", "1789265176945-f8eda3e598a6", "Dormer windows on a slate roof"),
         svc("Flat roofs", "Flat roofing in felt, fibreglass and rubber (EPDM).", "house", "1632759145351-1d592919f522", "Roofer standing on a roof"),
         svc("Roof repairs", "Roof repairs, plus an emergency roofing service.", "wrench"),
         svc("Cladding", "Cladding for homes and commercial buildings.", "board"),
         svc("Chimneys & lead work", "Chimney work and lead work.", "shield"),
         svc("Conservatories & roof lights", "Converting conservatory roofs, plus skylights and roof lights.", "sparkle"),
     ]},
    [rev("Dave & his team removed and replaced a roof on the rear extension to the house. The work was carried out promptly after quoting a reasonable price. It has been done to a very good standard & Dave has been reliable & quick in communications. The new roof looks great & we are very pleased with it.", "Warwickshire"),
     rev("David fixed some ridge tiles on the roof of our new old victorian terrace which had decayed, also added some vents and replaced some damaged tiles. He and assistant arrived on time, finished within half a day… Obviously takes some pride in his work. Friendly, communicative and competitively priced.", "West Midlands"),
     rev("Replaced flat roof covering and boarding to garage. They came when they said they would and the works were carried out to a high standard within the time estimate given. Courteous throughout. I would recommend this company.", "West Midlands")],
    [["New roof", "roof"], ["Flat roof", "house"], ["Roof repair", "wrench"], ["Cladding", "board"], ["Chimney or lead work", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("McMahon Roofing & Cladding"),
     {"q": "Are you qualified and insured?", "a": "Yes. We are qualified under City & Guilds and the Construction Skills Certification Scheme (CSCS), and we hold all appropriate certificates and insurances."},
     {"q": "Which areas do you cover?", "a": "We offer our services throughout the West Midlands, including Solihull."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 0121 562 1756 or 07496 267851 for free quotations and advice."}],
    "Need a roofer?",
    ["Solihull", "Balsall Common", "West Midlands"],
    ["1789265176945-f8eda3e598a6", "1632759145351-1d592919f522"],
    free_quotes=True,
))

# 5. Goss & Sons Roofing & Building Ltd (Bracknell) -------------------------------
made.append(lead(
    "goss-and-sons", "#B5653A",
    {"name": "Goss & Sons", "short": "Goss & Sons", "sub": "Roofing & Building", "logo_icon": "roof",
     "trade": "Roofers & builders", "town": "Bracknell", "county": "Berkshire",
     "phone": "07845 874442", "phone_tel": "07845874442", "email": "harrygossandsons@outlook.com",
     "hours": "", "company_line": "Goss & Sons Roofing & Building Ltd · Company no. 16027865"},
    {"title": "Goss & Sons – Roofing & Building in Bracknell, Berkshire",
     "description": "Family-run roofing and building business in Bracknell with over 30 years of experience. Roofing, chimney and lead work, brickwork and repointing, extensions, driveways and patios."},
    {"eyebrow": "Bracknell · Berkshire", "h1": "Trusted local builders,", "h1_accent": "30+ years.",
     "lead": "Goss & Sons is a family-run business delivering top-quality brickwork, roofing, paving, carpentry, and more. No job too big or too small.",
     "img": ("1635424824800-692767998d07", "Roofer working on a roof")},
    ["Which? Trusted Trader", "Family-run", "30+ years’ experience", "Free quotes"],
    ["Roofing", "Roof repairs", "Flat roofs", "Chimneys", "Lead work", "Guttering, fascias & soffits", "Home extensions", "Brickwork", "Repointing", "Driveways", "Patios", "Carpentry"],
    {"eyebrow": "What we do", "heading": ["Roofing, brickwork", "and building."],
     "intro": "Customer satisfaction is at the heart of everything we do, and most of our work comes from recommendations.",
     "items": [
         svc("Roofing", "Roof repairs, re-roofs and flat roofs, plus guttering, fascias and soffits.", "roof", "1603517431529-6ba96d7525bb", "Close-up of roof tiles"),
         svc("Chimney & lead work", "Chimney and leadwork repairs.", "shield"),
         svc("Brickwork & repointing", "Brickwork and repointing.", "hammer", "1701850009190-2859ba2aeea6", "Mortar being laid on a brick wall"),
         svc("Home extensions", "From extensions to renovations, we bring your vision to life.", "house"),
         svc("Driveways & patios", "Driveways, patios and paths.", "board"),
         svc("Carpentry & landscaping", "Carpentry and landscaping.", "leaf"),
     ]},
    [rev("I had a small suspected roof leak and called Goss and Sons to ask for advice. They were incredibly helpful over the phone and visited the following day to inspect the roof… The work was carried out the next day to a high standard and throughout the whole job they kept me informed about what they were doing. Overall - exemplary service.", "Berkshire"),
     rev("Called for a quote, Steve came round in 10 minutes, the roof was inspected and an estimate given straight away. I was fitted in the following week. … Work was done efficiently and within estimate. Very responsive and reliable. Friendly and helpful.", "Berkshire"),
     rev("Steve and the team completed the work efficiently and to a high standard. Very reliable, and this firm is to be recommended. Very good communication on the status and scheduling of the work. Thank you.", "Berkshire")],
    [["Roof repair", "roof"], ["Chimney or lead work", "shield"], ["Brickwork", "hammer"], ["Extension", "house"], ["Driveway or patio", "board"], ["Something else", "other"]],
    [WHICH_FAQ("Goss & Sons"),
     {"q": "Are you a family business?", "a": "Yes. Goss & Sons is a trusted family-run business with over 30 years of experience."},
     {"q": "Do you take on small jobs?", "a": "Yes. No job too big or too small."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07845 874442 to request a free quote."}],
    "Got a roof or building job?",
    ["Bracknell", "Berkshire"],
    ["1603517431529-6ba96d7525bb", "1701850009190-2859ba2aeea6"],
    free_quotes=True,
))

# 6. DMD Electrical Installations Limited (Aston Clinton, Aylesbury) --------------
made.append(lead(
    "dmd-electrical", "#C77700",
    {"name": "DMD Electrical Installations", "short": "DMD", "sub": "Electrical", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Aston Clinton", "county": "Buckinghamshire",
     "phone": "07872 613407", "phone_tel": "07872613407", "email": "admin@dmd-electrical.co.uk",
     "hours": "", "company_line": "DMD Electrical Installations Limited · Company no. 10515527"},
    {"title": "DMD Electrical Installations – NICEIC Electricians in Aylesbury & Bucks",
     "description": "Family run, NICEIC Approved electrical contractors with over 15 years in the trade. Domestic, commercial and industrial electrical work, EV chargers, EICRs and lighting across the Home Counties."},
    {"eyebrow": "Aston Clinton · Aylesbury · Bucks", "h1": "Domestic, commercial", "h1_accent": "& industrial electrics.",
     "lead": "DMD Electrical Installations Ltd are a family run business with over 15 years in the trade, working in and around the Home Counties. We pride ourselves on being honest, reliable and providing the highest quality of service.",
     "img": ("1621905251189-08b45d6a269e", "Electrician at work")},
    ["Which? Trusted Trader", "NICEIC Approved Contractor", "Family run", "Over 15 years in the trade"],
    ["Rewiring", "Fuse boards", "EICRs", "Electrical testing", "Landlord certificates", "EV charging points", "LED lighting", "Outdoor lighting", "Emergency lighting", "CCTV", "Alarms", "Smart homes"],
    {"eyebrow": "What we do", "heading": ["Electrical work,", "done properly."],
     "intro": "Each and every job is carried out in a timely and professional manner, ensuring a high standard of finish.",
     "items": [
         svc("Installations & rewiring", "Electrical installations, rewiring, fuse boards, electric showers and outdoor wiring.", "bolt", "1635335874521-7987db781153", "Neatly wired fuse box"),
         svc("Testing & EICRs", "Electrical testing, electrical installation condition reports (EICRs) and landlord safety certificates.", "check", "1758101755915-462eddc23f57", "Electrician testing a panel with a multimeter"),
         svc("Repairs & emergencies", "Electrical repairs and an electrical emergency service.", "wrench"),
         svc("EV charging points", "Electric vehicle charging point installation.", "car"),
         svc("Lighting", "LED lighting and upgrades, outdoor lighting, and emergency lighting with annual testing.", "bulb"),
         svc("Security & smart homes", "CCTV, alarms, electric gates and smart homes.", "shield"),
     ]},
    [rev("Dan did an EICR on our recently purchased old house, which was very comprehensive. We were impressed by his knowledge, reliability and professionalism. What really stood out was his ability to explain the issues clearly. We've used many different electrical contractors in the past but Dan is definitely the best so far. We thought his pricing was fair.", "Buckinghamshire"),
     rev("DMD electrical explained everything very clearly, about my new EV charging station from the first moment we discussed it. The quote was clear and well laid out. The installation of my charging station went smoothly, exactly as explained and planned, and I am extremely happy with the result. Dan was a pleasure to deal with at all stages.", "Buckinghamshire"),
     rev("Both Dan and Fabian were efficient, knowledgeable and respectful. Arrived when they said they would, carried out works to a high standard, no mess and ensured I was happy with the work before leaving. I would definitely recommend them and will use them going forward for any electrical work", "Buckinghamshire")],
    [["Rewiring", "bolt"], ["Fuse board", "shield"], ["EICR or testing", "check"], ["EV charger", "car"], ["Lighting", "bulb"], ["Something else", "other"]],
    [WHICH_FAQ("DMD Electrical Installations"),
     {"q": "Are you NICEIC approved?", "a": "Yes. We are proud to be NICEIC Approved Contractors, giving you peace of mind when we are working in your home or workplace."},
     {"q": "Which areas do you cover?", "a": "We're based in Aston Clinton, near Aylesbury, and work in and around the Home Counties."},
     {"q": "Do you install EV chargers?", "a": "Yes. We install electric vehicle charging points."},
     QUOTE_FAQ("07872 613407")],
    "Need an electrician?",
    ["Aston Clinton", "Aylesbury", "Buckinghamshire", "Home Counties"],
    ["1635335874521-7987db781153", "1758101755915-462eddc23f57"],
))

# 7. Renew Your House UK Ltd (Maidenhead) -----------------------------------------
made.append(lead(
    "renew-your-house", "#2E7D32",
    {"name": "Renew Your House", "short": "Renew", "sub": "Your House", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Maidenhead", "county": "Berkshire",
     "phone": "07460 918191", "phone_tel": "07460918191", "email": "ionel.vitalie@gmail.com",
     "hours": "", "company_line": "Renew Your House UK Ltd · Company no. 10949644"},
    {"title": "Renew Your House – Painter & Decorator in Maidenhead, Berkshire",
     "description": "Internal and external decorating, refurbishment, plastering, tiling, kitchens and bathrooms. Over 25 years of experience, fully insured, covering Maidenhead, High Wycombe, Windsor and Berkshire."},
    {"eyebrow": "Maidenhead · Windsor · High Wycombe", "h1": "Committed to superior", "h1_accent": "quality and results.",
     "lead": "Based in Maidenhead, Renew Your House specialises in all aspects of internal and external decorating, with over 25 years of experience. Fully insured, time-served and reliable.",
     "img": ("1562259949-e8e7689d7828", "Paint roller on a freshly painted wall")},
    ["Which? Trusted Trader", "Over 25 years’ experience", "Fully insured", "Time-served decorator"],
    ["Interior decorating", "Exterior decorating", "Wallpaper", "Plastering", "Rendering", "Refurbishment", "Kitchen fitting", "Bathroom refurbishment", "Tiling", "Commercial decorating"],
    {"eyebrow": "What we do", "heading": ["Decorating and", "full refurbishment."],
     "intro": "An experienced professional team providing full refurbishment and property maintenance services to residential and commercial premises.",
     "items": [
         svc("Interior & exterior decorating", "All aspects of internal and external decorating, whether using designer paints or your own paint.", "brush", "1693985120993-e9b203ce7631", "Decorator painting a wall"),
         svc("Wallpaper", "High quality wallpaper hanging.", "board"),
         svc("Plastering & rendering", "Plastering and rendering.", "hammer"),
         svc("Refurbishment", "Full refurbishment and property maintenance for homes and commercial premises.", "house", "1652829069862-87874e119527", "Paint roller close-up"),
         svc("Kitchens & bathrooms", "Kitchen fitting and worktops, and bathroom refurbishment.", "drop"),
         svc("Tiling", "Bathroom, kitchen and floor tiling.", "sparkle"),
     ]},
    [rev("We had our house painted & decorated by these extremely professional chaps. They said the job would be finished in 10 days and it was! Very friendly, honest,likeable, and hardworking.. We would strongly recommend them..", "Buckinghamshire"),
     rev("Very pleased with the high standard of work completed recently by Vitalie and his team. Redecoration of hall stairs landing cloakroom lounge and dining room. He also supplied and fitted replacement door handles which was not easy but look great. Very tidy, furniture well protected and hardworking. It was a pleasure getting to know you all, many thanks Vitalie.", "Buckinghamshire"),
     rev("Vitalie has been working at our house for several weeks this summer doing internal and external redecorations and we have found him to be reliable, hard-working and professional. … We are very pleased with the standard of work and would be happy to recommend his services.", "Oxfordshire")],
    [["Interior decorating", "brush"], ["Exterior decorating", "house"], ["Wallpaper", "board"], ["Plastering", "hammer"], ["Kitchen or bathroom", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Renew Your House"),
     {"q": "Which areas do you cover?", "a": "Maidenhead, High Wycombe, Windsor, Berkshire and the surrounding areas."},
     {"q": "Are you insured?", "a": "Yes. We are a fully insured, time-served, professional decorator."},
     {"q": "Do you work on commercial properties?", "a": "Yes. We have experience working on commercial properties, public houses, schools, hotels, offices, nursing and care homes, running both large and small contracts."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07460 918191 for a free estimate."}],
    "Planning to redecorate?",
    ["Maidenhead", "Windsor", "High Wycombe", "Berkshire"],
    ["1693985120993-e9b203ce7631", "1652829069862-87874e119527"],
    free_quotes=True,
))

# 8. CTL & Son Building Services Ltd (Countesthorpe, Leicester) --------------------
made.append(lead(
    "ctl-and-son", "#D35400",
    {"name": "CTL & Son Building Services", "short": "CTL & Son", "sub": "Building Services", "logo_icon": "flame",
     "trade": "Stoves, plumbing & building", "town": "Countesthorpe", "county": "Leicestershire",
     "phone": "07958 069029", "phone_tel": "07958069029", "email": "chris@ctlsonbuildingservices.com",
     "hours": "", "company_line": "CTL & Son Building Services Ltd · Company no. 16040225"},
    {"title": "CTL & Son Building Services – Stoves, Plumbing & Building in Leicester",
     "description": "Wood burning and multi fuel stoves, plumbing, building work, driveways and patios in Leicester and Leicestershire."},
    {"eyebrow": "Countesthorpe · Leicester · Leicestershire", "h1": "Stoves, plumbing", "h1_accent": "and building work.",
     "lead": "Wood burning and multi fuel stoves, plumbing, building work, driveways and patios in Leicester and the Midlands.",
     "img": ("1697807713050-b0e7d00956a2", "Living room with a wood burning stove")},
    ["Which? Trusted Trader", "Wood burning stoves", "Plumbing", "Free estimates"],
    ["Wood burning stoves", "Multi fuel stoves", "Log burners", "Plumbing", "Emergency plumbing", "Leak detection", "Unvented cylinders", "Water softeners", "Porches", "Basement conversions", "Driveways", "Patios", "Resin bound stone"],
    {"eyebrow": "What we do", "heading": ["Stoves, plumbing", "and building."],
     "intro": "Stoves, plumbing, building work and driveways across Leicester and Leicestershire.",
     "items": [
         svc("Wood burning & multi fuel stoves", "Wood burning and multi fuel stoves and log burners, supplied and installed.", "flame", "1696986951858-05c9ae004463", "Fireplace in a living room"),
         svc("Plumbing", "Plumbing, emergency plumbing services and leak detection.", "drop", "1507647185148-e27abccb6be5", "Plumbing tools"),
         svc("Cylinders & softeners", "Unvented cylinder and water softener installation and maintenance.", "wrench"),
         svc("Building work", "Porches, canopies, basement conversions and basement waterproofing.", "hammer"),
         svc("Driveways & patios", "Driveway and patio installation, natural stone and resin bound surfacing.", "board"),
         svc("Building management", "Building construction management for your project.", "house"),
     ]},
    [rev("Chris came promptly to resolve an issue I faced with my hot water tap. He was extremely knowledgeable and rectified the issue in a timely manner, leaving me with a fully functioning tap! He also went above and beyond to sort out another issue with my flush, which had been outstanding for some time of his own accord and I cannot recommend him enough! You won't be disappointed!", "Leicestershire"),
     rev("Chris has re done my kitchen and bathroom for me and I am absolutely delighted with his work. Would definitely recommend and use in the future. He takes pride in his work and I know he won’t cut corners. Very reliable and trust worthy. Thank you", "Leicester"),
     rev("We had a blocked drain pipe in the kitchen. I contacted Chris on Saturday hoping to book him to come over the next few days. He offered to come the very next day, Sunday, and on arriving quickly diagnosed the fault, put it right, and gave us the means to stop it happening again. Reasonably priced. We were very pleased.", "Northamptonshire")],
    [["Stove or log burner", "flame"], ["Plumbing", "drop"], ["Cylinder or softener", "wrench"], ["Building work", "hammer"], ["Driveway or patio", "board"], ["Something else", "other"]],
    [WHICH_FAQ("CTL & Son Building Services"),
     {"q": "Do you install log burners?", "a": "Yes. We supply and install wood burning and multi fuel stoves."},
     {"q": "Do you do plumbing?", "a": "Yes, including emergency plumbing and leak detection."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07958 069029 for a free estimate."}],
    "Planning a new stove or need a plumber?",
    ["Countesthorpe", "Leicester", "Leicestershire"],
    ["1696986951858-05c9ae004463", "1507647185148-e27abccb6be5"],
    free_quotes=True,
))

print("\n".join(made))
