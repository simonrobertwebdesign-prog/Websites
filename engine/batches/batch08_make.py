"""Write engine/data/<slug>.json for batch 8 of preview leads (30 Nov 2026).

10 new leads from the scheduled evening run.
Every fact comes from the business's own Which? Trusted Traders page or its own website.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1758101755915-462eddc23f57": ("Toolmash Expo", "toolmash"),
    "1621905251189-08b45d6a269e": ("Emmanuel Ikwuegbu", "emmages"),
    "1660330589693-99889d60181e": ("Raze Solar", "razesolar"),
    "1635335874521-7987db781153": ("mostafa mahmoudi", "mostafa_mahmoudi24"),
    "1576446470246-499c738d1c8e": ("Mark Kats", "bulava92"),
    "1566417110090-6b15a06ec800": ("Troy Bridges", "esptroy"),
    "1766507680004-1c71007aefe5": ("dcbel", "privategrid"),
    "1600490819528-42405785433a": ("Evnex Ltd", "evnex"),
    "1660330589827-da8ab7dd3c02": ("Raze Solar", "razesolar"),
    "1655300283247-6b1924b1d152": ("Watt A Lot", "wattalot"),
    "1775259928422-779c18e32007": ("Christian Rebero Twahirwa", "achrislive"),
    "1700124113583-81aa99ea2aa2": ("alpha innotec", "alpha_innotec"),
    "1776860150250-757406c52438": ("alpha innotec", "alpha_innotec"),
    "1584622650111-993a426fbf0a": ("Lotus Design N Print", "lotusdnp"),
    "1593786267440-550458cc882a": ("Brett Jordan", "brett_jordan"),
    "1593012671976-1422185230fb": ("Brett Jordan", "brett_jordan"),
    "1585750629386-33bdc1431574": ("Gareth David", "gareth_david"),
    "1601760561441-16420502c7e0": ("Clay Elliot", "ibidsy"),
    "1682888813913-e13f18692019": ("Zac Gudakov", "zacgudakov"),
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

# 1. Sherwood Electrical Ltd (Twickenham) -----------------------------------------
made.append(lead(
    "sherwood-electrical", "#2E5E8C",
    {"name": "Sherwood Electrical", "short": "Sherwood", "sub": "Electrical", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Twickenham", "county": "London",
     "phone": "07944 155477", "phone_tel": "07944155477", "email": "stefanksherwood@gmail.com",
     "hours": "Mon–Fri 8am–6pm", "company_line": "Sherwood Electrical Ltd · Company no. 09661564"},
    {"title": "Sherwood Electrical – Electricians in Twickenham, London",
     "description": "A small electrical business in Twickenham with over 20 years’ experience. Rewiring, fuse boards, electrical testing, lighting, CCTV and electric vehicle charging points."},
    {"eyebrow": "Twickenham · London", "h1": "A small electrical business,", "h1_accent": "a solid service.",
     "lead": "We have been providing a good and solid service to our customers for over 20 years. We are proud of the work we do and we want you equally to be proud of what you are having done.",
     "img": ("1758101755915-462eddc23f57", "Electrician testing an electrical panel with a multimeter")},
    ["Which? Trusted Trader", "Over 20 years’ experience", "Rewiring & fuse boards", "EV charging points"],
    ["Rewiring", "Fuse boards", "Electrical testing", "Landlord safety certificates", "Electrical repairs", "Electric showers", "Outdoor wiring", "LED lighting", "Emergency lighting", "CCTV", "EV charging points"],
    {"eyebrow": "What we do", "heading": ["Wherever cabling", "is needed."],
     "intro": "We specialise in various fields where cabling is needed, from a few new sockets to a full rewire.",
     "items": [
         svc("Rewiring", "Full and partial rewires, electrical installations and repairs.", "house"),
         svc("Fuse boards", "New fuse boards and consumer units.", "bolt", "1576446470246-499c738d1c8e", "Row of white circuit breakers"),
         svc("Testing & certificates", "Electrical testing and landlord safety certificates.", "check"),
         svc("Lighting", "LED, outdoor, security and emergency lighting.", "bulb"),
         svc("CCTV & security", "CCTV installation and safe installation.", "shield"),
         svc("EV charging points", "Electric vehicle charging points for your home.", "car", "1766507680004-1c71007aefe5", "Electric car charger on a wooden wall"),
     ]},
    [rev("Stefan recently completed a full rewire of our house. We would highly recommend Stefan and will use him again in the future. We found he provided good advice, was responsive, communicated clearly, and his work was to a high standard. He worked hard to finish the job on time, and feel he was good value for money.", "Surrey"),
     rev("Stefan carried out an electrical installation test at our house prior to installation of electrical radiators throughout. The tests revealed a number of defects which needed to be dealt with and some upgrades needed to bring the house up to modern safety standards. The work was carried out thoroughly and efficiently and to budget. … I can thoroughly recommend Stefan.", "Greater London"),
     rev("Called after we had an electrical failure in our kitchen. Stefan asnswered call promptly and arranged to visit in the morning. Arrived on time and went about the fault diagnosis very efficiently, found a fault and resolved the problem.", "Greater London")],
    [["Rewire", "house"], ["Fuse board", "bolt"], ["Electrical testing", "check"], ["Lighting", "bulb"], ["EV charger", "car"], ["Something else", "other"]],
    [WHICH_FAQ("Sherwood Electrical"),
     {"q": "How long have you been going?", "a": "We have been providing a good and solid service to our customers for over 20 years."},
     {"q": "Do you deal with electrical emergencies?", "a": "Yes. Electrical emergency services are one of the things we offer, along with repairs, testing and full rewires."},
     QUOTE_FAQ("07944 155477")],
    "Need an electrician?",
    ["Twickenham", "London"],
    ["1576446470246-499c738d1c8e", "1766507680004-1c71007aefe5"],
))

# 2. DNH Electrical Contractors Ltd (Chilcompton, Radstock) -----------------------
made.append(lead(
    "dnh-electrical", "#B5482A",
    {"name": "DNH Electrical Contractors", "short": "DNH", "sub": "Electrical Contractors", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Radstock", "county": "Somerset",
     "phone": "07393 998783", "phone_tel": "07393998783", "email": "info@dnhelectrical.co.uk",
     "hours": "", "company_line": "DNH Electrical Contractors Ltd · Company no. 13328701"},
    {"title": "DNH Electrical Contractors – Electricians in Chilcompton, Radstock & Somerset",
     "description": "A family firm with nearly 70 years of experience in electrical installation. NICEIC registered, fully insured and DBS checked. Rewiring, fuse boards, testing and repairs."},
    {"eyebrow": "Chilcompton · Radstock · Somerset", "h1": "A family firm of", "h1_accent": "electricians.",
     "lead": "We are a family firm with nearly 70 years of experience in the electrical installation business. We are NICEIC registered contractors and fully insured.",
     "img": ("1660330589693-99889d60181e", "Electrician using a screwdriver on an electrical panel")},
    ["Which? Trusted Trader", "NICEIC registered", "Fully insured", "DBS checked"],
    ["Rewiring", "Older properties", "Fuse boards", "Electrical installations", "Electrical repairs", "Electrical testing", "Landlord safety certificates", "Electric showers", "Outdoor wiring"],
    {"eyebrow": "What we do", "heading": ["Every kind of electrical", "installation."],
     "intro": "We cover all aspects of electrical installation with the exception of solar and renewables.",
     "items": [
         svc("Rewiring older properties", "We excel in rewiring and refurbishing of older properties.", "house"),
         svc("Smaller jobs too", "We can easily carry out much smaller installations with our team of four.", "wrench"),
         svc("Fuse boards", "New fuse boards and consumer units.", "bolt", "1635335874521-7987db781153", "Wired fuse box"),
         svc("Testing & certificates", "Electrical testing and landlord safety certificates.", "check"),
         svc("Showers & outdoor wiring", "Electric showers and outdoor electrical wiring, including garden sockets.", "drop"),
         svc("Repairs & fault finding", "Electrical repairs and tracking down faults.", "search", "1601760561441-16420502c7e0", "Kitchen with pendant lights"),
     ]},
    [rev("From my very first contact with Neil at DNH Electrical, the experience was nothing short of excellent. Neil was efficient, friendly, and quick to respond, which gave me immediate confidence in the company. They installed a new additional fuse box in the garage and added several electric sockets around the garden—all done to a superb standard. … I wouldn’t hesitate to recommend DNH Electrical to anyone.", "Bath and North East Somerset"),
     rev("Neil was friendly and professional. He turned up as arranged and systematically checked all the light fittings, RCDs and switches to locate the root cause of our intermittent light circuit problem. I would recommend DNH based on my recent experience.", "Bath and North East Somerset"),
     rev("Neil from DNH answered my query for work very promptly and attended the following week to fix the wiring on my newly purchased hob. Neil was very pleasant, thorough and professional completing the work swiftly and also told me that the job was not as big as I had described. I was appreciative of the honesty and will definitely be using DNH again. Highly Recommended!", "Somerset")],
    [["Rewire", "house"], ["Fuse board", "bolt"], ["Electrical testing", "check"], ["Fault or repair", "wrench"], ["Outdoor sockets", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("DNH Electrical Contractors"),
     {"q": "Are you registered and insured?", "a": "Yes. We are NICEIC registered contractors and fully insured. We all are DBS checked to the highest level."},
     {"q": "Do you install solar panels?", "a": "Not at the moment. We cover all aspects of electrical installation with the exception of solar and renewables."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07393 998783 for a no-obligation quote or an informal discussion about your project, big or small."}],
    "Need an electrician?",
    ["Chilcompton", "Radstock", "Somerset"],
    ["1635335874521-7987db781153", "1601760561441-16420502c7e0"],
))

# 3. Archway Builders Ltd (Gloucester) --------------------------------------------
made.append(lead(
    "archway-builders", "#8A5A3B",
    {"name": "Archway Builders", "short": "Archway", "sub": "Builders", "logo_icon": "hammer",
     "trade": "Builders", "town": "Gloucester", "county": "Gloucestershire",
     "phone": "07804 025499", "phone_tel": "07804025499", "email": "andy@archwaybuildersltd.co.uk",
     "hours": "Mon–Sat 8am–5pm", "company_line": "Archway Builders Ltd · Company no. 11270985"},
    {"title": "Archway Builders – Family Run Builders in Gloucester",
     "description": "A family run building business in Gloucester. Extensions, garage and loft conversions, conservatories, brickwork, groundwork and underpinning, patios and driveways."},
    {"eyebrow": "Gloucester · Gloucestershire", "h1": "Building work with", "h1_accent": "attention to detail.",
     "lead": "We are a family run business that provides a high attention to detail service on all our work.",
     "img": ("1593786267440-550458cc882a", "Brick house extension being built")},
    ["Which? Trusted Trader", "Family run", "Extensions & conversions", "Patios & driveways"],
    ["Extensions", "Garage conversions", "Loft conversions", "Conservatories", "Brickwork", "Foundations", "Underpinning", "Patios", "Driveways", "Natural stone", "Fencing"],
    {"eyebrow": "What we do", "heading": ["From foundations", "to finishing."],
     "intro": "As a small business we take care over every job, from extensions and conversions to patios and garden walls.",
     "items": [
         svc("Extensions", "House extensions and general building services.", "house", "1593012671976-1422185230fb", "Inside a house extension during building work"),
         svc("Conversions", "Garage conversions and loft conversions.", "hammer"),
         svc("Brickwork", "Bricklaying and brick walls.", "board", "1585750629386-33bdc1431574", "Close-up of a brick wall"),
         svc("Groundwork", "Foundations and underpinning.", "shield"),
         svc("Patios & driveways", "Patio and driveway installation, including natural stone.", "check"),
         svc("Conservatories & fencing", "Conservatories and fencing.", "leaf"),
     ]},
    [rev("We had a conservatory that was suffering subsidence and movement. Underpinning and rebuilding of the the base walls on one side whilst retaining the UPVC glazing above and inner walls was required. Andy attended onsite and took a look and was on the same page immediately. He and his team performed the work within the promised time frame, to a good standard and were punctual and tidied up afterwards. … We now feel we finally after a lot of searching have a builder we can trust to call upon for any future works we may have.", "Gloucestershire"),
     rev("We called Andy to carry out remedial work on our garden which was severely damaged following extensive groundwork on site. This included renewing concrete paths, building a step, decorative wall and patio, laying a new lawn and gravelling where necessary. … The end result was a well-thought-out and well-executed garden renovation along with a perfect lawn, all of which surpassed our expectations. … Andy is extremely friendly, accommodating, punctual and trustworthy, qualities greatly appreciated when someone is doing major or any work, on your property.", "Gloucestershire")],
    [["Extension", "house"], ["Conversion", "hammer"], ["Brickwork", "board"], ["Underpinning", "shield"], ["Patio or driveway", "check"], ["Something else", "other"]],
    [WHICH_FAQ("Archway Builders"),
     {"q": "What kind of work do you do?", "a": "Extensions, garage and loft conversions, conservatories, brickwork, foundations and underpinning, patios, driveways and fencing."},
     {"q": "Can you do the garden as well as the building work?", "a": "Yes. Alongside building work we lay patios and driveways, including natural stone, and put up fencing."},
     QUOTE_FAQ("07804 025499")],
    "Planning some building work?",
    ["Gloucester", "Gloucestershire"],
    ["1593012671976-1422185230fb", "1585750629386-33bdc1431574"],
))

# 4. Allibone Electrical Services Limited (Farnham) -------------------------------
made.append(lead(
    "allibone-electrical", "#C9881E",
    {"name": "Allibone Electrical Services", "short": "Allibone", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Farnham", "county": "Surrey",
     "phone": "020 3015 6438", "phone_tel": "02030156438", "email": "info@allibone-electrical.co.uk",
     "hours": "Mon–Sat 8am–6pm", "company_line": "Allibone Electrical Services Limited · Company no. 09546250"},
    {"title": "Allibone Electrical Services – Electricians in Farnham, Surrey",
     "description": "Electricians in Badshot Lea, Farnham for residential & commercial customers. Lighting & power, fuseboard upgrades, rewires, security, fire alarms, inspection & testing and PAT testing."},
    {"eyebrow": "Farnham · Surrey", "h1": "Switch on to", "h1_accent": "exceptional service.",
     "lead": "For residential & commercial customers. All areas of electrical installation covered, from lighting and power to rewires, security and inspection & testing.",
     "img": ("1566417110090-6b15a06ec800", "Breakers inside an electrical panel")},
    ["Which? Trusted Trader", "Residential & commercial", "Free estimates", "Inspection & testing"],
    ["Lighting & power", "Fuseboard upgrades", "Rewires", "Energy saving", "Security", "CCTV", "Door entry", "Fire alarms", "Emergency lighting", "Home entertainment", "Landlord certificates", "PAT testing", "BT & data"],
    {"eyebrow": "What we do", "heading": ["All areas of electrical", "installation."],
     "intro": "Internal and external work for homes and businesses, all covered by one team.",
     "items": [
         svc("Lighting & power", "Internal & external lighting and power, plus energy saving.", "bulb", "1682888813913-e13f18692019", "Kitchen with lighting over an island"),
         svc("Fuseboards & rewires", "Fuseboard upgrades and full rewires.", "bolt", "1635335874521-7987db781153", "Wired fuse box"),
         svc("Inspection & testing", "Inspection & testing, landlord certificates and PAT testing.", "check"),
         svc("Security", "Alarms, CCTV, access control and door entry systems.", "shield"),
         svc("Fire alarms & emergency lighting", "Fire alarm and emergency lighting installation.", "sparkle"),
         svc("Home entertainment & data", "Home entertainment, smart home, BT & data.", "house"),
     ]},
    [rev("We had a problem with repeated electricity outages at our house. Simon who came to investigate the problem was prompt, polite and friendly. He located the fault, corrected it and we were up and running again. Samantha in the office deals very efficiently with the admin. We're very impressed and would definitely recommend.", "Surrey"),
     rev("I needed additional power in the kitchen, including running a new supply from the fuse board, old sockets and light switches upgraded and a replacement cooker extractor with spur. Simon drew up a detailed schedule of works and costs which closely matched the final cost. … They have transformed my use of the kitchen, and the look of the kitchen and sitting room. I am very pleased, I will definitely be using Allibone again. Brilliant team work.", "Hampshire"),
     rev("We had smoke and heat alarms fitted; the service and professionalism was exceptional and, when asked to check some faulty down lighters, they were not only checked but replaced all on the same job. We are delighted with the service we have received and would certainly recommend Allibone.", "Surrey")],
    [["Lighting or sockets", "bulb"], ["Fuseboard or rewire", "bolt"], ["Testing or certificate", "check"], ["Security or alarms", "shield"], ["Fire alarm", "sparkle"], ["Something else", "other"]],
    [WHICH_FAQ("Allibone Electrical Services"),
     {"q": "Do you work for businesses?", "a": "Yes. We work for residential & commercial customers, including fire alarm & emergency lighting, inspection & testing and PAT testing."},
     {"q": "Do you install security systems?", "a": "Yes. We install alarms, CCTV, access control and door entry systems."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 020 3015 6438 for a free estimate."}],
    "Need an electrician?",
    ["Farnham", "Badshot Lea", "Surrey"],
    ["1682888813913-e13f18692019", "1635335874521-7987db781153"],
    free_quotes=True,
))

# 5. M & M Gas Services Limited (London Colney, St Albans) ------------------------
made.append(lead(
    "mm-gas-services", "#D0452B",
    {"name": "M&M Gas Services", "short": "M&M Gas", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Plumbing & heating engineers", "town": "St Albans", "county": "Hertfordshire",
     "phone": "01727 826813", "phone_tel": "01727826813", "email": "m_m_gas@yahoo.co.uk",
     "hours": "Mon–Fri 8am–5pm, Sat 8am–12pm", "company_line": "M & M Gas Services Limited · Company no. 06622813"},
    {"title": "M&M Gas Services – Plumbers & Heating Engineers in St Albans, Hertfordshire",
     "description": "Family-run, Gas Safe registered plumbers and heating engineers in St Albans. Boilers, central heating, underfloor heating, air source heat pumps, bathrooms and plumbing."},
    {"eyebrow": "St Albans · London Colney · Hertfordshire", "h1": "Family-run plumbing", "h1_accent": "and heating.",
     "lead": "We are certified Gas Safe plumbers and heating engineers covering St Albans, London Colney, Hemel Hempstead, Bricket Wood and Hatfield. We cover anything from a dripping tap, to full plumbing and heating systems.",
     "img": ("1700124113583-81aa99ea2aa2", "Air source heat pump outside a house")},
    ["Which? Trusted Trader", "Gas Safe registered", "Family-run", "Air source heat pumps"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Radiators", "Power flushing", "Underfloor heating", "Air source heat pumps", "Bathrooms", "Wet rooms", "Unvented cylinders", "Gas safety testing", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["From a dripping tap", "to a heat pump."],
     "intro": "Gas, plumbing and heating services for homes across St Albans and Hertfordshire.",
     "items": [
         svc("Boilers", "Boiler installation, servicing and repair.", "flame"),
         svc("Air source heat pumps", "Air source heat pump systems, including hot water cylinders.", "leaf", "1776860150250-757406c52438", "Heat pumps on the wall of a house"),
         svc("Central & underfloor heating", "Radiators and central heating, underfloor heating and power flushing.", "house"),
         svc("Bathrooms", "Bathroom design, installation and refurbishment, wet rooms, tiling and accessible bathrooms and showers.", "drop", "1584622650111-993a426fbf0a", "Modern bathroom with a shower"),
         svc("Plumbing", "Emergency plumbing, unvented cylinders, immersion heaters and water softeners.", "wrench"),
         svc("Gas safety", "Gas safety testing and inspection, gas cookers, and gas fire repair and servicing.", "shield"),
     ]},
    [rev("Shaun and his team did a truly excellent job installing a new hot water system and boiler in our Victorian property. They were joys to have around the house for a few days. Thank you so much indeed.", "Greater London"),
     rev("Heat pump failed to deliver hot water to underfloor heating system during a very cold week. Contacted M&M and spoke with Shaun who more or less diagnosed problem over the phone. He arrived the next morning and within fifteen minutes had confirmed the diagnosis and rectified the problem. Excellent, friendly and efficient service thoroughly recommend this company.", "Central Bedfordshire"),
     rev("We were having a heat pump system put in to replace our old storage heaters. Shaun talked us threw the whole system in easy to understand language. … The job was finished in a week and we were left with just a small amount of decorating where two old heaters were. … Totally professional and felt comfortable with the team in our house. Highly recommend them and will definitely use them for our servicing.", "Central Bedfordshire")],
    [["Boiler", "flame"], ["Heat pump", "leaf"], ["Central heating", "house"], ["Bathroom", "drop"], ["Plumbing", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("M&M Gas Services"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. We are certified Gas Safe plumbers and heating engineers."},
     {"q": "Do you install heat pumps?", "a": "Yes. We install air source heat pumps as well as boilers, central heating and underfloor heating."},
     {"q": "Which areas do you cover?", "a": "We're based in St Albans and cover St Albans, London Colney, Hemel Hempstead, Bricket Wood and Hatfield."},
     QUOTE_FAQ("01727 826813")],
    "Need a plumber or heating engineer?",
    ["St Albans", "London Colney", "Hemel Hempstead", "Bricket Wood", "Hatfield"],
    ["1776860150250-757406c52438", "1584622650111-993a426fbf0a"],
))

# 6. ADMK Electrical Ltd (Milton Keynes) ------------------------------------------
made.append(lead(
    "admk-electrical", "#1F7A6D",
    {"name": "ADMK Electrical", "short": "ADMK", "sub": "Electrical", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Milton Keynes", "county": "Buckinghamshire",
     "phone": "07813 722645", "phone_tel": "07813722645", "email": "adam@admkelectrical.co.uk",
     "hours": "Mon–Fri 8am–6pm", "company_line": "ADMK Electrical Ltd · Company no. 16172171"},
    {"title": "ADMK Electrical – Electricians in Milton Keynes",
     "description": "Fully qualified, fully insured electricians in Milton Keynes. Domestic and commercial electrics, CCTV, smart home, EV charging and data networking."},
    {"eyebrow": "Milton Keynes · Shenley Church End", "h1": "Powering", "h1_accent": "your world.",
     "lead": "Installations, repairs, maintenance and more for homeowners, business owners and property managers in Milton Keynes and surrounding areas. Our fully qualified, fully insured and verified team is ready to handle all your electrical needs.",
     "img": ("1660330589827-da8ab7dd3c02", "Electrician working on an electrical meter")},
    ["Which? Trusted Trader", "Fully qualified & insured", "Domestic & commercial", "EV chargers"],
    ["Sockets & switches", "Full rewires", "Fuse boards", "Electrical testing", "Commercial electrics", "CCTV", "Smart home", "EV chargers", "Data & networking", "LED lighting", "Garden electrics"],
    {"eyebrow": "What we do", "heading": ["Big or small,", "the same care."],
     "intro": "We believe that the job, no matter how big or small, should be carried out with the same care and attention every single time.",
     "items": [
         svc("Domestic", "From switches to sockets, additional electrical points to full re-wires, we handle all your domestic electrical needs.", "house"),
         svc("Commercial", "Tailored solutions to keep your business running both smoothly and efficiently.", "board"),
         svc("CCTV", "From wired to wire-less and even 4G solar powered solutions.", "shield"),
         svc("Smart home", "Wireless switching, remote heating controls and much more.", "bulb", "1601760561441-16420502c7e0", "Kitchen with pendant lights"),
         svc("EV charging", "EV chargers for both commercial and domestic premises.", "car", "1766507680004-1c71007aefe5", "Electric car charger on a wooden wall"),
         svc("Data & networking", "Data and networking services to keep you connected.", "bolt"),
     ]},
    [rev("We wanted an outdoor socket, power sockets to our garden house, new outdoor security light, a Building Regs update to our circuit board and as it turned out correcting some jiggery pokery with the wiring to our garage. It was easy to arrange a visit and quote from Adam and arrange a subsequent date to undertake the work which was expertly completed as per quote. Adam gives a friendly knowledgeable service and we would have no hesitation in recommending him…", "Milton Keynes"),
     rev("We broke the glass of the induction hob on Tuesday evening, ordered a replacement for Wednesday evening, then found Adam on the Which Trusted Trader web site. He gave us an estimate, and agreed to come out on Thursday morning to remove the old hob and fit the new one. He arrived on time, was very pleasant and did the job as requested at a reasonable price. … He is easy to deal with and clearly very responsive.", "Milton Keynes"),
     rev("We met Adam as the electrician employed to do the electrical work for our new kitchen which included the relocation of our consumer unit. Being impressed with his work on our new kitchen we asked Adam to do some smaller jobs for us … We are very pleased with all the work Adam has done and would not hesitate to recommend him for jobs big & small.", "West Northamptonshire")],
    [["Sockets or lighting", "bulb"], ["Rewire or fuse board", "bolt"], ["EV charger", "car"], ["CCTV", "shield"], ["Smart home", "house"], ["Something else", "other"]],
    [WHICH_FAQ("ADMK Electrical"),
     {"q": "Are you qualified and insured?", "a": "Yes. Our team is fully qualified, fully insured and verified."},
     {"q": "Do you install EV chargers?", "a": "Yes, on both commercial and domestic premises."},
     {"q": "Which areas do you cover?", "a": "Milton Keynes and surrounding areas."},
     QUOTE_FAQ("07813 722645")],
    "Need an electrician?",
    ["Milton Keynes", "Surrounding areas"],
    ["1601760561441-16420502c7e0", "1766507680004-1c71007aefe5"],
))

# 7. J & M Electrical West London Ltd (West Drayton) ------------------------------
made.append(lead(
    "jm-electrical-west-london", "#5B3FA0",
    {"name": "J&M Electrical", "short": "J&M", "sub": "Electrical West London", "logo_icon": "bolt",
     "trade": "Electricians", "town": "West Drayton", "county": "West London",
     "phone": "01895 420987", "phone_tel": "01895420987", "email": "info@jandmelectrical.org.uk",
     "hours": "Mon–Fri 7am–7pm", "company_line": "J & M Electrical West London Ltd · Company no. 08646108"},
    {"title": "J&M Electrical – NICEIC Approved Electricians in West Drayton, West London",
     "description": "Commercial & domestic electrical work in West London & beyond. NICEIC approved contractor, Dimplex Approved Partner and OLEV approved installer, with over 40 years’ experience."},
    {"eyebrow": "West Drayton · West London", "h1": "Commercial & domestic", "h1_accent": "electrical work.",
     "lead": "Commercial & domestic electrical work carried out in West London & beyond. As an NICEIC approved contractor, including Dimplex & OLEV approved installers, you can have complete peace of mind.",
     "img": ("1621905251189-08b45d6a269e", "Electrician in a hard hat on a building site")},
    ["Which? Trusted Trader", "NICEIC approved contractor", "Over 40 years’ experience", "Free quotes"],
    ["Rewires", "Fuse boards", "EV charging points", "Storage heating", "Dimplex Quantum", "Emergency lighting", "LED lighting", "Outdoor lighting", "Electrical testing", "Landlord certificates", "3 phase distribution"],
    {"eyebrow": "What we do", "heading": ["Homes and businesses,", "on time and on budget."],
     "intro": "Whatever the electrical service required, we can help with competitive free quotes and advice.",
     "items": [
         svc("Domestic", "Complete rewires, fuse boards, lighting and repairs, qualified to the IET BS7671 2018.", "house", "1576446470246-499c738d1c8e", "Row of white circuit breakers"),
         svc("Commercial", "Industrial and commercial installations, from 3 phase distribution and LV networks to emergency lighting maintenance.", "board"),
         svc("EV charging points", "We are an approved OLEV installer.", "car", "1600490819528-42405785433a", "Electric car charging beside a brick wall"),
         svc("Electric & storage heating", "We are a Dimplex Approved Partner for electric heating such as Quantum.", "flame"),
         svc("Emergency lighting", "Emergency lighting installation and annual testing.", "bulb"),
         svc("Testing & certificates", "Electrical testing and landlord safety certificates.", "check"),
     ]},
    [rev("Work carried out quickly and efficiently. Any mess cleaned up before completion. would recommend this company to everyone. First class friendly service.", "Greater London"),
     rev("Second time I have used J&M Electrical because their work is superb, and I can’t recommend them highly enough! Mark & Ben replaced my very old storage heaters with new Dimplex Quantum, fitted an immersion timer and also went above & beyond. … Installation is never straightforward, because I live in an old converted warehouse. Super helpful and kind. Thanks again chaps", "Greater London"),
     rev("I'd highly recommend J&M Electrical. Mark & Ben installed Dimplex Quantum storage heaters and a Q-Rad for me today. They've been very helpful in email correspondence beforehand, and were efficient, friendly and helpful today. They went above and beyond and helped me with a couple of other bits and bobs too.", "Surrey")],
    [["Rewire or fuse board", "bolt"], ["EV charger", "car"], ["Storage heaters", "flame"], ["Lighting", "bulb"], ["Commercial work", "board"], ["Something else", "other"]],
    [WHICH_FAQ("J&M Electrical"),
     {"q": "Are you NICEIC approved?", "a": "Yes. We are a part P NICEIC Approved registered contractor, qualified to the IET BS7671 2018."},
     {"q": "Do you install storage heaters?", "a": "Yes. We are a Dimplex Approved Partner for electric heating such as Quantum."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01895 420987 for a free quote."}],
    "Need an electrician?",
    ["West Drayton", "West London"],
    ["1576446470246-499c738d1c8e", "1600490819528-42405785433a"],
    free_quotes=True,
))

# 8. LKT Electrical Services Limited (Bicester) -----------------------------------
made.append(lead(
    "lkt-electrical", "#0B6FB8",
    {"name": "LKT Electrical Services", "short": "LKT", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Bicester", "county": "Oxfordshire",
     "phone": "0800 772 3124", "phone_tel": "08007723124", "email": "info@lktelectricalservices.co.uk",
     "hours": "24 hour emergency call outs", "company_line": "LKT Electrical Services Limited · Company no. 06224476"},
    {"title": "LKT Electrical Services – Electricians & EV Charge Points in Bicester, Oxfordshire",
     "description": "Family-run electricians in Bicester, set up in 2007. NICEIC-approved and Part-P registered. Domestic, commercial and industrial electrics, EICRs and EV charge points, with 24 hour emergency call outs."},
    {"eyebrow": "Bicester · Oxfordshire", "h1": "Electrical services", "h1_accent": "& EV charging.",
     "lead": "First-class, reliable services for all your electrical needs, placing an emphasis on high quality and exceptional customer care. Fast friendly service, fully qualified & fully insured.",
     "img": ("1660330589693-99889d60181e", "Electrician using a screwdriver on an electrical panel")},
    ["Which? Trusted Trader", "NICEIC-approved", "Family-run since 2007", "24 hour call outs"],
    ["Domestic wiring", "Commercial works", "Industrial works", "EICRs", "EV chargers", "Fuseboard replacements", "Fire alarms", "Intruder alarms", "Landscape lighting", "LED lighting", "Heating installations", "Kitchens & bathrooms"],
    {"eyebrow": "What we do", "heading": ["Homes, businesses", "and EV chargers."],
     "intro": "Six qualified electricians and two electrical apprentices, working for homeowners, builders, estate agents, developers, local government and small businesses.",
     "items": [
         svc("Domestic wiring", "Rewires, fuseboard replacements, sockets, lighting and repairs.", "house", "1682888813913-e13f18692019", "Kitchen with lighting over an island"),
         svc("EV charge points", "Electric vehicle charge point installations at home and at work.", "car", "1766507680004-1c71007aefe5", "Electric car charger on a wooden wall"),
         svc("Commercial & industrial", "Commercial and industrial electrical works.", "board"),
         svc("Testing & EICRs", "Testing and inspections, including EICRs.", "check"),
         svc("Fire & intruder alarms", "Fire alarm and intruder alarm installation.", "shield"),
         svc("Lighting", "LED lighting, landscape lighting and energy saving bulbs.", "bulb"),
     ]},
    [rev("Alex installed our EV charger. He was very friendly and helpful. His work was completed to a great standard and he was very informative about how to use the charger. I was very happy with the whole install and process.", "West Northamptonshire"),
     rev("I had my home charger fitted today which required an internal routing and then into the garden. The work was completed really well with regular check-ins to ensure I was happy with progress. Very tidy work and done with a smile despite some unexpected challenges. Would definitely recommend them again.", "Warwickshire"),
     rev("Liam arrived promptly and was courteous. He did a great job. Was clean and tidy and even waited when I had to go out and he finished.", "Gloucestershire")],
    [["EV charger", "car"], ["Rewire or fuseboard", "bolt"], ["EICR or testing", "check"], ["Lighting", "bulb"], ["Alarms", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("LKT Electrical Services"),
     {"q": "Who are LKT?", "a": "LKT Electrical Services was set up by Lee Thomas in 2007, and is now a well-established family-run operation with 6 qualified electricians and 2 electrical apprentices."},
     {"q": "Are you registered?", "a": "Yes. We are NICEIC-approved installers and Part-P registered, and all our work is fully insured."},
     {"q": "Do you offer emergency call outs?", "a": "Yes. We offer 24 hour emergency call outs on 0800 772 3124 or 07436 932200."},
     {"q": "Which areas do you cover?", "a": "We're located in Bicester and operate throughout Oxfordshire, Berkshire, Buckinghamshire, Hertfordshire, Gloucestershire, Northamptonshire & Warwickshire."}],
    "Need an electrician or an EV charger?",
    ["Bicester", "Oxfordshire", "Berkshire", "Buckinghamshire", "Hertfordshire", "Gloucestershire", "Northamptonshire", "Warwickshire"],
    ["1682888813913-e13f18692019", "1766507680004-1c71007aefe5"],
))

# 9. Tethys Energy Ltd (Caversham, Reading) ---------------------------------------
made.append(lead(
    "tethys-energy", "#E0A21B",
    {"name": "Tethys Energy", "short": "Tethys", "sub": "Energy", "logo_icon": "sparkle",
     "trade": "Solar PV & battery installers", "town": "Reading", "county": "Berkshire",
     "phone": "0118 334 1374", "phone_tel": "01183341374", "email": "jason@tethys-energy.com",
     "hours": "Mon–Fri 8am–5pm", "company_line": "Tethys Energy Ltd · Company no. 08824024"},
    {"title": "Tethys Energy – Solar Panels, Batteries & EV Chargers in Reading, Berkshire",
     "description": "Solar PV and battery storage for homes and businesses around Berkshire since 2013. Solar panels, Tesla Powerwall 3, EV charge points, hot water storage and solar maintenance."},
    {"eyebrow": "Caversham · Reading · Berkshire", "h1": "Solar panels and", "h1_accent": "battery storage.",
     "lead": "Incorporated in 2013, Tethys Energy has been providing solar PV and battery storage solutions to home owners and businesses around Berkshire and the local area for a decade.",
     "img": ("1655300283247-6b1924b1d152", "Solar panels on a house roof")},
    ["Which? Trusted Trader", "NAPIT, RECC & MCS", "Tesla Powerwall 3 installers", "Since 2013"],
    ["Solar panels", "Solar batteries", "Tesla Powerwall 3", "EV charge points", "Flat roof solar", "Ground mount solar", "Hot water storage", "Solar maintenance", "Solar panel cleaning", "Solar PV repair"],
    {"eyebrow": "What we do", "heading": ["Bespoke solar", "for your home."],
     "intro": "We offer a highly personalised service to make sure the solar system we install is the right one for your needs and your property.",
     "items": [
         svc("Solar panels", "Complete solar panel and energy installation service, including flat roof and ground mount panels.", "sparkle"),
         svc("Battery storage", "Solar batteries, and certified Tesla Powerwall 3 installers for your home.", "bolt"),
         svc("EV charge points", "Electric vehicle charge points to go with your solar system.", "car", "1775259928422-779c18e32007", "Electric car charging at a home with solar panels"),
         svc("Hot water storage", "Hot water storage and solar water heating.", "drop"),
         svc("Maintenance & repair", "Solar maintenance, solar PV repair and solar panel cleaning.", "wrench"),
         svc("Homes & businesses", "Solar PV and battery storage solutions for home owners and businesses.", "house", "1600490819528-42405785433a", "Electric car charging beside a brick wall"),
     ]},
    [rev("Fitted battery and Solar Panels on Garage. The work was to an excellent standard and fitted very efficiently. I would recommend them.", "Hampshire"),
     rev("Jason and his team did an excellent job installing our Solar and Sigenergy battery system. They delivered exactly what we wanted, were on time and kept us well informed at all stages. They were also flexible when we had specific requirements that were important to us to enable flexibility in the future with possible expansion. The work was delivered on budget.", "Hampshire"),
     rev("We were very impressed with the Tethys team: -clear explanation of the way in which the battery would work, its fit with our existing solar panels, and the option of installing extra panels. -straightforward quotes. -well-planned task, undertaken on time -good explanation of how the system works -very reasonably priced -excellent handover pack", "Berkshire")],
    [["Solar panels", "sparkle"], ["Battery", "bolt"], ["EV charger", "car"], ["Maintenance or repair", "wrench"], ["Hot water", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Tethys Energy"),
     {"q": "How long have you been installing solar?", "a": "Tethys Energy was incorporated in 2013 and has been providing solar PV and battery storage solutions around Berkshire for a decade."},
     {"q": "Do you install Tesla Powerwall?", "a": "Yes. We are certified Tesla Powerwall 3 installers."},
     {"q": "Can you add a battery to my existing panels?", "a": "Yes. We install solar batteries, including alongside existing solar panels."},
     QUOTE_FAQ("0118 334 1374")],
    "Thinking about solar or a battery?",
    ["Reading", "Caversham", "Berkshire"],
    ["1775259928422-779c18e32007", "1600490819528-42405785433a"],
))

# 10. PJC Electrical Services Limited (Hare Hatch, Reading) -----------------------
made.append(lead(
    "pjc-electrical", "#1B4D3E",
    {"name": "PJC Electrical", "short": "PJC", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Reading", "county": "Berkshire",
     "phone": "0118 909 9377", "phone_tel": "01189099377", "email": "office@pjc-electrical.co.uk",
     "hours": "", "company_line": "PJC Electrical Services Limited · Company no. 06551686"},
    {"title": "PJC Electrical – NICEIC Approved Electricians in Reading, Berkshire",
     "description": "Professional electricians based in Reading for homeowners, landlords and businesses across Reading, Maidenhead, Wokingham and Henley-on-Thames. Installations, EICRs, emergency call outs and lighting."},
    {"eyebrow": "Reading · Berkshire", "h1": "Professional electricians", "h1_accent": "in Reading.",
     "lead": "A trusted team of professional electricians based in Reading, delivering exceptional workmanship and reliable service. From small repairs and upgrades to full electrical installations, we approach every project with professionalism, attention to detail, and care.",
     "img": ("1758101755915-462eddc23f57", "Electrician testing an electrical panel with a multimeter")},
    ["Which? Trusted Trader", "NICEIC approved", "Homes, landlords & businesses", "Emergency electricians"],
    ["Electrical installations", "Repairs", "Rewiring", "Fuse boards", "EICRs", "Landlord certificates", "Emergency electricians", "LED lighting", "Emergency lighting", "Outdoor wiring", "Electric showers"],
    {"eyebrow": "What we do", "heading": ["Domestic and", "commercial electrics."],
     "intro": "Expert electrical services for homeowners, landlords, and businesses throughout Reading, Maidenhead, Wokingham, Henley-on-Thames, and the surrounding areas.",
     "items": [
         svc("Residential electricians", "Installations, repairs, upgrades, rewiring and fuse boards for your home.", "house", "1566417110090-6b15a06ec800", "Breakers inside an electrical panel"),
         svc("Commercial electricians", "Electrical installation and maintenance for businesses.", "board"),
         svc("EICRs", "Electrical Installation Condition Reports for businesses and rental properties.", "check"),
         svc("Emergency electricians", "Help when something goes wrong with your electrics.", "bolt"),
         svc("Lighting", "LED upgrades, outdoor lighting, and emergency lighting with annual testing.", "bulb", "1601760561441-16420502c7e0", "Kitchen with pendant lights"),
         svc("Landlords", "Landlord safety certificates and electrical work for rental properties.", "shield"),
     ]},
    [rev("Would highly recommend PJC Electrical. The communication was excellent from the start, the engineer arrived at the agreed time, completed the job successfully on the day and was professional and friendly. Great service all round, will definitely use again.", "Berkshire"),
     rev("From start to finish PJC are always helpful, professional and very reliable. Catherine in the office is always really pleasant and helpful We have used PJC many times and would not hesitate to recommend this company", "Berkshire"),
     rev("After an emergency repair to our domestic wiring I asked PJC to find the root cause and make a definitive repair The electrician let me know 30 minutes before he arrived within the half day slot. He found the problem which was a nail misplaced cable clip that pierced the cable in the attic space. He completed the repair and replaced the insulation and vacuumed all areas where he had worked Very impressed with punctuality, time taken and tidiness after job completion.", "Berkshire")],
    [["Fault or repair", "wrench"], ["Rewire or fuse board", "bolt"], ["EICR", "check"], ["Lighting", "bulb"], ["Landlord work", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("PJC Electrical"),
     {"q": "Do you work for landlords and businesses?", "a": "Yes. We provide expert electrical services for homeowners, landlords, and businesses, including EICRs."},
     {"q": "Which areas do you cover?", "a": "Reading, Maidenhead, Wokingham, Henley-on-Thames, and the surrounding areas."},
     QUOTE_FAQ("0118 909 9377")],
    "Need an electrician?",
    ["Reading", "Maidenhead", "Wokingham", "Henley-on-Thames"],
    ["1566417110090-6b15a06ec800", "1601760561441-16420502c7e0"],
))

print("\n".join(made))
