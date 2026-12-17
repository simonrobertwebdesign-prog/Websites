"""Write engine/data/<slug>.json for batch 15 of preview leads (17 Dec 2026).

10 new leads from the scheduled evening run (fired 17 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1745665777586-09381ba528d6": ("Ravigopal Kesari", "rvgpl"),
    "1621685682093-3b8016dcb57d": ("henry perks", "hjkp"),
    "1751486289947-4f5f5961b3aa": ("Fabian Kleiser", "fabiankleiser"),
    "1767514536570-83d70c024247": ("Valentin Zickner", "vzickner"),
    "1668910234725-67cf73dc3add": ("Point3D Commercial Imaging Ltd.", "3dottawa"),
    "1761158497156-c8f202a07b42": ("Umair Ali Asad", "umairaliasad"),
    "1730991568658-ad8638395a9e": ("Paul Yarnell", "the_knurled_project"),
    "1599028274529-31020a1fc1f7": ("Julian Hochgesang", "julianhochgesang"),
    "1574025881086-ecef4816c658": ("Umberto", "umby"),
    "1787672358341-e18caf31f429": ("Divaris Shirichena", "divaris"),
}
UTM = "?utm_source=simonrobert_web_design&utm_medium=referral"

# Real 5-star Which? reviews, copied word for word from each business's Which? page (17 Dec 2026).
REVIEWS = {
    "leon-shaw-painting-decorating-ltd": [
        {"who": "Customer in Nottinghamshire", "text": "Leon visited us to assess the job and provided us with a speedy quote. The two decorators who attended my property were friendly and considerate. … Their work was meticulous. They worked quickly, No mess was left. … I would recommend this company to anyone."},
        {"who": "Customer in Nottinghamshire", "text": "My windows and other woodwork needed painting and I organised Leon Shaw Painting and Decorating to do the work on a recommendation. They have done a great job, fitted in with my schedule, were courteous and professional. …"},
        {"who": "Customer in Staffordshire", "text": "Lounge / Dining room prepared, painted and decorated. Completed within 5 days and to the agreed budget. … Work was completed by Carl to a very good/high standard, nothing was too much trouble. Very pleased."},
    ],
    "the-heatons-painter": [
        {"who": "Customer in Greater Manchester", "text": "… Mark supervised the project with real care, staying on top of every detail and making sure the team delivered high‑quality work. … I am extremely happy with the outcome and would recommend them without hesitation."},
        {"who": "Customer in Greater Manchester", "text": "Did a great job painting our bedroom window bay ceiling which had a damp issue. Mark used excellent paints and did a tidy and clean job. Excellent customer service and value"},
        {"who": "Customer in Greater Manchester", "text": "I own two pubs in Manchesters northern quarter and Mark and the team put up exterior festoon lighting for us. It looks fantastic and their prices were very reasonable. They were great to deal with and friendly and accommodating. Highly recommend"},
    ],
    "p-a-leeming-electrical-ltd": [
        {"who": "Customer in South Yorkshire", "text": "Peter and Craig did an electrical survey and then a full rewire of our house. I was very pleased to work with them - their quotes were good, their delivery and quality of work excellent. Friendly co-operative and trustworthy. … I've already recommended them to others."},
        {"who": "Customer in South Yorkshire", "text": "Recommend this firm: responsive, fast, efficient. Helpful and friendly. Good value for money- and cleared up afterwards!"},
        {"who": "Customer in South Yorkshire", "text": "Craig is knowledgeable, friendly, and reliable (apprentice of the year 2006). For Craig, my job was relatively simple, but going forward would not use anyone else."},
    ],
    "d-p-electrical-solutions-limited": [
        {"who": "Customer in South Yorkshire", "text": "Dean was recommended to us to fit outdoor electrical cabling for our new patio at the bottom of the garden, together with fitting weatherproof sockets. … His work is to a high standard and we were very satisfied with the finished job. …"},
        {"who": "Customer in South Yorkshire", "text": "Called Dean on a Saturday morning with a problem with fuses tripping. He responded quickly and came around later that day to confirm that all was fine. … He arrived on time and carried out the work efficiently, despite the bitterly cold weather. Everything now working well."},
        {"who": "Customer in South Yorkshire", "text": "Dean has done a great job for us, replacing a faulty wireless dual controller for our lighting in 2 rooms. … Dean is very friendly, and happy to explain what work is needed. He is careful around the house, leaving everything clean and tidy. …"},
    ],
    "dobson-clarke-limited": [
        {"who": "Customer in Derbyshire", "text": "I’ve used Gary on several occasions to complete the annual service of my boiler. He’s always on time, is a great guy to deal with and always incredibly helpful. I’d have no hesitation in recommending him. Great service all round"},
        {"who": "Customer in South Yorkshire", "text": "Dobson and Clarke did a fantastic job for us; from the first visit to suggest ideas for a new shower cubicle and the initial quote through to completion of the work. … The work was carried out to a high standard and within time. Would definitely recommend."},
        {"who": "Customer in South Yorkshire", "text": "Many thanks to Gary and Harvey for their great work on our leaky bathroom - from the first contact the project was handled expertly and efficiently, with excellent communication throughout - much appreciated! …"},
    ],
    "minster-conservatories-doors-windows-ltd": [
        {"who": "Customer in Nottinghamshire", "text": "We are absolutely delighted with the work completed at our home. The design, care and attention before and during the installation have been fantastic. Everyone involved has been so professional, with incredible attention to detail. Fantastic product, and fantastic service, we can highly recommend!"},
        {"who": "Customer in Nottinghamshire", "text": "Would highly recommend this company after having all new doors and windows to my 100 year plus cottage. The Cottage was treated sympathetically and was not an easy job for Jon and his team. The end result has given the Cottage a total face lift. …"},
        {"who": "Customer in Nottinghamshire", "text": "We have had many jobs completed by this company and are thrilled with the experience from start to finish. They listened to what we wanted and happily accommodated any changes throughout the work. … Would definitely recommend."},
    ],
    "fitted-solutions-ltd": [
        {"who": "Customer in Derbyshire", "text": "… They worked very quickly and the end result was perfect in every way with great attention to detail. Usually when I have had a job done in the past, there are one or two niggles afterwards but I can truthfully say that the kitchen is exactly as we wanted it and was fitted with the minimum amount of inconvenience. …"},
        {"who": "Customer in Nottinghamshire", "text": "I had the pleasure of having Sam do my fitted wardrobes. … He ended up being able to do the job in one day and did it to an incredibly high standard. … The wardrobes look absolutely gorgeous and I’m one happy customer. …"},
        {"who": "Customer in Leicestershire", "text": "… They worked with us to create our dream bathroom within our budget and made recommendations to improve our initial plans. … I would definitely recommend and we will definitely use them again! Thank you."},
    ],
    "mcb-heating-ltd": [
        {"who": "Customer in Nottinghamshire", "text": "After advice from Marcus, my new boiler was installed on time and at the quoted cost, and with minimal disturbance. I was kept fully informed throughout the installation. … I am very pleased to have found MCB and Marcus and would recommend them without hesitation."},
        {"who": "Customer in Nottinghamshire", "text": "Great service from Marcus as usual. He is prompt, tidy and aways professional. Highly recommended. 10 out of 10"},
        {"who": "Customer in Nottingham", "text": "I was given a time slot and, as promised, received a call when Luke was on his way. … All was completed without any fuss and at a reasonable cost. I would use this company again and recommend to others."},
    ],
    "trust-boiler-care-ltd": [
        {"who": "Customer in Greater Manchester", "text": "Adrian replaced our old 200L hot water tank with a new one, along with a wooden support plinth. Clean, tidy and professional service all around. There was no messing us about - he kept us updated, planned the work and completed it as promised. Thoroughly recommend!"},
        {"who": "Customer in Cheshire East", "text": "Adrian and team fitted a new boiler for me at very short notice. They did a good job, quickly and were very punctual. Very friendly. I wouldn't hesitate to use them again - indeed I already have."},
        {"who": "Customer in Greater Manchester", "text": "I was really happy with the work Adrian did on my boiler. There was great communication about when work would take place and really clear explanation of the work that was needed. … I wouldn't hesitate to recommend them."},
    ],
    "dam-electrical-security-ltd": [
        {"who": "Customer in East Riding of Yorkshire", "text": "Arrived promptly at the agreed time. Polite, pleasant and efficient. Returned the next day for follow-up work. All in all, an excellent service. Would have no hesitation in recommending Dave and his team 100%."},
        {"who": "Customer in South Yorkshire", "text": "Dave and Craig identified the problem and fitted the solution within a few days. Their attitude, standard of knowledge and workmanship is first class. The price for the job was great too. I would definitely recommend."},
        {"who": "Customer in North Lincolnshire", "text": "Installed solar pv system, hybrid inverter, panels, and battery, All works carried out in the agreed time frame, Punctual, very friendly, helpful at all times, neat and tidy. Explained the system functions in a very easy manner to understand. …"},
    ],
}


def credits(ids):
    seen = []
    for i in ids:
        p = PH[i]
        if p not in seen:
            seen.append(p)
    links = [f'<a href="https://unsplash.com/@{u}{UTM}">{n}</a>' for n, u in seen]
    names = links[0] if len(links) == 1 else ", ".join(links[:-1]) + " and " + links[-1]
    return f'Stock photos for this preview by {names} on <a href="https://unsplash.com/{UTM}">Unsplash</a>'


def svc(title, text, icon):
    return {"title": title, "text": text, "icon": icon}


def revs(slug):
    return [{"text": r["text"], "who": r["who"], "label": "Which? review"} for r in REVIEWS[slug]]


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

# 1. Leon Shaw Painting & Decorating Ltd (Nottingham) --------------------------------------
made.append(lead(
    "leon-shaw-decorating", "#2A83A8",
    {"name": "Leon Shaw Painting & Decorating", "short": "Leon Shaw", "sub": "Painting & Decorating", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Nottingham", "county": "Nottinghamshire",
     "phone": "07771 694109", "phone_tel": "07771694109", "email": "info@leonshaw.co.uk",
     "hours": "", "company_line": "Leon Shaw Painting & Decorating Ltd · Company no. 08499091"},
    {"title": "Leon Shaw Painting & Decorating – Decorators in Nottingham",
     "description": "Painters and decorators in Nottingham for over 20 years. Interior and exterior painting, wallpapering and spray painting for homes and businesses across the East Midlands."},
    {"eyebrow": "Nottingham · East Midlands", "h1": "Painting and decorating,", "h1_accent": "done with care.",
     "lead": "Leon Shaw Painting and Decorating has been servicing Nottinghamshire and the surrounding area for over 20 years, with an experienced and qualified team of decorators.",
     "img": ("1745665777586-09381ba528d6", "Painter working on a white wall")},
    ["Which? Trusted Trader", "Over 20 years in Nottinghamshire", "Fully insured", "Homes & businesses"],
    ["Interior decorating", "Exterior decorating", "Ceilings & walls", "Woodwork painting", "Wallpapering", "Paper stripping", "Masonry painting", "Timber repairs", "Render repairs", "Spray painting", "Scaffolding supply", "Powered access"],
    {"eyebrow": "What we do", "heading": ["Inside and out,", "big or small."],
     "intro": "Whether it is your bedroom that needs wallpapering, a block of flats that needs refreshing or the exterior of a factory that requires spray painting, we give the same care and attention to all.",
     "items": [
         svc("Interior decorating", "Ceilings, walls and woodwork, with repairs where they are needed.", "brush"),
         svc("Exterior painting", "Masonry painting and external woodwork painting.", "house"),
         svc("Wallpapering", "Paper stripping and wallpapering.", "sparkle"),
         svc("Repairs", "Timber repairs and render repairs, so the finish is right.", "hammer"),
         svc("Commercial", "Offices, pubs, churches, factories, universities, restaurants and more.", "board"),
         svc("Access sorted", "Scaffolding supply and powered access for work at height.", "shield"),
     ]},
    revs("leon-shaw-painting-decorating-ltd"),
    [["Interior", "brush"], ["Exterior", "house"], ["Wallpapering", "sparkle"], ["Repairs", "hammer"], ["Commercial", "board"], ["Something else", "other"]],
    [WHICH_FAQ("Leon Shaw Painting & Decorating Ltd"),
     {"q": "Do you do commercial work?", "a": "Yes. We undertake every kind of project including residential, commercial and industrial buildings."},
     {"q": "Are you insured?", "a": "Yes. We are fully insured and have had all the relevant criminal background checks completed."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07771 694109. You will receive a free, no obligation quotation before we start."}],
    "Need a decorator in Nottingham?",
    ["Nottingham", "Nottinghamshire", "Derbyshire", "Leicestershire", "East Midlands"],
    [],
    free_quotes=True,
))

# 2. The Heatons Painter Ltd (Stockport) ---------------------------------------------------
made.append(lead(
    "the-heatons-painter", "#CF5F2E",
    {"name": "The Heatons Painter", "short": "The Heatons Painter", "sub": "Painting & Handyman", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Stockport", "county": "Greater Manchester",
     "phone": "07506 289583", "phone_tel": "07506289583", "email": "mwodrow@gmail.com",
     "hours": "Mon–Sat 9:30am–5pm", "company_line": "The Heatons Painter Ltd · Company no. 16029335"},
    {"title": "The Heatons Painter – Painting, Decorating & Handyman in Stockport",
     "description": "Painting, decorating, plastering, tiling and handyman work in Stockport and Greater Manchester, from single rooms to full home makeovers."},
    {"eyebrow": "Stockport · Greater Manchester", "h1": "Single rooms", "h1_accent": "to home makeovers.",
     "lead": "We mainly do painting and repair work. We also do plastering and joinery, and often use all of these skills when decorating homes and offices.",
     "img": ("1621685682093-3b8016dcb57d", "Paint brush resting in a tin of white paint")},
    ["Which? Trusted Trader", "Approved for Landlords on Which?", "Homes & offices", "No job too small"],
    ["Interior painting", "Exterior painting", "Wallpapering", "Plaster repairs", "Kitchen tiling", "Bathroom tiling", "Floor tiling", "Furniture assembly", "Curtain rails", "Blocked drains", "Radiator fitting", "Handyman jobs"],
    {"eyebrow": "What we do", "heading": ["Painting, repairs", "and the odd jobs."],
     "intro": "Our aim is to be a one stop shop for householders and businesses, able to improve homes and business premises from restoration to basic plumbing and plastering.",
     "items": [
         svc("Painting", "House painting inside and outside, from single rooms to whole homes and offices.", "brush"),
         svc("Wallpapering", "Wallpapering as part of a room refresh or a full redecoration.", "sparkle"),
         svc("Plaster repairs", "Plastering and repairs before the paint goes on.", "hammer"),
         svc("Tiling", "Kitchen, bathroom and floor tiling.", "house"),
         svc("Handyman jobs", "Curtain rails, furniture assembly, pictures hung and more.", "wrench"),
         svc("For landlords", "Painting, repairs and maintenance for rented homes. Approved for Landlords on Which?", "board"),
     ]},
    revs("the-heatons-painter"),
    [["Painting", "brush"], ["Wallpapering", "sparkle"], ["Plaster repair", "hammer"], ["Tiling", "house"], ["Handyman", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("The Heatons Painter Limited"),
     {"q": "Do you work for landlords?", "a": "Yes. We are Approved for Landlords on Which? Trusted Traders, for single-let properties."},
     {"q": "Do you take on small jobs?", "a": "Yes. No job is too small for us, from hanging pictures to plastering repairs."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07506 289583. We can visit you and give you a free quote."}],
    "Ready to freshen up your home?",
    ["Stockport", "Greater Manchester"],
    [],
    free_quotes=True,
))

# 3. P.A. Leeming (Electrical) Ltd (Sheffield) ---------------------------------------------
made.append(lead(
    "pa-leeming-electrical", "#CC3A4C",
    {"name": "P.A. Leeming Electrical", "short": "P.A. Leeming", "sub": "Electricians · Sheffield", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Sheffield", "county": "South Yorkshire",
     "phone": "07976 635803", "phone_tel": "07976635803", "email": "paleemingelec@gmail.com",
     "hours": "", "company_line": "P.A. Leeming (Electrical) Ltd · Company no. 09811812"},
    {"title": "P.A. Leeming Electrical – Family Electricians in Sheffield",
     "description": "Family-run electricians in Sheffield since 1994. NICEIC approved contractors for homes, businesses and industry: rewires, consumer units, lighting, testing and repairs."},
    {"eyebrow": "Sheffield · South Yorkshire", "h1": "Electrical work", "h1_accent": "since 1994.",
     "lead": "A well established family run business based in Sheffield. We work with you from design to completion, to make sure your requirements are met throughout.",
     "img": ("1751486289947-4f5f5961b3aa", "Electrical socket being wired into a plaster wall")},
    ["Which? Trusted Trader", "NICEIC approved contractors", "Established 1994", "Family run"],
    ["Full & partial rewires", "Consumer unit upgrades", "Extra sockets", "Lighting", "Fault finding", "Condition reports", "PAT testing", "Smoke & fire alarms", "Emergency lighting", "Garden lighting", "Security lighting", "Data wiring"],
    {"eyebrow": "What we do", "heading": ["No job too large", "or too small."],
     "intro": "From putting in extra sockets and TV points to complete rewires, for homes, businesses and industrial sites.",
     "items": [
         svc("Rewires", "Full and partial rewires, domestic and commercial.", "house"),
         svc("Consumer units", "Consumer unit upgrades.", "bolt"),
         svc("Lighting", "Indoor, outside, security and garden lighting.", "bulb"),
         svc("Testing", "NICEIC testing, inspection and condition reports.", "shield"),
         svc("Fault finding", "Electrical fault finding and emergency electrical services.", "search"),
         svc("Commercial & industrial", "Maintenance, high and low bay lighting, distribution boards and three phase work.", "board"),
     ]},
    revs("p-a-leeming-electrical-ltd"),
    [["Rewire", "house"], ["Consumer unit", "bolt"], ["Lighting", "bulb"], ["Testing / report", "shield"], ["Fault", "search"], ["Something else", "other"]],
    [WHICH_FAQ("P.A. Leeming (Electrical) Ltd"),
     {"q": "Are you qualified?", "a": "Yes. We are NICEIC approved contractors and Part P approved."},
     {"q": "Do you work for landlords?", "a": "Yes. We work for letting agencies and landlords, and provide condition reports backed up with NICEIC certification."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07976 635803 or 07817 680195. We are happy to provide a free, no obligation estimate before we begin any work."}],
    "Need an electrician in Sheffield?",
    ["Sheffield", "South Yorkshire"],
    [],
    free_quotes=True,
))

# 4. D.P. Electrical Solutions Ltd (Sheffield) – no website of their own found -------------
made.append(lead(
    "dp-electrical-solutions", "#3D6FD6",
    {"name": "D.P. Electrical Solutions", "short": "D.P. Electrical", "sub": "Electrician · Sheffield", "logo_icon": "bulb",
     "trade": "Electricians", "town": "Sheffield", "county": "South Yorkshire",
     "phone": "07904 244712", "phone_tel": "07904244712", "email": "dp.electrical@sky.com",
     "hours": "Mon–Fri 8am–5pm, Sat–Sun 8am–4pm", "company_line": "D.P. Electrical Solutions Ltd · Company no. 07666152"},
    {"title": "D.P. Electrical Solutions – Dean the Electrician, Sheffield",
     "description": "Dean Pike, electrician in Sheffield. In the trade since 1998: installations, repairs, fuse boards, rewiring, testing, outdoor wiring and landlord safety certificates."},
    {"eyebrow": "Sheffield · South Yorkshire", "h1": "Dean the electrician.", "h1_accent": "Reliable and friendly.",
     "lead": "My name is Dean Pike, Dean the electrician as many of my customers call me. I have been in the electrical industry since 1998.",
     "img": ("1767514536570-83d70c024247", "Neatly connected wires in an electrical junction box")},
    ["Which? Trusted Trader", "Approved for Landlords on Which?", "In the trade since 1998", "Rated 5.0 on Which?"],
    ["Electrical installations", "Electrical repairs", "Emergency electrical work", "Electrical testing", "Fuse boards", "Landlord safety certificates", "Rewiring", "Outdoor wiring"],
    {"eyebrow": "What I do", "heading": ["Work I would be happy", "with in my own home."],
     "intro": "I never leave a job if I would not be satisfied with it in my own home, and I treat people the way I would like to be treated myself.",
     "items": [
         svc("Installations", "Electrical installations around the home and workplace.", "bolt"),
         svc("Repairs & emergencies", "Electrical repairs and emergency electrical services.", "wrench"),
         svc("Fuse boards", "Fuse boards replaced and upgraded.", "shield"),
         svc("Rewiring", "Rewiring for homes and other properties.", "house"),
         svc("Testing & certificates", "Electrical testing and landlord safety certificates.", "board"),
         svc("Outdoor wiring", "Outdoor electrical wiring for gardens and patios.", "bulb"),
     ]},
    revs("d-p-electrical-solutions-limited"),
    [["Installation", "bolt"], ["Repair", "wrench"], ["Fuse board", "shield"], ["Rewire", "house"], ["Testing / certificate", "board"], ["Something else", "other"]],
    [WHICH_FAQ("D.P. Electrical Solutions Limited"),
     {"q": "Do you work for landlords?", "a": "Yes. I am Approved for Landlords on Which? Trusted Traders, and I provide landlord safety certificates."},
     {"q": "When are you open?", "a": "Monday to Friday 8am to 5pm, and 8am to 4pm on Saturdays and Sundays."},
     QUOTE_FAQ("07904 244712")],
    "Need an electrician in Sheffield?",
    ["Sheffield", "South Yorkshire"],
    [],
))

# 5. Dobson & Clarke Ltd (Sheffield) -------------------------------------------------------
made.append(lead(
    "dobson-and-clarke", "#168585",
    {"name": "Dobson & Clarke", "short": "Dobson & Clarke", "sub": "Plumbing, Heating & Building", "logo_icon": "flame",
     "trade": "Plumbing, heating & building", "town": "Sheffield", "county": "South Yorkshire",
     "phone": "0114 235 0371", "phone_tel": "01142350371", "email": "dobsonandclarke@hotmail.com",
     "hours": "Mon–Sat 9am–5pm", "company_line": "Dobson & Clarke Ltd · Company no. 08026472"},
    {"title": "Dobson & Clarke – Plumbing, Heating & Bathrooms in Sheffield",
     "description": "Plumbing, heating, bathroom and building specialists in Sheffield since 1975. Gas Safe registered and Worcester Bosch accredited installers."},
    {"eyebrow": "Sheffield · Since 1975", "h1": "Plumbing, heating", "h1_accent": "and bathrooms.",
     "lead": "Dobson & Clarke was established in 1975. Gary has worked here since 1991 and became sole owner in 2007, with a team who have stayed since their apprenticeships.",
     "img": ("1668910234725-67cf73dc3add", "Bright bathroom with a glass shower")},
    ["Which? Trusted Trader", "Established 1975", "Gas Safe registered", "Worcester Bosch accredited"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Bathroom installation", "Wet rooms", "Electric showers", "Kitchen installation", "Extensions", "Loft conversions", "Power flushing", "Gas safety checks"],
    {"eyebrow": "What we do", "heading": ["One team for heating,", "bathrooms and building."],
     "intro": "From a straightforward bathroom replacement to an ultra modern wet room, and from a combination boiler to bespoke heating for larger houses.",
     "items": [
         svc("Boilers", "Boiler installation, repair and servicing by Worcester Bosch accredited installers.", "flame"),
         svc("Central heating", "Central heating installation, radiators, underfloor heating and power flushing.", "house"),
         svc("Bathrooms", "Bathroom replacements, wet rooms and electric showers.", "drop"),
         svc("Plumbing", "General plumbing, immersion heaters and unvented cylinders.", "wrench"),
         svc("Kitchens & building", "Kitchen installation, extensions, loft conversions and joinery.", "hammer"),
         svc("Landlords", "Gas safety certificates and appliance checks.", "shield"),
     ]},
    revs("dobson-clarke-limited"),
    [["Boiler", "flame"], ["Central heating", "house"], ["Bathroom", "drop"], ["Plumbing", "wrench"], ["Kitchen / building", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("Dobson & Clarke Limited"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. Our Gas Safe Register number is 10551."},
     {"q": "Do you work for landlords?", "a": "Yes. We support landlords with gas safety certificates and appliance checks."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 0114 235 0371 or 07979 598401. Our quotes are free."}],
    "Need a plumber or heating engineer?",
    ["Sheffield", "South Yorkshire"],
    [],
    free_quotes=True,
))

# 6. Minster Conservatories Doors & Windows Ltd (Southwell, Notts) -------------------------
made.append(lead(
    "minster-conservatories", "#3A8A4E",
    {"name": "Minster Conservatories", "short": "Minster", "sub": "Conservatories, Doors & Windows", "logo_icon": "house",
     "trade": "Conservatories, doors & windows", "town": "Southwell", "county": "Nottinghamshire",
     "phone": "01636 819477", "phone_tel": "01636819477", "email": "minsterdesigns@outlook.com",
     "hours": "Mon–Fri 8am–8pm, Sat 8am–2pm", "company_line": "Minster Conservatories, Doors & Windows Ltd · Company no. 08487055"},
    {"title": "Minster Conservatories – Conservatories, Doors & Windows in Southwell",
     "description": "Family-run company in Southwell, Nottinghamshire with 20 years' experience supplying and fitting conservatories, orangeries, doors and windows."},
    {"eyebrow": "Southwell · Nottinghamshire", "h1": "Windows, doors", "h1_accent": "and garden rooms.",
     "lead": "A full-service, design and build family run company. Our goal is to help you design and build your dream conservatory, and to make the process easy and enjoyable.",
     "img": ("1761158497156-c8f202a07b42", "House with large windows and a glass sunroom")},
    ["Which? Trusted Trader", "Family run", "20 years' experience", "Rated 5.0 on Which?"],
    ["Conservatories", "Orangeries", "Garden rooms", "Bi-fold doors", "Patio doors", "French doors", "Composite doors", "Front doors", "uPVC windows", "Aluminium windows", "Triple glazing", "Double glazing repairs"],
    {"eyebrow": "What we do", "heading": ["Designed with you,", "fitted with care."],
     "intro": "Our company is based on the belief that our customers' needs are of the utmost importance. Much of our business is from repeat customers and referrals.",
     "items": [
         svc("Conservatories", "Edwardian and Victorian conservatories, designed and built.", "house"),
         svc("Orangeries & garden rooms", "Spaces you can comfortably use in all seasons.", "leaf"),
         svc("Doors", "Bi-fold, patio, French, composite, aluminium and front doors.", "board"),
         svc("Windows", "uPVC and aluminium windows, double and triple glazing, and Velux windows.", "sparkle"),
         svc("Repairs", "Conservatory and double glazing repairs and maintenance.", "wrench"),
         svc("Extensions", "Extensions for when you need more room.", "hammer"),
     ]},
    revs("minster-conservatories-doors-windows-ltd"),
    [["Conservatory", "house"], ["Orangery / garden room", "leaf"], ["Doors", "board"], ["Windows", "sparkle"], ["Repair", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("Minster Conservatories Doors & Windows Ltd"),
     {"q": "Where do you work?", "a": "We supply and fit in Southwell and all surrounding areas, including Lincoln, Newark, Nottingham, Grantham, Bottesford and Ravenshead."},
     {"q": "Can you help with the design?", "a": "Yes. We are a full-service design and build company, and your consultation is free."},
     QUOTE_FAQ("01636 819477")],
    "Let's discuss your ideas.",
    ["Southwell", "Newark", "Nottingham", "Lincoln", "Grantham", "Bottesford", "Ravenshead"],
    [],
))

# 7. Fitted Solutions Ltd (Derby) ----------------------------------------------------------
made.append(lead(
    "fitted-solutions", "#B3722F",
    {"name": "Fitted Solutions", "short": "Fitted Solutions", "sub": "Kitchens, Bathrooms & Joinery", "logo_icon": "hammer",
     "trade": "Kitchen, bathroom & joinery fitters", "town": "Derby", "county": "Derbyshire",
     "phone": "07815 191003", "phone_tel": "07815191003", "email": "sam@fittedsolutions.co.uk",
     "hours": "Mon–Fri 8am–5pm", "company_line": "Fitted Solutions Ltd · Company no. 05691718"},
    {"title": "Fitted Solutions – Kitchen & Bathroom Fitters in Derby",
     "description": "Kitchens, bathrooms, bedrooms, loft and garage conversions and garden rooms across Derby and the East Midlands. Established in 2006 by Sam Fisher."},
    {"eyebrow": "Derby · East Midlands", "h1": "Kitchens, bathrooms", "h1_accent": "and bespoke joinery.",
     "lead": "Established in 2006 by Sam Fisher, with a promise to deliver exceptional craftsmanship and first class customer service. No job is too big or too small.",
     "img": ("1730991568658-ad8638395a9e", "Light grey kitchen with an island and pendant lights")},
    ["Which? Trusted Trader", "Established 2006", "BIKBBI member", "City & Guilds accredited"],
    ["Kitchen fitting", "Kitchen design", "Kitchen worktops", "Granite worktops", "Bathrooms", "Bedrooms", "Fitted wardrobes", "Loft conversions", "Garage conversions", "Garden rooms", "Joinery", "Log cabins"],
    {"eyebrow": "What we do", "heading": ["From the smallest redesign", "to the largest build."],
     "intro": "We can work to your specification and budget, doing our bit to turn your house into a home you can be proud of.",
     "items": [
         svc("Kitchens", "Kitchen design and installation, with worktops including granite.", "cup"),
         svc("Bathrooms", "Complete bathroom fitting.", "drop"),
         svc("Bedrooms", "Fitted bedrooms and wardrobes.", "board"),
         svc("Loft & garage conversions", "Turning unused space into a room you can use.", "house"),
         svc("Garden rooms", "Garden rooms, log cabins and summer houses.", "leaf"),
         svc("Joinery", "Joinery and carpentry around the home.", "hammer"),
     ]},
    revs("fitted-solutions-ltd"),
    [["Kitchen", "cup"], ["Bathroom", "drop"], ["Bedroom", "board"], ["Conversion", "house"], ["Garden room", "leaf"], ["Something else", "other"]],
    [WHICH_FAQ("Fitted Solutions Ltd"),
     {"q": "Where do you work?", "a": "We cover the East Midlands, and have completed jobs in Derby, Leicester, Nottingham and beyond."},
     {"q": "Are you accredited?", "a": "Yes. Sam is accredited by City & Guilds and CSCS, and we are members of BIKBBI."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07815 191003 for your free, no obligation quote."}],
    "Planning a new kitchen or bathroom?",
    ["Derby", "Leicester", "Nottingham", "Derbyshire", "East Midlands"],
    [],
    free_quotes=True,
))

# 8. MCB Heating Ltd (Nottingham) ----------------------------------------------------------
made.append(lead(
    "mcb-heating", "#CC5C1C",
    {"name": "MCB Heating", "short": "MCB Heating", "sub": "Heating & Hot Water", "logo_icon": "flame",
     "trade": "Heating & gas engineers", "town": "Nottingham", "county": "Nottinghamshire",
     "phone": "0115 704 3877", "phone_tel": "01157043877", "email": "enquiries@mcbph.co.uk",
     "hours": "Mon–Fri 7:30am–6pm, Sat 8am–12pm", "company_line": "MCB Heating Ltd · Company no. 12967186"},
    {"title": "MCB Heating – Boilers & Heating Engineers in Nottingham",
     "description": "Gas Safe registered heating engineers in Nottingham: boiler installation, repair and servicing, central heating, unvented hot water and landlord gas safety checks."},
    {"eyebrow": "Nottingham · Nottinghamshire", "h1": "Heating and hot water,", "h1_accent": "done properly.",
     "lead": "Set up by Marcus Baker, Gas Safe registered since 2010. We have been carrying out heating and gas work for the people of Nottinghamshire for over 10 years.",
     "img": ("1599028274529-31020a1fc1f7", "White radiator on a wall")},
    ["Which? Trusted Trader", "Gas Safe registered since 2010", "Rated 5.0 on Which?", "Over 10 years in Nottinghamshire"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Central heating", "Radiators", "Power flushing", "Unvented hot water", "Landlord gas safety checks", "Gas fires", "Gas cookers", "Smart controls", "Gas safety testing"],
    {"eyebrow": "What we do", "heading": ["From a boiler service", "to a full system."],
     "intro": "We work in all areas of domestic central heating, hot water and gas servicing. No matter the size of the job, we are here to help.",
     "items": [
         svc("Boilers", "Boiler installation, repair and annual servicing.", "flame"),
         svc("Central heating", "Full systems, radiators, valves and pumps.", "house"),
         svc("Hot water", "Unvented systems that give mains pressure hot water to more than one bathroom.", "drop"),
         svc("Landlord checks", "Landlord gas safety checks and certificates.", "board"),
         svc("Power flushing", "Power flushing for radiators that are not working as well as they used to.", "wrench"),
         svc("Gas fires & cookers", "Gas fire servicing and repair, and gas cooker installation.", "shield"),
     ]},
    revs("mcb-heating-ltd"),
    [["Boiler", "flame"], ["Service / repair", "wrench"], ["Central heating", "house"], ["Hot water", "drop"], ["Landlord check", "board"], ["Something else", "other"]],
    [WHICH_FAQ("MCB Heating Ltd"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. MCB Heating has been Gas Safe registered since 2010."},
     {"q": "Which areas do you cover?", "a": "We work throughout Nottingham and further afield, including Arnold, Hucknall, Carlton, West Bridgford, Beeston and Stapleford."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 0115 704 3877 for a free quote."}],
    "Need a heating engineer in Nottingham?",
    ["Nottingham", "Arnold", "Hucknall", "Carlton", "West Bridgford", "Beeston", "Stapleford"],
    [],
    free_quotes=True,
))

# 9. Trust Boiler Care Ltd (Cheadle) – no website found ------------------------------------
made.append(lead(
    "trust-boiler-care", "#2580BD",
    {"name": "Trust Boiler Care", "short": "Trust Boiler Care", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Boilers, plumbing & heating", "town": "Cheadle", "county": "Cheshire",
     "phone": "07984 018474", "phone_tel": "07984018474", "email": "adgas321@gmail.com",
     "hours": "", "company_line": "Trust Boiler Care Ltd · Company no. 08334026"},
    {"title": "Trust Boiler Care – Boiler Repairs & Heating in Cheadle",
     "description": "Boiler repairs, installations, servicing and plumbing in Cheadle and South Manchester, with over 25 years' experience in the industry."},
    {"eyebrow": "Cheadle · South Manchester", "h1": "Boiler broken?", "h1_accent": "We're here to help.",
     "lead": "My name is Adrian and I am genuinely passionate about my job. We have over 25 years' experience, specialising in plumbing, gas fitting and heating.",
     "img": ("1574025881086-ecef4816c658", "Radiator beneath a bright window")},
    ["Which? Trusted Trader", "25+ years' experience", "Rated 5.0 on Which?", "Same day service"],
    ["Boiler repair", "Boiler installation", "Boiler servicing", "Combi boilers", "Radiators", "Central heating", "Underfloor heating", "Unvented cylinders", "Power flushing", "Plumbing", "Emergency call-outs"],
    {"eyebrow": "What we do", "heading": ["Boilers, heating", "and plumbing."],
     "intro": "Nothing is too much trouble, and we will always come with a smile. We offer same day service to help those most in need.",
     "items": [
         svc("Boiler repair", "Boiler repairs, with a same day service.", "wrench"),
         svc("New boilers", "Boiler installation, including combi boilers.", "flame"),
         svc("Servicing", "Regular boiler servicing.", "shield"),
         svc("Central heating", "Radiators, central heating and underfloor heating.", "house"),
         svc("Cylinders", "Unvented cylinder installation and maintenance.", "drop"),
         svc("Plumbing & power flushing", "Plumbing services and power flushing.", "board"),
     ]},
    revs("trust-boiler-care-ltd"),
    [["Boiler repair", "wrench"], ["New boiler", "flame"], ["Service", "shield"], ["Central heating", "house"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Trust Boiler Care Limited"),
     {"q": "Which areas do you cover?", "a": "We operate in South Manchester, from our base in Cheadle."},
     {"q": "Can you come the same day?", "a": "We offer same day service to make sure we can help those most in need. Call 07984 018474."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07984 018474. We offer free, no obligation itemised quotes."}],
    "Need help with your boiler?",
    ["Cheadle", "South Manchester"],
    [],
    free_quotes=True,
))

# 10. DAM Electrical & Security Ltd (Conisbrough, Doncaster) -------------------------------
made.append(lead(
    "dam-electrical", "#B07A00",
    {"name": "DAM Electrical & Security", "short": "DAM Electrical", "sub": "Electrical, Solar & Security", "logo_icon": "bolt",
     "trade": "Electricians & solar installers", "town": "Doncaster", "county": "South Yorkshire",
     "phone": "0800 066 3875", "phone_tel": "08000663875", "email": "dave@damelectrical.co.uk",
     "hours": "", "company_line": "DAM Electrical & Security Ltd · Company no. 04376835"},
    {"title": "DAM Electrical & Security – Electricians & Solar in Doncaster",
     "description": "Family-run electricians near Doncaster since 2002: solar panels and batteries, EV chargers, rewires, alarms, CCTV and electrical testing for homes and businesses."},
    {"eyebrow": "Doncaster · Rotherham · Yorkshire", "h1": "We keep you", "h1_accent": "switched on.",
     "lead": "A family run company established in 2002, headed by David Mullis. We install everything from a single socket to the wiring of a shopping centre.",
     "img": ("1787672358341-e18caf31f429", "Brick house with solar panels on the roof")},
    ["Which? Trusted Trader", "MCS, NICEIC & NAPIT registered", "Established 2002", "Family run"],
    ["Solar panels", "Solar maintenance", "EV chargers", "Rewires", "Extra sockets", "Intruder alarms", "CCTV", "Door access", "Smoke alarms", "LED lighting", "Electrical testing", "PAT testing"],
    {"eyebrow": "What we do", "heading": ["Electrics, solar", "and security."],
     "intro": "No job is too small for our team. We work for homes, businesses and renewable energy customers.",
     "items": [
         svc("Solar panels", "Solar PV panels supplied, installed and maintained.", "sparkle"),
         svc("EV charging", "Electric vehicle charging points for homes and businesses.", "car"),
         svc("Home electrics", "Rewires, additional sockets, LED lighting and smoke alarms.", "house"),
         svc("Alarms & CCTV", "Intruder alarms, CCTV, door entry and access systems.", "shield"),
         svc("Commercial", "Three phase systems, cable management, fire alarms and emergency lighting.", "board"),
         svc("Testing", "Electrical testing, periodic inspections and PAT testing.", "search"),
     ]},
    revs("dam-electrical-security-ltd"),
    [["Solar panels", "sparkle"], ["EV charger", "car"], ["Home electrics", "house"], ["Alarm / CCTV", "shield"], ["Commercial", "board"], ["Something else", "other"]],
    [WHICH_FAQ("DAM Electrical & Security Ltd"),
     {"q": "Are you registered?", "a": "Yes. We are MCS, NICEIC, NAPIT, RECC, TrustMark and ECA registered."},
     {"q": "Which areas do you cover?", "a": "Our office is in Conisbrough, between Doncaster and Rotherham, with good links to all of Yorkshire, the North Midlands and Lincolnshire."},
     QUOTE_FAQ("0800 066 3875 or 07838 189840")],
    "Thinking about solar or need an electrician?",
    ["Doncaster", "Rotherham", "Conisbrough", "Yorkshire", "North Midlands", "Lincolnshire"],
    [],
))

print("\n".join(made))
