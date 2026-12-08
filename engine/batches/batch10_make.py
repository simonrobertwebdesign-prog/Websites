"""Write engine/data/<slug>.json for batch 10 of preview leads (8 Dec 2026).

10 new leads from the scheduled evening run (fired 8 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1701850009190-2859ba2aeea6": ("Solømen", "solomen"),
    "1730991568658-ad8638395a9e": ("Paul Yarnell", "the_knurled_project"),
    "1660330589693-99889d60181e": ("Raze Solar", "razesolar"),
    "1504972090022-6edb81e4e534": ("Federica Giusti", "federicagiusti"),
    "1758101755915-462eddc23f57": ("Toolmash Expo", "toolmash"),
    "1676210134190-3f2c0d5cf58d": ("Timur Shakerzianov", "shaker_jpg"),
    "1584622650111-993a426fbf0a": ("Lotus Design N Print", "lotusdnp"),
    "1605357625516-575fec3e086b": ("Matt Seymour", "mattseymour"),
    "1790757895908-e82ce11dfebe": ("Phil Hearing", "philhearing"),
    "1605450099279-533bd3ce379a": ("ROCCO STOPPOLONI", "sstoppo"),
    "1726589004565-bedfba94d3a2": ("Christer Lässman", "lassman"),
    "1518736346281-76873166a64a": ("Michael Jasmund", "jasmund"),
    "1777984947115-05de206fd91d": ("Ries Bosch", "ries_bosch"),
    "1566515610329-94f02c3707d6": ("Martin Sepion", "martin_sepion"),
    "1692890659047-079b769ee3e6": ("Brett Jordan", "brett_jordan"),
    "1593786267440-550458cc882a": ("Brett Jordan", "brett_jordan"),
    "1711098256574-7b497260cdc9": ("Elise Brown", "elise_flauntdigital"),
    "1601042860368-debed90085e0": ("Daniel Janzen", "paladin_community"),
    "1703868669362-562283170216": ("William Warby", "wwarby"),
    "1717749874408-e2bba52259ff": ("Madeline Liu", "madeline_sd"),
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

# 1. Willmont Building Services Limited (Ludgershall, Andover) ----------------------
made.append(lead(
    "willmont-building", "#8A4B2A",
    {"name": "Willmont Building Services", "short": "Willmont", "sub": "Building Services", "logo_icon": "house",
     "trade": "Builders", "town": "Ludgershall", "county": "Wiltshire",
     "phone": "01264 790500", "phone_tel": "01264790500", "email": "office@willmontbuilding.co.uk",
     "hours": "", "company_line": "Willmont Building Services Limited · Company no. 08248798"},
    {"title": "Willmont Building Services – Builders in Ludgershall, near Andover",
     "description": "An established building and construction company in Ludgershall (Andover), carrying out building and maintenance work for domestic, commercial and local authority customers across parts of Wiltshire, Hampshire and Berkshire."},
    {"eyebrow": "Ludgershall · Andover · Wiltshire", "h1": "Building and maintenance,", "h1_accent": "to a high standard.",
     "lead": "An established building and construction company based in Ludgershall (Andover), offering an extensive range of construction and maintenance services within a 20 mile radius.",
     "img": ("1701850009190-2859ba2aeea6", "Builder spreading mortar on a brick wall")},
    ["Which? Trusted Trader", "Domestic & commercial", "Local authority work", "Within a 20 mile radius"],
    ["Building work", "Maintenance", "Brickwork", "Carpentry", "Decorating", "Plastering", "Kitchens", "Bathrooms", "Plumbing", "Electrics", "Roofing", "Fencing", "Patios & driveways"],
    {"eyebrow": "What we do", "heading": ["All types of building", "and maintenance work."],
     "intro": "We carry out all types of building and maintenance work for domestic, commercial and local authority customers.",
     "items": [
         svc("Building work", "Building, bricklaying, groundwork and plastering.", "house"),
         svc("Kitchens & bathrooms", "Kitchen fitting, bathroom fitting and tiling.", "drop", "1730991568658-ad8638395a9e", "Modern fitted kitchen with grey units and an island"),
         svc("Decorating", "Painting and decorating, inside and out.", "brush"),
         svc("Carpentry", "Carpentry, doors, cabinet making and bedroom fitting.", "hammer"),
         svc("Plumbing, heating & electrics", "Plumbing, boilers and central heating, and electrical work.", "flame"),
         svc("Outside", "Roofing, fencing, patios, driveways and landscaping.", "roof"),
     ]},
    [rev("I have dealt with Sean Willmont for 6 years since I moved into my new house. Since then he has been my go-to person for every issue be it interior decorating, exterior decorating, renovation, and general maintenance. His service is quite outstanding, the quality of his people is excellent and I cannot sing his praises highly enough. A joy to work with and I trust him 100%", "", "Which? Trusted Traders Consumer"),
     rev("I had a total reburbishment of an old fashioned 1970 terraced house. A whole team with different skills were sent by Willmonts to complete the project with Mick as the project manager on site. … Then the whole house decorated throughout with carpets and flooring all completed on time for our removal date. Each and every one of the team worked together to make the whole experience a total joy for me and to turn an ordinary house into a dream home.", "", "Which? Trusted Traders Consumer"),
     rev("I have used Willmont Building Services Ltd for at least 10 years in my previous property and now in my current home, a cottage which is over 200 years old. … Each and every job has been carried out superbly. Everyone was always on time at the start of the day and at the end of each day they cleaned and tidied up the area they were working in. … They are honest, trustworthy, reliable and I couldn't recommend them more highly.", "", "Which? Trusted Traders Consumer")],
    [["Building work", "house"], ["Kitchen or bathroom", "drop"], ["Decorating", "brush"], ["Carpentry", "hammer"], ["Roofing", "roof"], ["Something else", "other"]],
    [WHICH_FAQ("Willmont Building Services"),
     {"q": "Which areas do you cover?", "a": "We work within a 20 mile radius of Ludgershall, covering parts of Wiltshire, Hampshire and Berkshire."},
     {"q": "Who do you work for?", "a": "We carry out all types of building and maintenance work for domestic, commercial and local authority customers."},
     QUOTE_FAQ("01264 790500")],
    "Planning a building project?",
    ["Ludgershall", "Tidworth", "Andover", "Amesbury", "Salisbury", "Devizes", "Marlborough", "Newbury"],
    ["1730991568658-ad8638395a9e"],
))

# 2. Kendrick Electrical Services Ltd (Bicester) -------------------------------------
made.append(lead(
    "kendrick-electrical", "#1E5AA8",
    {"name": "Kendrick Electrical Services", "short": "Kendrick", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Bicester", "county": "Oxfordshire",
     "phone": "07519 600511", "phone_tel": "07519600511", "email": "kendrickelectrical@aol.com",
     "hours": "", "company_line": "Kendrick Electrical Services Ltd · Company no. 11869087"},
    {"title": "Kendrick Electrical Services – Electrician in Bicester, Oxfordshire",
     "description": "An independent company specialising in bespoke electrical solutions for domestic projects, from specialist lighting to full rewires. NIC accredited, working across Oxfordshire and Buckinghamshire."},
    {"eyebrow": "Bicester · Oxfordshire", "h1": "Bespoke electrical work,", "h1_accent": "lighting to rewires.",
     "lead": "We are an independent company specialising in bespoke electrical solutions for a wide range of domestic projects, from specialist lighting to full rewires. We take your ideas and bring them into reality whilst consulting you at every step of the way.",
     "img": ("1660330589693-99889d60181e", "Electrician working on an electrical panel")},
    ["Which? Trusted Trader", "NIC accredited", "BS 7671 18th edition", "Fully insured"],
    ["Rewiring", "Fuse boards", "Electrical installations", "Electrical repairs", "Electrical testing", "Electric showers", "Outdoor electrics", "Specialist lighting", "Emergency call-outs"],
    {"eyebrow": "What we do", "heading": ["Electrical work", "for your home."],
     "intro": "From specialist lighting to full rewires, with a great personal service at every step.",
     "items": [
         svc("Rewiring", "Full rewires, carried out to the latest wiring regulations.", "bolt"),
         svc("Fuse boards", "Fuse board upgrades and replacements.", "shield"),
         svc("Lighting", "Specialist lighting for your home.", "bulb", "1504972090022-6edb81e4e534", "Warm pendant lights hanging from a ceiling"),
         svc("Testing", "Electrical testing services, including EICRs.", "search"),
         svc("Repairs & emergencies", "Electrical repairs and emergency call-outs.", "clock"),
         svc("Showers & outdoor", "Electric showers and outdoor electrical wiring.", "drop"),
     ]},
    [rev("Kieran worked on the electrics for our new heated kitchen floor. He was very professional, prompt, polite efficient and tidy. He worked with minimum fuss and identified an issue when testing the installation (Not related to his work). This resulted in us asking for some additional work (replacing the main switch board) which he completed to a very high standard and now ensures we have additional capacity for any future electrical work. I would certainly recommend Kieran highly to anyone who needs a good, reliable electrician.", "Buckinghamshire"),
     rev("Our place needed an EICR, a new fuse-board and several other electrical fixes. Kieran was very clear with his communication, and always arrived on time when he was working at the house, everything was completed to a very high standard, and on-time! we're confidence in the quality of the work, and would definitely have him back for any future projects.", "Hertfordshire"),
     rev("It’s safe to say the electrics in our new property were a bit of a nightmare, however Kieran went above and beyond for us throughout our renovation process. Our options were made clear to us at every stage and Kieran was always on hand to answer any of our questions and was incredibly accommodating. … I can’t recommend him enough and we will certainly work with him again in the future.", "Buckinghamshire")],
    [["Rewire", "bolt"], ["Fuse board", "shield"], ["Lighting", "bulb"], ["Testing / EICR", "search"], ["Repair", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("Kendrick Electrical Services"),
     {"q": "Are you accredited?", "a": "Yes. We are fully compliant with the latest version of BS7671 18th edition and are NIC accredited."},
     {"q": "Are you insured?", "a": "Yes. We are fully insured to carry out all works that we undertake."},
     {"q": "Which areas do you cover?", "a": "Oxfordshire, Buckinghamshire and West / Central London."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07519 600511 for a free quote."}],
    "Need an electrician?",
    ["Bicester", "Oxfordshire", "Buckinghamshire", "Berkshire", "West London", "Central London"],
    ["1504972090022-6edb81e4e534"],
    free_quotes=True,
))

# 3. Maytrics Limited (Blackwater, Surrey) -------------------------------------------
made.append(lead(
    "maytrics", "#0F6E6E",
    {"name": "Maytrics", "short": "Maytrics", "sub": "Electrical", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Blackwater", "county": "Surrey",
     "phone": "01252 266277", "phone_tel": "01252266277", "email": "info@maytrics.co.uk",
     "hours": "", "company_line": "Maytrics Limited · Company no. 09355194"},
    {"title": "Maytrics – Electricians in Blackwater, Surrey",
     "description": "NICEIC Approved Contractors based in Blackwater, Surrey, carrying out domestic and commercial electrical work across Berkshire, Hampshire and Surrey."},
    {"eyebrow": "Blackwater · Surrey", "h1": "Safe, professional", "h1_accent": "electrical work.",
     "lead": "Hi, I’m Darren. I started my electrical apprenticeship straight from school and have over 20 years’ experience in the industry. Since establishing Maytrics in 2015, the business has grown through repeat customers and recommendations.",
     "img": ("1758101755915-462eddc23f57", "Electrician testing a panel with a multimeter")},
    ["Which? Trusted Trader", "NICEIC Approved Contractor", "City & Guilds qualified", "DBS checked"],
    ["Fault finding", "Consumer unit upgrades", "EICRs", "Rewires", "Electric showers", "EV charging", "Outdoor electrics", "Landlord certificates", "Repairs"],
    {"eyebrow": "What we do", "heading": ["Domestic and commercial", "electrical work."],
     "intro": "Whether it’s a small repair, fault finding, consumer unit upgrade, EICR or complete rewire, we take pride in clear communication and professional workmanship.",
     "items": [
         svc("Repairs & fault finding", "Small repairs, fault finding and electrical emergencies.", "wrench"),
         svc("Consumer units", "Fuse board and consumer unit upgrades.", "shield"),
         svc("EICRs & certificates", "Electrical testing, EICRs and landlord safety certificates.", "search"),
         svc("Rewires & installations", "Complete rewires and new electrical installations.", "bolt"),
         svc("Showers & EV charging", "Electric showers and electric vehicle charging points.", "car"),
         svc("Outdoor electrics", "Outdoor electrical wiring.", "bulb"),
     ]},
    [rev("I was very pleased with the work that Darren and his apprentice did in installing ceiling lights in a house I moved into recently. Darren was easy to get hold of and kept me informed of when they would arrive. They worked efficiently and in a friendly manner. I was happy with the price quoted, considering the level of qualifications, dbs check, and being a Which recommended provider.", "Hampshire"),
     rev("Nice job - fixed my wall lights. Professional, quiet, tidy, quick work. Efficient booking system. Helpfully notified me in advance of arrival. Darren discovered I had an extra light switch outside the room as well as inside - useful on dark evenings... V pleased to see he has an apprentice too. Absolutely recommend 100%.", "Hampshire"),
     rev("Darren replaced our smoke / heat detectors and installed an extraction fan. The initial quote came in quickly and when the work was done Darren and his apprentice were tidy, polite and completed the work as per the quote. Perfect job!", "Berkshire")],
    [["Repair / fault", "wrench"], ["Consumer unit", "shield"], ["EICR", "search"], ["Rewire", "bolt"], ["EV charger", "car"], ["Something else", "other"]],
    [WHICH_FAQ("Maytrics"),
     {"q": "Who will do the work?", "a": "Our team is Darren, an apprentice and, where required, trusted subcontractors."},
     {"q": "Are you accredited?", "a": "Yes. We are NICEIC Approved Contractors, Which? Trusted Traders, City & Guilds qualified, DBS checked and fully insured."},
     {"q": "Which areas do you cover?", "a": "Based in Blackwater, Surrey, we cover Berkshire, Hampshire and Surrey."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01252 266277 for a free, no-obligation quote."}],
    "Need an electrician?",
    ["Blackwater", "Camberley", "Sandhurst", "Yateley", "Farnborough", "Fleet", "Crowthorne", "Wokingham"],
    [],
    free_quotes=True,
))

# 4. Huckin & Co Ltd (Kidlington, Oxfordshire) ---------------------------------------
made.append(lead(
    "huckin-and-co", "#2F5D3A",
    {"name": "Huckin & Co", "short": "Huckin & Co", "sub": "Plumbing, Heating & Construction", "logo_icon": "flame",
     "trade": "Plumbing, heating & building", "town": "Kidlington", "county": "Oxfordshire",
     "phone": "07460 177744", "phone_tel": "07460177744", "email": "huckinandco@gmail.com",
     "hours": "", "company_line": "Huckin & Co Ltd · Company no. 13349318"},
    {"title": "Huckin & Co – Plumbing, Heating & Building in Kidlington, Oxfordshire",
     "description": "A plumbing & heating and construction company covering the whole of Oxfordshire, carrying out anything from tap changes to loft conversions for domestic and business customers."},
    {"eyebrow": "Kidlington · Oxfordshire", "h1": "From tap changes", "h1_accent": "to loft conversions.",
     "lead": "A plumbing & heating and construction company that cares about what they do. We always ensure all work is carried out to the best of our ability and to the highest of British Standards.",
     "img": ("1676210134190-3f2c0d5cf58d", "Plumber fixing a wall-mounted water heater")},
    ["Which? Trusted Trader", "Covering all of Oxfordshire", "Plumbing & heating", "Construction"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Underfloor heating", "Power flushing", "Unvented cylinders", "Bathrooms", "Wet rooms", "Kitchens", "LPG", "Drainage"],
    {"eyebrow": "What we do", "heading": ["Plumbing, heating", "and building."],
     "intro": "We specialise in all aspects of plumbing, heating and construction, with competitive prices for both businesses and domestic customers.",
     "items": [
         svc("Boilers", "Boiler installation, servicing and repair.", "flame"),
         svc("Central heating", "Radiators, central heating systems, underfloor heating and power flushing.", "house"),
         svc("Bathrooms & wet rooms", "Bathroom installation and refurbishment, and wet rooms.", "drop", "1584622650111-993a426fbf0a", "Modern bathroom with a shower and vanity unit"),
         svc("Kitchens", "Kitchen installation and refurbishment.", "board"),
         svc("Gas & emergencies", "Gas safety testing, gas cookers and fires, and emergency plumbing.", "shield"),
         svc("Construction", "Building work, from small jobs to loft conversions.", "hammer"),
     ]},
    [rev("Zac & Co installed a toilet and basin in the tiniest of cupboards in a loft extension. What they did was ingenious - and the work was of the highest standard. … The whole team pull together really well - and Zac is always hands-on when needed. He's one of the few builders I've used who will answer a text or email within hours. I can't recommend them highly enough.", "Oxfordshire"),
     rev("I am very impressed by the quality of work, the reliability and ease of communication by Zak and Matt. I valued their creative input as well. I will recommend them without hesitation.", "Oxfordshire"),
     rev("We have used Zac for several jobs over the past few years including boiler service. … The work was fairly priced, completed on time and exactly as promised. … Work done entirely to our satisfaction and they cleaned up after they had finished. He is just what we are looking for in a tradesman and we shall certainly use him again.", "Oxfordshire")],
    [["Boiler", "flame"], ["Heating", "house"], ["Bathroom", "drop"], ["Kitchen", "board"], ["Building work", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Huckin & Co"),
     {"q": "Which areas do you cover?", "a": "We cover the whole of Oxfordshire."},
     {"q": "Do you work for businesses too?", "a": "Yes. We offer competitive prices to cater both to businesses and domestic customers."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07460 177744 for a free no-obligation quote."}],
    "Need a plumber or builder?",
    ["Kidlington", "Oxford", "Bicester", "Oxfordshire"],
    ["1584622650111-993a426fbf0a"],
    free_quotes=True,
))

# 5. Bryan Loveday Services Limited (Warminster, Wiltshire) --------------------------
made.append(lead(
    "bryan-loveday", "#9C3B1B",
    {"name": "Bryan Loveday Services", "short": "Bryan Loveday", "sub": "Stoves, Chimneys & Roofing", "logo_icon": "flame",
     "trade": "Stove installers, chimney sweeps & roofers", "town": "Warminster", "county": "Wiltshire",
     "phone": "01985 301104", "phone_tel": "01985301104", "email": "enquiries@bryanlovedayservicesltd.co.uk",
     "hours": "", "company_line": "Bryan Loveday Services Limited · Company no. 09125796"},
    {"title": "Bryan Loveday Services – Stoves, Chimneys & Roofing in Warminster, Wiltshire",
     "description": "Chimney and roofing specialists, solid fuel suppliers and installers, with a showroom of wood burning and multi-fuel stoves on Crusader Park in Warminster, Wiltshire."},
    {"eyebrow": "Warminster · Wiltshire", "h1": "Stoves, chimneys", "h1_accent": "and roofing.",
     "lead": "We are a chimney and roofing specialist, solid fuel supplier and installers, with a showroom displaying a range of wood burning and multi-fuel stoves on Crusader Park in Warminster.",
     "img": ("1605357625516-575fec3e086b", "Black wood burning stove next to a brick wall")},
    ["Which? Trusted Trader", "HETAS registered installers", "Institute of Chimney Sweeps members", "Started in 2009"],
    ["Wood burning stoves", "Multi-fuel stoves", "Stove installation", "Chimney sweeping", "Chimney lining", "Roofing", "Flat roofing", "Rubber roofing", "Lead work", "Guttering", "Building work"],
    {"eyebrow": "What we do", "heading": ["Stoves, chimneys,", "roofs and more."],
     "intro": "From chimney sweeping and stove installation to a complete new roof, plus general building services.",
     "items": [
         svc("Stove showroom", "Our showroom on Crusader Park is kept warm with live stoves, and there is a range of accessories to support the stoves.", "flame"),
         svc("Stove installation", "Wood burning and multi-fuel stoves fitted by HETAS registered installers.", "house"),
         svc("Chimneys", "Chimney sweeping, chimney liners and chimney building.", "brush", "1790757895908-e82ce11dfebe", "Red brick chimney stack on a house"),
         svc("Roofing", "A comprehensive roofing service, from single tile replacement to a complete new build.", "roof", "1605450099279-533bd3ce379a", "Close-up of brown clay roof tiles"),
         svc("Flat roofing", "The Techno rubber roof system, supplied in most cases as a single piece with no joints. Insulation can be fitted too.", "shield"),
         svc("Building services", "Extensions, conversions, plastering and decorating.", "hammer"),
     ]},
    [rev("Having had to use another alleged roofer after relatively minor pre-Christmas storm damage, we received several quotes from another roofer who cited ridge tile seepage with an appropriate quote. I turned to Bryan's company to seek a second opinion. After using a drone and visiting the property, he found minimal damage and certainly none that needed immediate or expensive attention. Despite my offer, he declined to bill for the work carried out. Great to find an honest and trustworthy local tradesman.", "Wiltshire"),
     rev("We chose our wood burner from Bryan Loveday. Nigel was very helpful when deciding on which one to get. Bryan fitted it a couple of days ago. Excellent work - very professional and friendly team. Bryan obviously takes great pride in his work. Would have no hesitation in recommending this company. thank you very much to all at Lovedays.", "Wiltshire", "Carol and Martin in Wiltshire"),
     rev("After experiencing flue problems with my 25year old wood burner I approached Bryan Loveday along with two other companies to address the problem and quote for the work to remedy the issues. … The team went to great lengths to protect my property and carried out all of the work in a very professional manner. The work included relining the chimney, installing flue insulation, and a new wood burning stove to HETAS standards. The work was completed on time and on budget. … Excellent customer service and a great work force makes this trader stand out.", "Wiltshire")],
    [["Stove", "flame"], ["Chimney sweep", "brush"], ["Roofing", "roof"], ["Flat roof", "shield"], ["Building work", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Bryan Loveday Services"),
     {"q": "Can I see the stoves first?", "a": "Yes. We have a showroom displaying a range of wood burning and multi-fuel stoves on Crusader Park in Warminster, Wiltshire, kept warm with live stoves."},
     {"q": "Are you HETAS registered?", "a": "Yes. Our team are certified and registered HETAS installers and members of the Institute of Chimney Sweeps (ICS). Bryan is also a member of the National Association of Chimney Sweeps (NACS), and Nigel, our surveyor, is a Registered HETAS Retailer."},
     {"q": "How long have you been going?", "a": "The business started in 2009 with Bryan providing a chimney sweeping and general household maintenance service. Nigel joined in 2014."},
     QUOTE_FAQ("01985 301104")],
    "Thinking about a stove or a new roof?",
    ["Warminster", "Wiltshire", "Somerset", "Dorset", "Hampshire"],
    ["1790757895908-e82ce11dfebe", "1605450099279-533bd3ce379a"],
))

# 6. MRB Roofing Ltd (Stevenage, Hertfordshire) --------------------------------------
made.append(lead(
    "mrb-roofing", "#B23A2E",
    {"name": "MRB Roofing", "short": "MRB", "sub": "Roofing", "logo_icon": "roof",
     "trade": "Roofers", "town": "Stevenage", "county": "Hertfordshire",
     "phone": "07971 360744", "phone_tel": "07971360744", "email": "michael.borrill@yahoo.co.uk",
     "hours": "", "company_line": "MRB Roofing Ltd · Company no. 07554082"},
    {"title": "MRB Roofing – Roofers in Stevenage, Hertfordshire",
     "description": "Established in 2003 by Michael Borrill. Roofing teams serving Stevenage, Hatfield, St Albans, Potters Bar, Welwyn Garden City, Essex, North London and the surrounding areas."},
    {"eyebrow": "Stevenage · Hertfordshire", "h1": "Tried and trusted", "h1_accent": "roofing since 2003.",
     "lead": "We are dedicated to old fashioned customer service and the application of tried and trusted roofing methods to give you complete peace of mind when it comes to your property.",
     "img": ("1726589004565-bedfba94d3a2", "Roofer at work on a house roof")},
    ["Which? Trusted Trader", "Established in 2003", "SMAS approved", "Free quotations"],
    ["Roofing", "Tiling", "Flat roofing", "Rubber roofing", "Chimneys", "Guttering", "Fascias & soffits", "Velux windows", "Emergency roofing"],
    {"eyebrow": "What we do", "heading": ["Roofing services,", "small or large."],
     "intro": "MRB Roofing Ltd offer a range of services to suit all our roofing customers, with quality aftercare for all projects, small or large.",
     "items": [
         svc("Roofing", "New tiling, roof replacement and roof repairs.", "roof", "1518736346281-76873166a64a", "Dark grey roof tiles in sunlight"),
         svc("Flat & rubber roofing", "Flat roofing, including rubber roofing.", "shield"),
         svc("Chimneys", "Chimney repairs.", "house"),
         svc("Guttering, fascias & soffits", "Guttering, downpipes, fascias and soffits.", "drop"),
         svc("Velux & skylights", "Roof windows and skylights.", "sparkle"),
         svc("Emergency roofing", "An emergency roofing service.", "clock"),
     ]},
    [rev("Michael has done all the roofing jobs for my family for more than 10 years. The latest work included new tiling, chimney repairs, guttering, soffits and fascias. … The reason that I rate MRB roofing is that Michael is so helpful, reliable and honest and he really does try to provide the best value for money and experience for his customers.", "Hertfordshire"),
     rev("I would highly recommend MRB Roofing. They delivered a very professional and efficient service to repair my extension roof. They attended to quote when they said they would, forwarded a quote very quickly and explained exactly what they intended to do. … I would heartily recommend them.", "Hertfordshire"),
     rev("We had a relatively small job involving the replacement of a downpipe which included a spur to a water butt. It was the sort of job which many tradesmen would not have taken on because it was so small. MRB Roofing responded quickly to our enquiry and Michael came out to assess what needed to be done. … MRB could not have been more helpful and the work they did was excellent.", "Hertfordshire")],
    [["Roof repair", "roof"], ["New roof", "house"], ["Flat roof", "shield"], ["Chimney", "check"], ["Guttering", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("MRB Roofing"),
     {"q": "How long have you been going?", "a": "MRB Roofing Ltd was established in 2003 by Michael Borrill, who started out in London as a trainee apprentice for one of the oldest roofing companies in London at the time."},
     {"q": "Which areas do you cover?", "a": "Our roofing teams serve Hertfordshire (Stevenage, Hatfield, St Albans, Potters Bar and Welwyn Garden City), Essex, North London and all surrounding areas."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07971 360744. We're here to help you with a no-obligation free quotation."}],
    "Need a roofer?",
    ["Stevenage", "Hatfield", "St Albans", "Potters Bar", "Welwyn Garden City", "Essex", "North London"],
    ["1518736346281-76873166a64a"],
    free_quotes=True,
))

# 7. Amastic Roofing, Building & Scaffolding Services Ltd (North London / Essex) -----
made.append(lead(
    "amastic", "#33475B",
    {"name": "Amastic Roofing & Building", "short": "Amastic", "sub": "Roofing, Building & Scaffolding", "logo_icon": "roof",
     "trade": "Roofers & builders", "town": "North London", "county": "Essex",
     "phone": "020 7609 2833", "phone_tel": "02076092833", "email": "amastic@mail.com",
     "hours": "", "company_line": "Amastic Roofing, Building & Scaffolding Services Ltd · Company no. 08782212"},
    {"title": "Amastic – Roofing, Building & Scaffolding in North London & Essex",
     "description": "A family business started in 1970, covering all aspects of building, roofing and scaffolding works across North, Central and East London and Essex, with a 24 hour service."},
    {"eyebrow": "North London · Essex · Since 1970", "h1": "Roofing, building", "h1_accent": "and scaffolding.",
     "lead": "Amastic is a family business, started in 1970. We offer a wide range of skills and abilities covering all aspects of building, roofing and scaffolding works, which makes us a 1 stop shop for you, the customer.",
     "img": ("1777984947115-05de206fd91d", "Worker on scaffolding next to a brick house")},
    ["Which? Trusted Trader", "Family business since 1970", "24 hour service", "Listed buildings experience"],
    ["Roofing", "Flat roofing", "Chimneys", "Lead work", "Guttering", "Scaffolding", "Extensions", "Loft conversions", "Garage conversions", "Refurbishments", "Brickwork"],
    {"eyebrow": "What we do", "heading": ["Building, roofing and", "scaffolding works."],
     "intro": "We have a great knowledge of period and modern properties in London and the South East.",
     "items": [
         svc("Roofing", "Roofing, flat roofing, lead work, chimneys and roof windows, plus an emergency roofing service.", "roof", "1566515610329-94f02c3707d6", "Street of Victorian terraced houses in London"),
         svc("Guttering", "Guttering, fascias and soffits, and guttering repairs.", "drop"),
         svc("Scaffolding", "Scaffolding works as part of our building and roofing service.", "board"),
         svc("Extensions & conversions", "Extensions, loft conversions and garage conversions.", "house"),
         svc("Refurbishments", "Property refurbishment and brickwork.", "hammer"),
         svc("Listed & period buildings", "We have worked on grade 1 and 2 listed buildings, including Tower Bridge, Mansion House and Lambeth Palace for the Corporation of London.", "shield"),
     ]},
    [rev("Thoroughly recommend this company. Ken, Tony and team were brilliant, understanding and very helpful. Completed a great job as quoted with quality workmanship. They also do other work as well as roofing and we will definitely be using Amastic again.", "Greater London"),
     rev("We couldn't be more pleased with the work Amastic did for us on the back of our house. They helped to transform our dining room, patio and entrance to the garden by putting in new bi-fold doors, Velux windows, and laying York Stone. … They are a genuine family firm and this really makes a difference. The work was of the highest standard, completed to budget, and it still looks fabulous several months later.", "Greater London"),
     rev("Amastic have just replaced the slate roof on my house. They were considerate and careful, and my new (reconditioned Welsh) slate roof looks beautiful. I really appreciated Ken's expert advice on checking and disposal of the previous modern composite slate roof, which contained asbestos, and the options for replacement. Their quote was significantly cheaper, like for like, than the other quote I received and while the Welsh slate and the asbestos removal added significantly to the price, there were no surprises.", "Essex")],
    [["Roof", "roof"], ["Guttering", "drop"], ["Extension", "house"], ["Conversion", "hammer"], ["Emergency", "clock"], ["Something else", "other"]],
    [WHICH_FAQ("Amastic"),
     {"q": "Do you offer a 24 hour service?", "a": "Yes. We run a 24 hour service, so you can contact us with any problem at any time."},
     {"q": "Which areas do you cover?", "a": "We have offices in North London and Essex, and cover North, Central and East London as well as Essex."},
     {"q": "Do you work on listed buildings?", "a": "Yes. We have worked on grade 1 and 2 listed buildings, as well as numerous other residential and commercial building projects."},
     QUOTE_FAQ("020 7609 2833")],
    "Need a roofer or builder?",
    ["North London", "Central London", "East London", "Essex"],
    ["1566515610329-94f02c3707d6"],
))

# 8. L&L Lucas Builder Ltd (Greenwich, London) ---------------------------------------
made.append(lead(
    "ll-lucas-builder", "#5B4A8A",
    {"name": "L&L Lucas Builder", "short": "L&L Lucas", "sub": "Builder", "logo_icon": "house",
     "trade": "Builders", "town": "Greenwich", "county": "London",
     "phone": "07986 286418", "phone_tel": "07986286418", "email": "lucaslalik68@gmail.com",
     "hours": "", "company_line": "L&L Lucas Builder Ltd · Company no. 09589700"},
    {"title": "L&L Lucas Builder – Builder in Greenwich, South East London",
     "description": "A builder with more than 20 years' experience: extensions, loft and garage conversions, kitchens, bathrooms and full interior and exterior renovations, with no subcontractors."},
    {"eyebrow": "Greenwich · South East London", "h1": "One builder", "h1_accent": "for the whole job.",
     "lead": "With more than 20 years as a builder, we cover all the work ourselves and don't use any subcontractors, from extensions and loft conversions to full interior and exterior renovations.",
     "img": ("1692890659047-079b769ee3e6", "Room being renovated with tools on the floor")},
    ["Which? Trusted Trader", "More than 20 years’ experience", "No subcontractors", "Competitive quotations"],
    ["Extensions", "Loft conversions", "Garage conversions", "Kitchens", "Bathrooms", "Full renovations", "Basement conversions", "Conservatories", "New builds", "Electrics", "Plumbing", "Driveways"],
    {"eyebrow": "What we do", "heading": ["General building,", "start to finish."],
     "intro": "When you choose L&L Lucas Builder Ltd you don't need another builder, because we cover all the work.",
     "items": [
         svc("Extensions", "Extensions of any size.", "house", "1593786267440-550458cc882a", "Brick house extension being built"),
         svc("Conversions", "Loft conversions, garage conversions and basement conversions.", "hammer"),
         svc("Kitchens & bathrooms", "Kitchen and bathroom fitting.", "drop"),
         svc("Full renovations", "Full interior renovation and exterior renovation.", "brush"),
         svc("New builds", "New house builds.", "board"),
         svc("Outside", "Gardening, driveways and much more.", "leaf"),
     ]},
    [rev("Lucas did an excellent job on our full house renovation. He did everything from ripping out the ceilings/walls, re-plastering, sanding our floorboards, fitting bathrooms and kitchen, tiling and electrics. Could not recommend him more highly.", "Greater London"),
     rev("This was the first time I've done a home renovation and I heard horror stories of dodgy builders and contractors, works going on for months, etc. I was so relieved and pleased with the work that Lucas and his team did for me. The estimate was reasonable and the work finished on time. … I would recommend Lucas wholeheartedly to friends and anyone considering building work.", "Greater London"),
     rev("Lucas and his team did a great job in demolishing my old, dilapidated garage and rebuilding a new one. He finished the job on time, and kept me informed about any changes throughout the construction. Highly recommended.", "Greater London")],
    [["Extension", "house"], ["Conversion", "hammer"], ["Kitchen or bathroom", "drop"], ["Renovation", "brush"], ["New build", "board"], ["Something else", "other"]],
    [WHICH_FAQ("L&L Lucas Builder"),
     {"q": "Do you use subcontractors?", "a": "No. We cover all the work ourselves and don't use any subcontractors."},
     {"q": "How much experience do you have?", "a": "More than 20 years working as a builder."},
     {"q": "Which areas do you cover?", "a": "We're based in Greenwich and work across South East London and Kent."},
     QUOTE_FAQ("07986 286418")],
    "Planning building work?",
    ["Greenwich", "South East London", "Kent"],
    ["1593786267440-550458cc882a"],
))

# 9. Evenfield Limited (Bridgnorth, Shropshire) --------------------------------------
made.append(lead(
    "evenfield", "#3E6B2F",
    {"name": "Evenfield", "short": "Evenfield", "sub": "Landscapes & Building", "logo_icon": "leaf",
     "trade": "Landscapers & builders", "town": "Bridgnorth", "county": "Shropshire",
     "phone": "07813 811501", "phone_tel": "07813811501", "email": "richard@evenfield.co.uk",
     "hours": "", "company_line": "Evenfield Limited · Company no. 07365543"},
    {"title": "Evenfield – Landscaping, Building & Fencing in Bridgnorth, Shropshire",
     "description": "Established in September 2006. Landscape design and build, residential building projects, paving and fencing across Shropshire, the Midlands and surrounding counties."},
    {"eyebrow": "Bridgnorth · Shropshire", "h1": "Outdoor spaces,", "h1_accent": "designed and built.",
     "lead": "Established in September 2006, Evenfield has designed and constructed outdoor spaces of varying size and scale, from small courtyards to large woodland and parkland areas.",
     "img": ("1711098256574-7b497260cdc9", "Landscaped garden patio with furniture and plants")},
    ["Which? Trusted Trader", "Established in 2006", "Landscaping & building", "Fencing & gates"],
    ["Landscape design", "Patios", "Paving", "Decking", "Turfing", "Ponds", "Fencing", "Gates", "Driveways", "Extensions", "Conversions", "New builds"],
    {"eyebrow": "What we do", "heading": ["Landscaping, building", "and fencing."],
     "intro": "A wide range of land and garden services, so we can tailor our service to each client’s specific needs.",
     "items": [
         svc("Landscape design & build", "A bespoke landscape design and build service for all outdoor spaces.", "leaf"),
         svc("Patios & paving", "Patios, natural stone, driveways and paving.", "board"),
         svc("Fencing & gates", "Any type of fencing and gate installation, from garden panel to post & rail, plus all agricultural applications.", "shield", "1601042860368-debed90085e0", "Wooden garden fence with white flowers"),
         svc("Building projects", "Restorations, conversions, extensions and complete new builds.", "house"),
         svc("Decking & garden structures", "Decking, garden structures, sheds and shed bases.", "hammer"),
         svc("Ponds & water gardens", "Pond construction and water gardens.", "drop"),
     ]},
    [rev("We gave Richard and his team at Evenfield Ltd a challenge to re-landscape our rear terraced garden that had been created in the 1980s and was looking a little bit tired and dated. … Great communication, any issues discussed and sorted without hesitation. They arrived when they said they would and Richard kept us in the loop for any deviations from the plan. Brilliant job guys, highly recommended.", "Shropshire"),
     rev("Richard and his team did a fantastic job of removing beams, taking out the chimney and putting the steel supports up. They were exceptionally professional and left everything clean and tidy - absolutely would not hesitate to recommend Richard", "Staffordshire"),
     rev("Nothing but good words and positive feedback to say about the whole team connected with Evenfield. Richard Hobbs project managed his fantastic team of very skilled and reliable tradesman on our 10 month farmhouse renovation project. … They are a skilled and reliable team who I couldn’t recommend more highly.", "Shropshire")],
    [["Garden design", "leaf"], ["Patio or paving", "board"], ["Fencing or gates", "shield"], ["Building work", "house"], ["Decking", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Evenfield"),
     {"q": "Do you take on larger projects?", "a": "Yes. As well as projects for private individuals, Evenfield designs and builds gardens for larger communities such as schools and care homes, the largest being the Sensory Garden at Sunfield Children’s Home (2010-2011)."},
     {"q": "Do you do building work as well as gardens?", "a": "Yes. Evenfield focuses on residential building projects across all of the Midlands and surrounding counties: restorations, conversions, extensions and complete new builds."},
     QUOTE_FAQ("07813 811501")],
    "Planning a garden or building project?",
    ["Bridgnorth", "Shrewsbury", "Oswestry", "Coventry", "Shropshire", "West Midlands"],
    ["1601042860368-debed90085e0"],
))

# 10. Highfields Property Services Limited (Northampton) -----------------------------
made.append(lead(
    "highfields-property", "#24456E",
    {"name": "Highfields Property Services", "short": "Highfields", "sub": "Property Services", "logo_icon": "house",
     "trade": "Home improvements", "town": "Northampton", "county": "Northamptonshire",
     "phone": "01604 581111", "phone_tel": "01604581111", "email": "info@highfields.build",
     "hours": "", "company_line": "Highfields Property Services Limited · Company no. 11239680"},
    {"title": "Highfields Property Services – Home Improvements in Northampton",
     "description": "Conversions, extensions, conservatories, windows and doors, fitted kitchens and furniture, made and fitted by our own teams and workshops in Northamptonshire."},
    {"eyebrow": "Northampton · Northamptonshire", "h1": "We take care", "h1_accent": "of everything.",
     "lead": "We’ll talk about your plans, what you want to achieve and your budget, and then we’ll get to work. You just sit back and relax.",
     "img": ("1703868669362-562283170216", "Kitchen with white cabinets and a black worktop")},
    ["Which? Trusted Trader", "Our own workshops", "Our own trades teams", "FENSA registered"],
    ["Kitchens", "Worktops", "Windows", "Doors", "Bi-fold doors", "Conservatories", "Conservatory roofs", "Conversions", "Extensions", "Fitted furniture", "Flooring"],
    {"eyebrow": "What we do", "heading": ["Home improvements,", "made and fitted by us."],
     "intro": "Our highly skilled workers design and build bespoke kitchens and fitted furniture in our well-equipped workshops in Northamptonshire.",
     "items": [
         svc("Kitchens", "Bespoke kitchens designed and built in our workshops, plus worktops and kitchen tiling.", "board"),
         svc("Windows & doors", "Made-to-measure windows and doors, including bi-fold, French, patio and composite doors.", "house", "1717749874408-e2bba52259ff", "Living room with a large glass patio door"),
         svc("Conservatories", "Conservatories, orangeries and conservatory roof conversions.", "sparkle"),
         svc("Conversions & extensions", "Conversions and extensions, built by our own teams.", "hammer"),
         svc("Fitted furniture", "Lounge, bedroom and home office furniture.", "check"),
         svc("Flooring", "Flooring for every room in your home.", "brush"),
     ]},
    [rev("From the minute I contacted for a quote Paul and his team were amazing. … Once the work started, they made it really easy for us, kept the house really tidy, dust-free and cleaned up after themselves at the end of each day. … We are so happy with the end result and it has exceeded our expectations. I would recommend their services to anyone.", "North Northamptonshire"),
     rev("We cannot rate the service, team and end-result highly enough! Our kitchen was old and tired, and we were looking for a fresh new look. … All the workmen worked meticulously, cleaning and tidying at the end of each day, and the end result was exactly as envisaged. … Would highly recommend!", "West Northamptonshire"),
     rev("We recently had a double garage conversion completed by Highfields Property Services who came highly recommended by a friend. The transformation from an old garage to a stunning new bedroom, lounge & ensuite is fantastic & I would recommend Highfields to all. The office staff, tradesman & customer service was excellent throughout. A special mention to Stuart who ran the project for us & Claire for the end of week updates throughout the project. Thank you for an amazing job TEAM Highfields we will be back soon for our warm roof conservatory project in the summer.", "West Northamptonshire")],
    [["Kitchen", "board"], ["Windows or doors", "house"], ["Conservatory", "sparkle"], ["Extension or conversion", "hammer"], ["Fitted furniture", "check"], ["Something else", "other"]],
    [WHICH_FAQ("Highfields"),
     {"q": "Do you use subcontractors?", "a": "We prefer to employ our own staff who are all specialists in their respective fields: builders, plasterers, plumbers, carpenters, joiners, kitchen fitters, window fitters, paving and flooring specialists."},
     {"q": "Are you registered with trade bodies?", "a": "Yes. We are registered with all of the respective trade bodies including FENSA."},
     {"q": "Which areas do you cover?", "a": "Northamptonshire and Buckinghamshire."},
     QUOTE_FAQ("01604 581111")],
    "Planning a home improvement?",
    ["Northampton", "Northamptonshire", "Buckinghamshire"],
    ["1717749874408-e2bba52259ff"],
))

print("\n".join(made))
