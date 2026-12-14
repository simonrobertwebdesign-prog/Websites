"""Write engine/data/<slug>.json for batch 14 of preview leads (14 Dec 2026).

6 new leads from the scheduled evening run (fired 14 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1576446470246-499c738d1c8e": ("Mark Kats", "bulava92"),
    "1600625311518-a41163c18107": ("Fajrina Adella", "delfajr"),
    "1638799869566-b17fa794c4de": ("Lotus Design N Print", "lotusdnp"),
    "1696987007764-7f8b85dd3033": ("Clay Banks", "claybanks"),
    "1599028274511-e02a767949a3": ("Julian Hochgesang", "julianhochgesang"),
    "1618840626133-54463084a141": ("Peter Herrmann", "tama66"),
}
UTM = "?utm_source=simonrobert_web_design&utm_medium=referral"

# Real 5-star Which? reviews, copied word for word from each business's Which? page (14 Dec 2026).
REVIEWS = {
    "a-c-electrical-south-ltd": [
        {"who": "Customer in Kent", "text": "I was very impressed with Alec and his work colleague when they fitted my new outside lights all around the house. They were very tidy and did a great job. I would thoroughly recommend them."},
        {"who": "Customer in Kent", "text": "I was very impressed with Alec and Anthony, they were on time and managed to solve a problem regarding earth leads which would have involved more work and saved me money. They were very tidy and I have never known contractors to clean up so well afterwards. Would highly recommend them."},
        {"who": "Customer in Kent", "text": "Alec and his colleague replaced our fuseboard recently. They did a great job, worked extremely hard, explaining everything very clearly and making the process as smooth as possible. … Alec's pricing was clear and competitive. We would definitely recommend them."},
    ],
    "cb-plumbing-services-ltd": [
        {"who": "Customer in East Sussex", "text": "Chris and James are brilliant, friendly plumbers and fitters. They transformed our bathroom and solved a persistent problem in a few days, exactly as scheduled and on budget. We can’t recommend them highly enough. Their guidance and help sorting out what we needed was very much appreciated."},
        {"who": "Customer in West Sussex", "text": "As always, Chris turned up when he said he would, worked hard to get to the bottom of the problem, then fixed it. He is a great trade, is trustworthy, hard working and diligent. Would recommend."},
        {"who": "Customer in Kent", "text": "Chris replaced a bath, shower screen and taps/shower head. He was completely reliable, friendly, helpful and efficient. … We'd definitely use him again and thoroughly recommend him."},
    ],
    "abode-gas-ltd": [
        {"who": "Customer in Kent", "text": "Adam fitted our new boiler for us. He was able to fit us in at reasonably short notice and arrived on time on the day. He fitted the boiler and left the space neat and tidy. … Would definitely have him back if we needed more work and would recommend him highly to anyone else."},
        {"who": "Customer in Kent", "text": "We couldn't be happier! Adam from Abode gas did a fantastic job changing our hot water cylinder which had sprung a leak. … Can't recommend him highly enough!"},
        {"who": "Customer in Cambridgeshire", "text": "Adam carried out a gas safety check / plumbing survey of a place we were going to buy. He found major issues with the boiler that wouldn't have been noticed otherwise, and he reviewed the state of the plumbing on the property. … Very professional, knowledgable, and friendly."},
    ],
    "gh-plumbing-heating-ltd": [
        {"who": "Ken in Greater London", "text": "Just had our old boiler replaced with a new Vaillant one by Gavin at GH Plumbing and Heating and we are very pleased with everything especially the service supplied by Gavin who arrived on time and carried out the installation with the minimum of disruption and mess and I can highly recommend him."},
        {"who": "Customer in Kent", "text": "Diagnosed the problem with the central heating and fitted a new pump the next day, fixing the issue just in time for the colder weather! Professional and efficient. Quotation given was the price paid on completion. Would recommend."},
        {"who": "Customer in Kent", "text": "Excellent Company to work with. They were professional, efficient and a pleasure to deal with. They provided full details on boiler replacement and carried out the work meticulously."},
    ],
    "asterisk-maintenance-ltd": [
        {"who": "Customer in West Midlands", "text": "We had a new shower tray and screen fitted by Asterisk Maintenance to replace our leaking one. Jon and his team—Simon, Mick, and Jake—did an excellent job, also updating some of the tiling and flooring in our bathroom. … We would wholeheartedly recommend them to anyone."},
        {"who": "Customer in West Midlands", "text": "Asterisk replaced a faulty electric shower for me. Their plumber arrived promptly on the agreed day, and completed the work quickly and efficiently for a very competitive price. … Excellent service from start to finish."},
        {"who": "Customer in West Midlands", "text": "Asterisk fitted a shower enclosure and tray in our bathroom also an outdoor tap. Both jobs were done with excellent results. The fitters were polite and carried out the work in the time estimated. We would recommend this company and would be happy to use them in the future."},
    ],
    "able-cable-electricians-ltd": [
        {"who": "Customer in Greater London", "text": "Able Cable were absolutely excellent. They were efficient, on time, and adapted to on site new problems when they arose. It's great to come across a decent efficient company and I would recommend them for any electrical work you need to get done."},
        {"who": "Customer in Medway", "text": "… I had an amazing experience with AbleCable Electricians Chatham. From start to finish, their team was professional, friendly, and incredibly helpful. The consumer unit & rewiring service exceeded my expectations in every way with minimal disruption, high quality, timely delivery, and great value for money. …"},
        {"who": "Customer in Medway", "text": "Able Cable is brilliant - when I rang and spoke with Nicky, she was really helpful in terms of discussing my needs and the potential job, running through checks and confirming via photos etc whether I needed to upgrade my circuit board or not. … They were very efficient. Can't recommend them enough - will definitely use them again in future."},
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

# 1. A C Electrical (South) Ltd (Maidstone, Kent) – no website found ---------------------
made.append(lead(
    "ac-electrical-south", "#2B4C9B",
    {"name": "A C Electrical (South)", "short": "A C Electrical", "sub": "Electricians · Maidstone", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Maidstone", "county": "Kent",
     "phone": "01622 434362", "phone_tel": "01622434362", "email": "an.cormack@gmail.com",
     "hours": "Mon–Fri 8am–4:30pm", "company_line": "A C Electrical (South) Ltd · Company no. 03945288"},
    {"title": "A C Electrical (South) – Electricians in Maidstone, Kent",
     "description": "Fully qualified 18th Edition electricians in Maidstone with over 30 years' experience in domestic, commercial and industrial electrical work. Part P registered with NAPIT."},
    {"eyebrow": "Maidstone · Kent", "h1": "Electrical work,", "h1_accent": "no job too small.",
     "lead": "Fully qualified 18th Edition electrician with over 30 years' experience in domestic, commercial and industrial installations. Part P registered with NAPIT.",
     "img": ("1576446470246-499c738d1c8e", "Row of white circuit breakers in a fuse box")},
    ["Which? Trusted Trader", "Part P registered with NAPIT", "30+ years' experience", "18th Edition qualified"],
    ["Electrical installations", "Fuse boards", "Rewiring", "Electrical repairs", "Electrical testing", "EICRs", "Landlord safety certificates", "Electric showers", "Outdoor wiring", "LED lighting", "Emergency lighting", "EV charging"],
    {"eyebrow": "What we do", "heading": ["Electrical work,", "done properly."],
     "intro": "All electrical installation work undertaken. We complete a full survey of the work before providing a comprehensive no obligation quote.",
     "items": [
         svc("Installations", "All electrical installation work, for homes, businesses and industrial premises.", "bolt"),
         svc("Fuse boards & rewiring", "Fuse boards and rewiring.", "house"),
         svc("Testing & EICRs", "Electrical testing and Electrical Installation Condition Reports, including landlord safety certificates.", "shield"),
         svc("Repairs", "Electrical repairs and emergency call-outs.", "wrench"),
         svc("Lighting", "LED, outdoor, security and emergency lighting.", "bulb"),
         svc("EV charging", "Qualified to install commercial and industrial electric vehicle charging equipment.", "car"),
     ]},
    revs("a-c-electrical-south-ltd"),
    [["Installation", "bolt"], ["Fuse board / rewire", "house"], ["Testing / EICR", "shield"], ["Repair", "wrench"], ["Lighting", "bulb"], ["Something else", "other"]],
    [WHICH_FAQ("A C Electrical (South) Ltd"),
     {"q": "Are you registered?", "a": "Yes. We are Part P registered with NAPIT, fully qualified to the 18th Edition, and qualified to complete Electrical Inspection Condition Reports."},
     {"q": "Do you take on small jobs?", "a": "Yes. No job is too small. Most of our work comes through word of mouth and customer recommendations."},
     QUOTE_FAQ("01622 434362 or 07957 260214")],
    "Need an electrician in Maidstone?",
    ["Maidstone", "Kent", "the South East"],
    [],
))

# 2. CB Bathrooms Ltd (Dormansland, Lingfield, Surrey) – no website found -----------------
made.append(lead(
    "cb-bathrooms", "#2A7F8F",
    {"name": "CB Bathrooms", "short": "CB Bathrooms", "sub": "Bathrooms & Plumbing", "logo_icon": "drop",
     "trade": "Bathroom fitters & plumbers", "town": "Lingfield", "county": "Surrey",
     "phone": "07711 986582", "phone_tel": "07711986582", "email": "chrisbright@btinternet.com",
     "hours": "", "company_line": "CB Bathrooms Ltd · Company no. 13848356"},
    {"title": "CB Bathrooms – Bathroom Fitters & Plumbers in Lingfield, Surrey",
     "description": "Small family-run bathroom fitting and plumbing business in Lingfield, covering Edenbridge, Crawley, Tunbridge Wells, Crowborough and Tonbridge."},
    {"eyebrow": "Lingfield · Surrey", "h1": "Bathrooms fitted", "h1_accent": "with an eye for detail.",
     "lead": "We offer a complete bathroom fitting service including help and support with design ideas, and any aspect of plumbing work from a tap change to a complete house re-plumb.",
     "img": ("1638799869566-b17fa794c4de", "Bright bathroom with a bathtub next to a walk-in shower")},
    ["Which? Trusted Trader", "Small family business", "Help with design ideas", "Plumbing of all sizes"],
    ["Bathroom installation", "Bathroom refurbishment", "Wet rooms", "Accessible bathrooms", "Showers", "Electric showers", "Bathroom tiling", "Plastering", "Plumbing repairs", "Emergency plumbing", "Unvented cylinders", "Water softeners"],
    {"eyebrow": "What we do", "heading": ["Bathrooms and plumbing,", "start to finish."],
     "intro": "Most of our work has come from repeat business and personal recommendation. You can be assured of quality workmanship, an eye for detail and a professional, clean and tidy service.",
     "items": [
         svc("Bathroom installation", "A complete bathroom fitting service, including help and support with design ideas.", "drop"),
         svc("Refurbishments", "Bathroom refurbishments, tiling and plastering.", "brush"),
         svc("Wet rooms & showers", "Wet rooms, accessible bathrooms and showers, including electric showers.", "house"),
         svc("Plumbing", "Any aspect of plumbing work, from a tap change to a complete house re-plumb.", "wrench"),
         svc("Emergency plumbing", "Emergency plumbing services when something goes wrong.", "clock"),
         svc("Cylinders & softeners", "Unvented cylinder and water softener installation and maintenance.", "shield"),
     ]},
    revs("cb-plumbing-services-ltd"),
    [["New bathroom", "drop"], ["Refurbishment", "brush"], ["Wet room / shower", "house"], ["Plumbing", "wrench"], ["Emergency", "clock"], ["Something else", "other"]],
    [WHICH_FAQ("CB Bathrooms Ltd"),
     {"q": "Can you help with the design?", "a": "Yes. We offer a complete bathroom fitting service including help and support with design ideas."},
     {"q": "Do you do smaller plumbing jobs?", "a": "Yes. We can help with any aspect of plumbing work, from a tap change to a complete house re-plumb."},
     QUOTE_FAQ("07711 986582")],
    "Planning a new bathroom?",
    ["Lingfield", "Edenbridge", "Crawley", "Tunbridge Wells", "Crowborough", "Tonbridge"],
    [],
))

# 3. Abode Gas Ltd (Sellindge, Ashford, Kent) ---------------------------------------------
made.append(lead(
    "abode-gas", "#C0392B",
    {"name": "Abode Gas", "short": "Abode Gas", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Heating engineers & plumbers", "town": "Ashford", "county": "Kent",
     "phone": "07545 461403", "phone_tel": "07545461403", "email": "enquiries@abodegas.co.uk",
     "hours": "Mon–Sat 8am–9pm", "company_line": "Abode Gas Ltd · Company no. 10819606"},
    {"title": "Abode Gas – Heating Engineer & Plumber in Ashford, Kent",
     "description": "Friendly and reliable Gas Safe heating engineer near Ashford, Kent with 15+ years' experience: boiler repairs and installations, servicing, plumbing and bathrooms."},
    {"eyebrow": "Ashford · Kent", "h1": "A friendly, reliable", "h1_accent": "heating engineer.",
     "lead": "A fully qualified and highly skilled plumbing and heating company based in Kent. Gas Safe qualified, City and Guilds trained, with 15+ years' experience in the industry.",
     "img": ("1618840626133-54463084a141", "Close-up of a metal pipe")},
    ["Which? Trusted Trader", "Gas Safe registered", "No call-out fees", "Evening appointments"],
    ["Boiler repairs", "Boiler installation", "Boiler servicing", "Central heating repairs", "Plumbing repairs", "Bathrooms", "Gas cookers & hobs", "Gas fires", "Landlord services", "Unvented cylinders", "Power flushing", "Gas safety checks"],
    {"eyebrow": "What I do", "heading": ["Plumbing and heating,", "done right."],
     "intro": "Customers are very important to me. I show true dedication to meeting their exact needs, and this is what keeps them returning to me for plumbing and heating work time and time again.",
     "items": [
         svc("Boiler installation", "New boilers fitted. As a Vaillant approved installer I can offer extended manufacturer warranties.", "flame"),
         svc("Boiler repairs & servicing", "Boiler repairs, central heating repairs and boiler servicing.", "wrench"),
         svc("Plumbing", "Plumbing repairs, unvented cylinders and water softeners.", "drop"),
         svc("Bathrooms", "Bathroom transformations.", "house"),
         svc("Gas appliances", "Gas cookers, hobs and gas fires, plus gas safety testing.", "shield"),
         svc("Landlords", "Landlords property services.", "board"),
     ]},
    revs("abode-gas-ltd"),
    [["Boiler", "flame"], ["Repair / service", "wrench"], ["Plumbing", "drop"], ["Bathroom", "house"], ["Gas safety check", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("Abode Gas Ltd"),
     {"q": "Do you charge a call-out fee?", "a": "No. There are no call-out fees, and evening appointments are available."},
     {"q": "Are you qualified?", "a": "Yes. I am a fully qualified Gas Safe registered engineer, City and Guilds trained, and a Vaillant approved installer."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07545 461403. Quotations are free."}],
    "Need a heating engineer in Kent?",
    ["Ashford", "Kent"],
    [],
    free_quotes=True,
))

# 4. GH Plumbing & Heating Ltd (Wateringbury, Maidstone, Kent) ------------------------------
made.append(lead(
    "gh-plumbing-heating", "#1F6F43",
    {"name": "GH Plumbing & Heating", "short": "GH", "sub": "Plumbing & Heating", "logo_icon": "wrench",
     "trade": "Plumbing & heating engineers", "town": "Maidstone", "county": "Kent",
     "phone": "0800 211 8378", "phone_tel": "08002118378", "email": "gavin@gh-plumbing-heating.co.uk",
     "hours": "", "company_line": "GH Plumbing & Heating Ltd · Company no. 09056297"},
    {"title": "GH Plumbing & Heating – Boilers & Plumbing near Maidstone, Kent",
     "description": "Plumbing and heating engineer for homes in Kent and South East London: boiler installation, servicing and repair, central heating, power flushing and bathrooms."},
    {"eyebrow": "Maidstone · Kent & South East London", "h1": "Plumbing and heating,", "h1_accent": "prompt and professional.",
     "lead": "We are passionate about our work and we have the expertise and experience to provide an efficient and reliable service to all domestic properties in Kent and South East London.",
     "img": ("1599028274511-e02a767949a3", "White radiator beside a wooden window")},
    ["Which? Trusted Trader", "Rated 5.0 on Which?", "Kent & South East London", "Homes, landlords & builders"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Radiators", "Power flushing", "Underfloor heating", "Hot water cylinders", "Gas landlord certificates", "Showers & wet rooms", "Bathroom suites", "Small plumbing repairs"],
    {"eyebrow": "What we do", "heading": ["Boilers, heating", "and plumbing."],
     "intro": "Working with homeowners, builders, property management companies and housing associations. Each job receives the same high quality workmanship and customer service.",
     "items": [
         svc("Boilers", "We install Ideal and Vaillant boilers, and are experienced in fitting Bosch, Worcester, Glow-worm and Baxi.", "flame"),
         svc("Servicing & repair", "We service, commission and maintain boilers, water heaters, gas fires and cookers.", "wrench"),
         svc("Central heating", "Central heating installation, radiators, power flushing and underfloor heating.", "house"),
         svc("System protection", "A magnetic filter cleaned and serviced as part of your yearly boiler service.", "shield"),
         svc("Bathrooms", "Showers, wet rooms and bathroom suites.", "drop"),
         svc("Landlords", "Maintenance, servicing and installations, plus gas landlord certificates.", "board"),
     ]},
    revs("gh-plumbing-heating-ltd"),
    [["Boiler", "flame"], ["Service / repair", "wrench"], ["Central heating", "house"], ["Bathroom", "drop"], ["Landlord certificate", "board"], ["Something else", "other"]],
    [WHICH_FAQ("GH Plumbing & Heating Ltd"),
     {"q": "How do you choose the right boiler?", "a": "We carry out a whole house heat loss calculation to find the correct size of boiler, so you won't waste money or energy."},
     {"q": "Do you work for landlords?", "a": "Yes. We work with homeowners, builders, property management companies and housing associations, and provide gas landlord certificates."},
     QUOTE_FAQ("0800 211 8378")],
    "Need a plumber or heating engineer?",
    ["Maidstone", "Tonbridge", "Lenham", "Harrietsham", "Boughton Monchelsea", "Kent", "South East London"],
    [],
))

# 5. Asterisk Maintenance Ltd (Tyseley, Birmingham) ----------------------------------------
made.append(lead(
    "asterisk-maintenance", "#34495E",
    {"name": "Asterisk Maintenance", "short": "Asterisk", "sub": "Bathrooms & Maintenance", "logo_icon": "house",
     "trade": "Bathroom fitters & maintenance", "town": "Birmingham", "county": "West Midlands",
     "phone": "0121 608 6098", "phone_tel": "01216086098", "email": "info@asteriskmaintenance.com",
     "hours": "", "company_line": "Asterisk Maintenance Ltd · Company no. 08949333"},
    {"title": "Asterisk Maintenance – Bathrooms & Maintenance in Birmingham",
     "description": "Bathroom and kitchen fitting, plumbing, electrical, gas and general maintenance in Birmingham and Solihull since 1994, with a 24 hour emergency repair service."},
    {"eyebrow": "Birmingham · Solihull", "h1": "Beautiful bathrooms,", "h1_accent": "since 1994.",
     "lead": "Asterisk Maintenance have been creating and installing beautiful bathrooms and carrying out general maintenance in Birmingham and Solihull since 1994.",
     "img": ("1696987007764-7f8b85dd3033", "Modern bathroom with two sinks and a walk-in shower")},
    ["Which? Trusted Trader", "Established 1994", "24/7 emergency repairs", "In-house gas engineers & electricians"],
    ["Bathrooms", "Wet rooms", "Accessible bathrooms", "Kitchens", "Plumbing", "Electrical", "Heating & gas", "Boilers", "Drainage", "Plastering", "Tiling", "Painting & decorating"],
    {"eyebrow": "What we do", "heading": ["Bathrooms, kitchens", "and maintenance."],
     "intro": "All of our fitters have extremely high standards of plumbing, plastering, tiling and general building maintenance. We also have our own in house gas engineers and electricians.",
     "items": [
         svc("Bathrooms", "Bathroom installation and refurbishment, wet rooms and accessible bathrooms and showers.", "drop"),
         svc("Kitchens", "Kitchen installation and refurbishment.", "board"),
         svc("Plumbing & drainage", "Plumbing, emergency plumbing and drainage.", "wrench"),
         svc("Electrical", "Electrical installations, testing, repairs, fuse boards and rewiring.", "bolt"),
         svc("Heating & gas", "Boiler installation, repair and servicing, radiators and gas safety testing.", "flame"),
         svc("Plastering & decorating", "Plastering, tiling and painting and decorating.", "brush"),
     ]},
    revs("asterisk-maintenance-ltd"),
    [["Bathroom", "drop"], ["Kitchen", "board"], ["Plumbing", "wrench"], ["Electrical", "bolt"], ["Heating / gas", "flame"], ["Something else", "other"]],
    [WHICH_FAQ("Asterisk Maintenance Ltd"),
     {"q": "Do you do emergency repairs?", "a": "Yes. If you require emergency repairs within any of our covered areas, we offer a 24 hour service 7 days a week."},
     {"q": "What memberships do you hold?", "a": "We are members of IKBBI, Gas Safe, NAPIT, TrustMark and Age UK, and are also Safe Contractor accredited."},
     QUOTE_FAQ("0121 608 6098")],
    "Planning a new bathroom?",
    ["Birmingham", "Solihull", "Walsall", "Wolverhampton", "Redditch", "Coventry", "Bromsgrove", "Dudley", "West Bromwich"],
    [],
))

# 6. Able Cable Electricians Ltd (Chatham, Kent) -------------------------------------------
made.append(lead(
    "able-cable-electricians", "#6C3483",
    {"name": "Able Cable Electricians", "short": "Able Cable", "sub": "Electricians · Medway", "logo_icon": "bulb",
     "trade": "Electricians", "town": "Chatham", "county": "Kent",
     "phone": "01634 863350", "phone_tel": "01634863350", "email": "ablecableelec@aol.com",
     "hours": "Office 9am–5:30pm · out of hours 24/7", "company_line": "Able Cable Electricians Ltd · Company no. 10340104"},
    {"title": "Able Cable Electricians – Electricians in Chatham & Medway",
     "description": "Local family-run electricians in Chatham, Kent. NICEIC approved, with no call out charge and no hourly minimum, covering Medway, Maidstone and Swale."},
    {"eyebrow": "Chatham · Medway & Kent", "h1": "Local electricians,", "h1_accent": "no call-out charge.",
     "lead": "A local, family-run business. Fully NICEIC approved and Domestic Part P, with no call out charge and no hourly minimum.",
     "img": ("1600625311518-a41163c18107", "Blue and yellow electrical wires")},
    ["Which? Trusted Trader", "NICEIC approved", "No call-out, no hourly minimum", "Family run"],
    ["Electrical installations", "Electrical repairs", "Fuse boards", "Rewiring", "Electrical testing", "Landlord safety certificates", "Outdoor wiring", "Emergency electrician", "Domestic", "Commercial", "Industrial", "Lighting"],
    {"eyebrow": "What we do", "heading": ["Electrics for homes", "and businesses."],
     "intro": "Our small, family-run business works with domestic, commercial, and industrial clients, completing the highest standard of electrical services.",
     "items": [
         svc("Installations", "Electrical installations for domestic and commercial properties.", "bolt"),
         svc("Fuse boards & rewiring", "Fuse boards and rewiring.", "house"),
         svc("Testing & inspection", "Electrical testing, inspections and landlord safety certificates.", "shield"),
         svc("Repairs", "Electrical repairs for homes and business premises.", "wrench"),
         svc("Emergencies", "Urgent electrical services and repairs, 24 hours a day, seven days a week.", "clock"),
         svc("Outdoor electrics", "Outdoor electrical wiring.", "bulb"),
     ]},
    revs("able-cable-electricians-ltd"),
    [["Installation", "bolt"], ["Fuse board / rewire", "house"], ["Testing / certificate", "shield"], ["Repair", "wrench"], ["Emergency", "clock"], ["Something else", "other"]],
    [WHICH_FAQ("Able Cable Electricians Ltd"),
     {"q": "Do you charge for a call-out?", "a": "No. There is no call out charge and no hourly minimum."},
     {"q": "When can I reach you?", "a": "The office is open 9am to 5:30pm, and out of hours we are open 24 hours."},
     QUOTE_FAQ("01634 863350")],
    "Need an electrician in Medway?",
    ["Medway", "Chatham", "Gillingham", "Maidstone", "Sittingbourne", "Gravesend", "West Malling"],
    [],
))

print("\n".join(made))
