"""Write engine/data/<slug>.json for batch 16 of preview leads (20 Dec 2026).

10 new leads from the scheduled evening run (fired 20 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1575199529471-12f5d98b24d3": ("he gong", "gonghe"),
    "1576446468729-7674e99608f5": ("Mark Kats", "bulava92"),
    "1771862956702-4e8b247e28b5": ("Shoham Avisrur", "shoham_avisrur"),
    "1610278764397-388d11c35ddb": ("Jos Speetjens", "jefspeetjens"),
    "1600490819734-6311c5c6f517": ("Evnex Ltd", "evnex"),
    "1751486289945-989724789188": ("Fabian Kleiser", "fabiankleiser"),
    "1675191863404-e1db618d6655": ("Mahir Velani", "mahir009"),
    "1704005446360-5f30e4276182": ("Gowtham AGM", "gowthamagm"),
    "1590384141345-417474f64538": ("josep plans", "josepplans"),
    "1796608437230-19a01932064b": ("Fibre Composites", "fibrecompos"),
}
UTM = "?utm_source=simonrobert_web_design&utm_medium=referral"

# Real 5-star Which? reviews, copied word for word from each business's Which? page (20 Dec 2026).
REVIEWS = {
    "viking-plumbing-services-limited": [
        {"who": "Customer in Suffolk", "text": "2 days to fully remove old boiler, install new boiler on adjacent wall and pipe everything in perfectly. Fast and expertly done. Would highly recommend"},
        {"who": "Customer in Suffolk", "text": "Had this company replace our old boiler with a new Worcester Bosch one. … He placed floor protector over the tiled floors, took his shoes off when going upstairs. Looked after the property as if it was his own. Communication was great. …"},
        {"who": "Customer in Suffolk", "text": "Kristian of Viking plumbing takes pride in his work. He got us out of trouble when we were let down very badly by another company. I have no hesitation in recommending him top man for a top job ten out of ten. …"},
    ],
    "coates-holland-electrical-contractors-limited": [
        {"who": "Customer in Hertfordshire", "text": "I called Coates & Holland to get an electrical problem fixed in our house. … An electrician attended the next day, and fixed the problem and for a reasonable price. He was friendly, professional, and considerate to our house … We would definitely recommend using Coates & Holland to others."},
        {"who": "Customer in Bedford", "text": "… The work was neatly done, clean and tidy and done within the time allocated. The two electricians who attended, one of whom was an apprentice, were very professional, kept me fully informed of what was happening, … Overall, I was very happy with the job and would not hesitate to use Coates and Holland again."},
        {"who": "Customer in Hertfordshire", "text": "highly recommended had this company to sort my shower out via my housing association … very professional very tidy and clean fast work but accurately done would most definitely recommend this company"},
    ],
    "r-b-electrical-cambridge-limited": [
        {"who": "Customer in Cambridgeshire", "text": "We are extremely happy with the electrical work Richard did in our kitchen over the past couple of days. He was extremely reliable and arrived at the exact time he had informed us he would be coming. … We wouldn't hesitate to recommend Richard to anyone in the area …"},
        {"who": "Nicola in Cambridgeshire", "text": "I can highly recommend RB Electrical very good communication, the job was complete within 24 hours of me making an enquiry. Richard is a highly skilled, experienced electrician he did an excellent job of fitting two Philips Hue pendant lights and the work was finished to a high standard."},
        {"who": "Customer in Cambridgeshire", "text": "Richard is a very trustworthy electrician who is always friendly and efficient and proactive with safety issues. His work is always of the highest quality."},
    ],
    "simon-woods-plumbing-heating": [
        {"who": "Customer in Essex", "text": "Simon came late at night to fix a leak that had developed which was greatly appreciated. … He always keeps us fully informed of a job's progress and completes tasks to a high standard and cleans up very well after any job. …"},
        {"who": "Customer in Hertfordshire", "text": "Simon installed a megaflo cylinder for us and did a fabulous job. … Simon is very professional and knows his trade extremely well and can be trusted to always do a brilliant job … Our water is beautifully hot with great pressure and no more airlocks - thank you Simon!"},
        {"who": "Gunner001", "text": "We have used Simon before and didn't hesitate to use him again. His commitment to get a good job done stands out. Reliable, Honest and trustworthy. Highly Recommend."},
    ],
    "m-a-w-electrical-ltd": [
        {"who": "Customer in Merseyside", "text": "We couldn’t be happier with the service from MAW Electricals. From start to finish, Mike, Sam and Jackie were an absolute pleasure to deal with – friendly, professional and always happy to answer any questions. …"},
        {"who": "Customer in Merseyside", "text": "Mike and Sam have done a lot of electrical work for my 95 year old Mum. They were thoughtful and caring and a pleasure to have in the house. They did a great job and were tidy, reliable and I’d have them back anytime. Well done!"},
        {"who": "Customer in Merseyside", "text": "Mike and Sam have done a fantastic job rewiring our kitchen, excellent customer service, reliable and conscientious. I would not hesitate to recommend them and will be using them again without hesitation."},
    ],
    "c-m-electrical-north-west-limited": [
        {"who": "Customer in West Yorkshire", "text": "Contacted them on Tuesday, got booked in for Thursday and the team did a full rewire for the whole house and garage in one day. Work was neat and they cleaned up well after finishing. Competitive rates, would definitely contact them again in future."},
        {"who": "Customer in Lancashire", "text": "Just moved into our new house on 17th which needed new consumer unit and EV charger for cars. … What a fantastic job from Stuart from C&M, everything is spot on and left beautifully tidy. Would highly recommend to anyone. …"},
        {"who": "Customer in Lancashire", "text": "Prompt efficient, fast, thorough, clean,tidy, friendly. Absolutely excellent. They worked so quickly and left everything clean and tidy. They gave me some good advice and their telephone number should I have any queries. …"},
    ],
    "a-m-decorating-ltd": [
        {"who": "Customer in Greater Manchester", "text": "AM decorating have done many jobs for us and recently did a fantastic job painting our three story hall including the walls, ceilings, picture rails, door frames, skirting and banisters. … The standard of work was immaculate and really transformed the hall. …"},
        {"who": "Customer in Greater Manchester", "text": "I am so pleased with the excellent work that Andrzej has done. He decorated and painted my flat, and it looks fantastic now. He is a very skilled decorator, and I am extremely impressed with his attention to detail. …"},
        {"who": "Customer in Greater Manchester", "text": "Professional, turned up on time, worked very hard. Great attention to detail repairing damaged window frames and sanding paintwork to get the perfect finish. Did exterior and interior painting and would recommend without hesitation. Worth every penny."},
    ],
    "j-c-barker-builders": [
        {"who": "Customer in Greater Manchester", "text": "Mr Barker came out promptly to look at work needing doing on the roof and the side wall. He prepared a detailed estimate and booked in the work. He arrived when planned and completed the work to a high standard. Those ridge tiles will last longer than me! …"},
        {"who": "Customer in Greater Manchester", "text": "Jim replaced the lintels above four windows and did some repointing in such cold and atrocious weather. He was prompt every day and worked really hard without a single complaint. His work is first class and I’m so happy with the finished job. …"},
        {"who": "Customer in Lancashire", "text": "… Jim is very easy to deal with and can be relied upon and is a pleasure to deal with. It is always difficult to find a reliable contractor but I would highly recommend Jim."},
    ],
    "alto-roofing-and-construction-ltd": [
        {"who": "Customer in Lancashire", "text": "… Scaffolding was erected on the date provided and the work was carried out in a timely manner. Fantastic service and communication throughout. Very clean and tidy workers. Also received follow telephone call to check the work had solved the issue. Would highly recommend"},
        {"who": "Customer in Lancashire", "text": "After a bad storm at the beginning of feb 2026, I contacted Alto and spoke to Alex, … Alex went round sent pics and advised what needed to be done, all followed up by an email. … I would definitely recommend Alto."},
        {"who": "Customer in Lancashire", "text": "Very attentive at all times. Work was carried out in a timely and efficient manner. Happy to recommend them."},
    ],
    "d-s-building-services-uk-limited": [
        {"who": "Customer in Greater Manchester", "text": "I can’t praise this company enough. From the initial visit to the end product was nothing but professionalism and I wouldn’t hesitate to recommend them."},
        {"who": "Customer in Greater Manchester", "text": "Only a small job repairing a ceiling affected by water damage from a leaking roof … but they were excellent at every stage, not pushy but thorough and with no extra costs. The finish is great and the room left tidy with all waste removed."},
        {"who": "Helen, Greater Manchester", "text": "I was recommended DS by a work friend and they did not disappoint at all. Friendly, professional and work to an excellent high standard. … I would not hesitate to use DS or recommend them"},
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

# 1. Viking Plumbing Services Ltd (Beccles) – website shows a critical error ----------------
made.append(lead(
    "viking-plumbing", "#C4571A",
    {"name": "Viking Plumbing & Heating", "short": "Viking Plumbing", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Boilers, plumbing & heating", "town": "Beccles", "county": "Suffolk",
     "phone": "07970 649476", "phone_tel": "07970649476", "email": "viking-plumbing@hotmail.com",
     "hours": "", "company_line": "Viking Plumbing Services Ltd · Company no. 08751850"},
    {"title": "Viking Plumbing & Heating – Boilers & Plumbing in Beccles",
     "description": "Boiler installation, servicing and repair, central heating and plumbing in Beccles and the surrounding areas. Gas Safe registered and Worcester Accredited installers."},
    {"eyebrow": "Beccles · Suffolk", "h1": "Warm homes,", "h1_accent": "done properly.",
     "lead": "Viking Plumbing and Heating is an established, reliable, friendly company specialising in domestic heating and plumbing, based in Beccles.",
     "img": ("1575199529471-12f5d98b24d3", "Cat resting on a warm white radiator")},
    ["Which? Trusted Trader", "Gas Safe registered", "Worcester Accredited installers", "111 Which? reviews"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Gas safety testing", "Radiators", "Central heating", "Oil heating", "Unvented cylinders", "Immersion heaters", "Water softeners", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Boilers, heating", "and plumbing."],
     "intro": "We specialise in domestic heating and plumbing, and all our work is carried out to the highest standards.",
     "items": [
         svc("New boilers", "Boiler installation by Worcester Accredited installers.", "flame"),
         svc("Repairs & servicing", "Boiler repairs and regular boiler servicing.", "wrench"),
         svc("Central heating", "Radiators and central heating systems, installed and serviced.", "house"),
         svc("Oil heating", "Oil fired heating equipment as well as gas.", "drop"),
         svc("Hot water", "Unvented cylinders, immersion heaters and water softeners.", "sparkle"),
         svc("Gas safety", "Gas safety testing and inspection.", "shield"),
     ]},
    revs("viking-plumbing-services-limited"),
    [["New boiler", "flame"], ["Boiler repair", "wrench"], ["Service", "shield"], ["Central heating", "house"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Viking Plumbing Services Limited"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. We are Gas Safe registered and Worcester Accredited installers."},
     {"q": "Which areas do you cover?", "a": "We are based in Beccles and cover the surrounding areas."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07970 649476 or 01502 717262. We offer free quotations."}],
    "Time for a new boiler?",
    ["Beccles", "Suffolk"],
    [],
    free_quotes=True,
))

# 2. Coates & Holland Electrical Contractors Ltd (Hitchin) – site only says "brand new" ------
made.append(lead(
    "coates-and-holland", "#2F6FB3",
    {"name": "Coates & Holland Electrical", "short": "Coates & Holland", "sub": "Electrical Contractors", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Hitchin", "county": "Hertfordshire",
     "phone": "0800 069 8020", "phone_tel": "08000698020", "email": "info@coatesandhollandelectricalcontractors.co.uk",
     "hours": "", "company_line": "Coates & Holland Electrical Contractors Ltd · Company no. 10526410"},
    {"title": "Coates & Holland – Electricians in Stevenage, Hitchin & Letchworth",
     "description": "Local electricians across the SG postcodes. Fault finding, fuse box replacement, rewiring, landlord safety checks and lighting. NAPIT registered."},
    {"eyebrow": "Stevenage · Hitchin · Letchworth", "h1": "Local electricians", "h1_accent": "you'll recognise.",
     "lead": "All our staff wear company uniform and our vans are sign-written, helping you recognise our team on arrival.",
     "img": ("1576446468729-7674e99608f5", "Circuit breakers in a white electrical panel")},
    ["Which? Trusted Trader", "NAPIT registered", "Herts Trading Standards Approved", "Rated 5.0 on Which?"],
    ["Fault finding", "Electrical repairs", "EICRs", "Landlord safety checks", "Fuse box replacement", "House rewiring", "Socket installation", "Kitchen lighting", "Garden lighting", "Outdoor sockets", "Shed & garage electrics", "Electric showers"],
    {"eyebrow": "What we do", "heading": ["Small jobs", "to full rewires."],
     "intro": "We are approved contractors for Hertfordshire Home Improvement Agency, and work closely with elderly and disabled residents.",
     "items": [
         svc("Faults & repairs", "Electrical fault finding and repairs around the home.", "search"),
         svc("Fuse boxes", "Consumer unit and fuse box replacement.", "board"),
         svc("Rewiring", "House rewiring, plus new and extra sockets.", "bolt"),
         svc("Safety checks", "EICRs and landlord electrical safety checks.", "shield"),
         svc("Lighting", "Kitchen, garden, LED and emergency lighting.", "bulb"),
         svc("Outdoors", "Outdoor sockets, and shed and garage electrics.", "house"),
     ]},
    revs("coates-holland-electrical-contractors-limited"),
    [["Fault / repair", "search"], ["Fuse box", "board"], ["Rewiring", "bolt"], ["Safety check", "shield"], ["Lighting", "bulb"], ["Something else", "other"]],
    [WHICH_FAQ("Coates & Holland Electrical Contractors Limited"),
     {"q": "Which areas do you cover?", "a": "Stevenage, Hitchin, Letchworth Garden City, Baldock, Knebworth, Stotfold and Biggleswade."},
     {"q": "Are you registered?", "a": "Yes. We are NAPIT registered, member 81005, and a Which? Trusted Trader with the Hertfordshire Trading Standards Approved endorsement."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page, or call 0800 069 8020 with your postcode and job details."}],
    "Need an electrician nearby?",
    ["Stevenage", "Hitchin", "Letchworth Garden City", "Baldock", "Knebworth", "Stotfold", "Biggleswade"],
    [],
))

# 3. R B Electrical (Cambridge) Ltd ----------------------------------------------------------
made.append(lead(
    "rb-electrical-cambridge", "#A8680E",
    {"name": "RB Electrical", "short": "RB Electrical", "sub": "Electricians · Cambridge", "logo_icon": "bulb",
     "trade": "Electricians", "town": "Cambridge", "county": "Cambridgeshire",
     "phone": "07711 688777", "phone_tel": "07711688777", "email": "richard@rbelectrical.co.uk",
     "hours": "", "company_line": "R B Electrical (Cambridge) Ltd · Company no. 04793465"},
    {"title": "RB Electrical – Electrician in Cambridge",
     "description": "Electrical installations, repairs and maintenance in Cambridge, with over 25 years' experience. NICEIC domestic installers for homes, shops, offices and factories."},
    {"eyebrow": "Cambridge · Cambridgeshire", "h1": "Cambridge electrics,", "h1_accent": "done right.",
     "lead": "RB Electrical is owned and run by Richard Ball, who was born and brought up in Cambridge, with over 25 years' experience in the area.",
     "img": ("1771862956702-4e8b247e28b5", "Modern kitchen with pendant lights")},
    ["Which? Trusted Trader", "NICEIC domestic installers", "Over 25 years' experience", "No job too small"],
    ["Repairs", "Fault finding", "New lighting", "Extra sockets", "Outside lights", "Kitchen wiring", "Fuse boards", "Electric showers", "LED upgrades", "Security lighting", "Data point wiring", "Three phase supplies"],
    {"eyebrow": "What we do", "heading": ["Homes, shops,", "offices and factories."],
     "intro": "We offer a local, friendly service and carry out work in all types of premises: domestic, commercial and industrial.",
     "items": [
         svc("Repairs & faults", "Broken sockets and lights repaired, and circuit faults found.", "search"),
         svc("Lighting", "New, outdoor, LED and security lighting.", "bulb"),
         svc("Kitchens", "Kitchen wiring, and additional switches and sockets.", "house"),
         svc("Fuse boards", "Old domestic fuse boxes replaced with modern MCB/RCD boards.", "board"),
         svc("Shops & offices", "Lighting systems, sockets, lamp replacement and data points.", "wrench"),
         svc("Industrial", "Fault finding on machines, new supplies, and high and low bay lighting.", "bolt"),
     ]},
    revs("r-b-electrical-cambridge-limited"),
    [["Repair / fault", "search"], ["Lighting", "bulb"], ["Sockets", "bolt"], ["Fuse board", "board"], ["Commercial", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("R B Electrical (Cambridge) Limited"),
     {"q": "Do you take on small jobs?", "a": "Yes. No job is too small."},
     {"q": "Can you help in an emergency?", "a": "Yes, we offer emergency call out when required. Call 07711 688777."},
     QUOTE_FAQ("07711 688777 or 01223 365200")],
    "Need an electrician in Cambridge?",
    ["Cambridge", "Cambridgeshire"],
    [],
))

# 4. SWPH Ltd (Hoddesdon) – website address doesn't open ------------------------------------
made.append(lead(
    "swph-plumbing-heating", "#1B7F9E",
    {"name": "SWPH Plumbing & Heating", "short": "SWPH", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Plumbing, heating & boilers", "town": "Hoddesdon", "county": "Hertfordshire",
     "phone": "01992 466599", "phone_tel": "01992466599", "email": "simonwoods3@msn.com",
     "hours": "", "company_line": "SWPH Ltd · Company no. 07328927"},
    {"title": "SWPH – Plumbing, Heating & Boilers in Hoddesdon",
     "description": "Plumbing, central heating and boiler repairs or replacements in and around Hoddesdon, with 24 hour emergency services."},
    {"eyebrow": "Hoddesdon · Hertfordshire", "h1": "Leaks, boilers,", "h1_accent": "heating. Sorted.",
     "lead": "Simon Woods is here for all your heating system needs, with affordable and reliable plumbing in and around Hoddesdon.",
     "img": ("1610278764397-388d11c35ddb", "Chrome tap over a white bathroom sink")},
    ["Which? Trusted Trader", "24 hour emergency services", "Herts Trading Standards Approved", "Boilers & central heating"],
    ["Emergency plumbing", "Boiler installation", "Boiler repair", "Boiler servicing", "Central heating", "Radiators", "Power flushing", "Gas plumbing", "Oil heating", "Electrical testing"],
    {"eyebrow": "What we do", "heading": ["Plumbing, heating", "and boilers."],
     "intro": "We provide reliable services at affordable prices, from emergency repairs to full central heating installation.",
     "items": [
         svc("Emergency plumbing", "24 hour emergency services when something goes wrong.", "clock"),
         svc("Boilers", "Boiler installation, repair and servicing.", "flame"),
         svc("Central heating", "Central heating installation and maintenance, and radiators.", "house"),
         svc("Power flushing", "Power flushing for your heating system.", "drop"),
         svc("Oil heating", "Oil heating as well as gas.", "wrench"),
         svc("Electrical", "Electrical installations and testing services.", "bolt"),
     ]},
    revs("simon-woods-plumbing-heating"),
    [["Emergency", "clock"], ["Boiler", "flame"], ["Central heating", "house"], ["Power flush", "drop"], ["Plumbing", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("SWPH Ltd"),
     {"q": "Do you deal with emergencies?", "a": "Yes. We offer 24 hour emergency services. Call 01992 466599."},
     {"q": "Which areas do you cover?", "a": "We are based in Hoddesdon and work in and around the area."},
     QUOTE_FAQ("01992 466599 or 07714 633729")],
    "Need a plumber in Hoddesdon?",
    ["Hoddesdon", "Hertfordshire"],
    [],
))

# 5. M.A.W. Electrical Ltd (Bebington, Wirral) -----------------------------------------------
made.append(lead(
    "maw-electrical", "#2C8C57",
    {"name": "M.A.W. Electrical", "short": "MAW Electrical", "sub": "Electrical, Fire & Security", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Bebington", "county": "Wirral",
     "phone": "0151 645 7202", "phone_tel": "01516457202", "email": "jackiewademaw@gmail.com",
     "hours": "", "company_line": "M. A. W. Electrical Ltd · Company no. 04575516"},
    {"title": "M.A.W. Electrical – Electricians in Bebington, Wirral",
     "description": "ECA approved electricians based in Bebington with over 30 years' experience. Rewires, fuse boards, EV chargers, CCTV, alarms and testing across the Wirral."},
    {"eyebrow": "Bebington · Wirral", "h1": "From a socket", "h1_accent": "to a full rewire.",
     "lead": "ECA approved electricians based in Bebington, serving the Wirral and surrounding areas with over 30 years of experience.",
     "img": ("1600490819734-6311c5c6f517", "Electric vehicle charger on a brick wall")},
    ["Which? Trusted Trader", "ECA approved", "Over 30 years' experience", "Rated 5.0 on Which?"],
    ["Rewiring", "Fuse boards", "EV chargers", "Electrical testing", "Landlord certificates", "PAT testing", "CCTV", "Alarms", "Fire alarms", "Door entry", "LED lighting", "Electric showers"],
    {"eyebrow": "What we do", "heading": ["Electrics, fire", "and security."],
     "intro": "Customer care is our priority. We work in both the commercial and domestic sectors, and you are welcome to visit our shop.",
     "items": [
         svc("Rewiring", "Full and part rewires, and electrical repairs.", "bolt"),
         svc("Fuse boards", "Upgrades to your consumer unit (fuse board).", "board"),
         svc("EV chargers", "Electric vehicle chargers for homes and businesses.", "car"),
         svc("CCTV & alarms", "CCTV, alarm installation, access control and door entry.", "shield"),
         svc("Fire safety", "Fire alarm systems and fire extinguishers.", "flame"),
         svc("Testing", "Electrical inspection, landlord certificates and portable appliance testing.", "search"),
     ]},
    revs("m-a-w-electrical-ltd"),
    [["Rewiring", "bolt"], ["Fuse board", "board"], ["EV charger", "car"], ["CCTV / alarm", "shield"], ["Testing", "search"], ["Something else", "other"]],
    [WHICH_FAQ("M.A.W. Electrical Ltd"),
     {"q": "Can I visit you?", "a": "Yes. Our shop is at 167 Old Chester Road, Bebington, Wirral, CH63 8NE, and you are welcome to visit to speak to somebody in person."},
     {"q": "Which areas do you cover?", "a": "We are based in Wirral and serve Liverpool, Cheshire and North Wales."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 0151 645 7202. We give free quotations on all of our work."}],
    "Need an electrician on the Wirral?",
    ["Bebington", "Wirral", "Liverpool", "Cheshire", "North Wales"],
    [],
    free_quotes=True,
))

# 6. C & M Electrical (North West) Ltd (Preston) ---------------------------------------------
made.append(lead(
    "cm-electrical-north-west", "#4B62C9",
    {"name": "C&M Electrical (North West)", "short": "C&M Electrical", "sub": "Electricians · Preston", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Preston", "county": "Lancashire",
     "phone": "07581 457909", "phone_tel": "07581457909", "email": "dmcguigan.cm@outlook.com",
     "hours": "", "company_line": "C & M Electrical (North West) Ltd · Company no. 10811441"},
    {"title": "C&M Electrical (North West) – Electricians in Preston",
     "description": "NICEIC approved electricians in Preston, Lancashire. House rewires, fuse boards, EV chargers, EICRs and repairs for homes, businesses and industry."},
    {"eyebrow": "Preston · Lancashire", "h1": "House rewires", "h1_accent": "without the mess.",
     "lead": "Founded by two friends working at the highest standard. NICEIC approved, based in Preston, with 30+ years' experience.",
     "img": ("1751486289945-989724789188", "Electrical socket being fitted into a wall")},
    ["Which? Trusted Trader", "NICEIC approved contractor", "30+ years' experience", "Rated 5.0 on Which?"],
    ["Full house rewires", "Fuse boards", "EV chargers", "EICRs", "Landlord certificates", "Electric showers", "Electrical repairs", "Outdoor wiring", "Emergency call-outs", "Commercial", "Industrial"],
    {"eyebrow": "What we do", "heading": ["Homes, business", "and industry."],
     "intro": "No job is too big or small. We give professional advice and work to the highest possible standards.",
     "items": [
         svc("House rewires", "Rewiring for both occupied and unoccupied properties.", "house"),
         svc("Fuse boards", "Fuse boards fitted and upgraded.", "board"),
         svc("EV chargers", "Electric vehicle charging points.", "car"),
         svc("Testing", "EICRs, wiring checks and landlord safety certificates.", "search"),
         svc("Commercial & industrial", "Electrical installations and system upgrades for businesses.", "wrench"),
         svc("Repairs & emergencies", "Electrical repairs and emergency services.", "bolt"),
     ]},
    revs("c-m-electrical-north-west-limited"),
    [["House rewire", "house"], ["Fuse board", "board"], ["EV charger", "car"], ["Testing", "search"], ["Repair", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("C & M Electrical (North West) Limited"),
     {"q": "Are you approved?", "a": "Yes. We are a NICEIC approved contractor."},
     {"q": "Where do you work?", "a": "We are based in Preston, Lancashire, and will travel nationwide as required."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07581 457909 or 07943 055381 for a free quote."}],
    "Planning a rewire?",
    ["Preston", "Lancashire", "Nationwide"],
    [],
    free_quotes=True,
))

# 7. A.M. Decorating Ltd (Worsley, Manchester) -----------------------------------------------
made.append(lead(
    "am-decorating", "#8C5BA8",
    {"name": "AM Decorating", "short": "AM Decorating", "sub": "Painting & Decorating", "logo_icon": "brush",
     "trade": "Painters & decorators", "town": "Manchester", "county": "Greater Manchester",
     "phone": "07888 824555", "phone_tel": "07888824555", "email": "amdecoratingltd@gmail.com",
     "hours": "", "company_line": "A.M Decorating Ltd · Company no. 09576911"},
    {"title": "AM Decorating – Painters & Decorators in Worsley, Manchester",
     "description": "Painting, decorating, wallpapering and timber repairs for homes and businesses in Manchester, Salford, Cheshire and across the North West since 2008."},
    {"eyebrow": "Worsley · Manchester · Salford", "h1": "Prompt, tidy,", "h1_accent": "beautifully finished.",
     "lead": "Our philosophy is simple: deliver the finest finish, using the best products and materials available.",
     "img": ("1675191863404-e1db618d6655", "Decorator painting a wall with a roller")},
    ["Which? Trusted Trader", "Working since 2008", "Homes & businesses", "Rated 5.0 on Which?"],
    ["Interior painting", "Exterior painting", "Wallpapering", "Lining paper", "Paint spraying", "Door stripping", "Wooden windows", "Timber resin repairs", "Timber restoration", "Anti vandal coatings", "Colour advice"],
    {"eyebrow": "What we do", "heading": ["Inside, outside", "and the woodwork."],
     "intro": "Domestic and commercial painting and decorating services across the North West.",
     "items": [
         svc("Interior painting", "Walls, ceilings and woodwork, from one room to the whole house.", "brush"),
         svc("Exterior painting", "Outside painting for houses.", "house"),
         svc("Wallpapering", "Wallpapering and lining paper.", "sparkle"),
         svc("Wooden windows", "Wooden windows and doors stripped and painted.", "board"),
         svc("Timber repairs", "Timber resin repairs and timber restoration.", "hammer"),
         svc("Special coatings", "Paint spraying and anti vandal coatings.", "shield"),
     ]},
    revs("a-m-decorating-ltd"),
    [["Interior", "brush"], ["Exterior", "house"], ["Wallpapering", "sparkle"], ["Windows / doors", "board"], ["Timber repair", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("A.M. Decorating Ltd"),
     {"q": "Which areas do you cover?", "a": "Manchester, Salford, Cheshire, Merseyside, Lancashire, Blackpool and the Fylde."},
     {"q": "Can you repair old wooden windows?", "a": "Yes. We offer timber resin repairs and timber restoration, and strip and paint wooden windows."},
     QUOTE_FAQ("07888 824555")],
    "Ready for a fresh coat?",
    ["Manchester", "Salford", "Worsley", "Cheshire", "Merseyside", "Lancashire", "Blackpool", "The Fylde"],
    [],
))

# 8. J & C Barker (Builders) Ltd (Bury) – web address now shows someone else's site ----------
made.append(lead(
    "jc-barker-builders", "#B4532A",
    {"name": "J & C Barker Builders", "short": "J & C Barker", "sub": "Builders · Bury", "logo_icon": "hammer",
     "trade": "Builders & roofers", "town": "Bury", "county": "Lancashire",
     "phone": "01204 884098", "phone_tel": "01204884098", "email": "barkercj.jb@gmail.com",
     "hours": "", "company_line": "J & C Barker (Builders) Ltd · Company no. 04486815"},
    {"title": "J & C Barker Builders – Family Builders in Bury, Lancashire",
     "description": "Family builders in Bury with roots going back to 1955. Extensions, garage conversions, plastering, chimneys, lead work, gutters and roof repairs."},
    {"eyebrow": "Bury · Lancashire", "h1": "A family name", "h1_accent": "in building.",
     "lead": "My father Herbert Barker founded the business in Bury in 1955. The values remain the same: choice, value and high quality workmanship you can depend on.",
     "img": ("1704005446360-5f30e4276182", "Brick wall being built by hand")},
    ["Which? Trusted Trader", "Family business", "Roots going back to 1955", "78 Which? reviews"],
    ["Extensions", "Garage conversions", "Plastering", "Building work", "Chimneys", "Lead work", "Flat roofing", "Guttering", "Fascias & soffits", "Emergency roofing", "Double glazing"],
    {"eyebrow": "What we do", "heading": ["Building, roofing", "and repairs."],
     "intro": "A trusted, reliable local building contractor, established for over 50 years.",
     "items": [
         svc("Extensions", "Home extensions and garage conversions.", "house"),
         svc("Building services", "General building work around your home.", "hammer"),
         svc("Plastering", "Plastering and making good.", "brush"),
         svc("Chimneys & lead work", "Chimney repairs and lead work.", "wrench"),
         svc("Roofing", "Flat roofing and an emergency roofing service.", "roof"),
         svc("Gutters & windows", "Guttering, fascias and soffits, plus double glazing.", "drop"),
     ]},
    revs("j-c-barker-builders"),
    [["Extension", "house"], ["Roof / chimney", "roof"], ["Gutters", "drop"], ["Plastering", "brush"], ["Building work", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("J & C Barker (Builders) Limited"),
     {"q": "Which areas do you cover?", "a": "We are based in Bury and cover a radius of about 25 to 30 miles, and sometimes further depending on the job."},
     {"q": "How long have you been going?", "a": "The family business was founded in Bury in 1955 and has been established for over 50 years."},
     QUOTE_FAQ("01204 884098 or 07931 303238")],
    "Got a building job in mind?",
    ["Bury", "Lancashire"],
    [],
))

# 9. Alto Roofing & Construction Ltd (Fulwood, Preston) --------------------------------------
made.append(lead(
    "alto-roofing", "#3F7C99",
    {"name": "Alto Roofing & Construction", "short": "Alto Roofing", "sub": "Roofing & Construction", "logo_icon": "roof",
     "trade": "Roofers", "town": "Preston", "county": "Lancashire",
     "phone": "07816 500902", "phone_tel": "07816500902", "email": "altoroofing@hotmail.co.uk",
     "hours": "", "company_line": "Alto Roofing & Construction Ltd · Company no. 07719295"},
    {"title": "Alto Roofing & Construction – Roofers in Fulwood, Preston",
     "description": "Slate, tile and flat roofing, chimneys, Velux windows, fascias, soffits and guttering. From small house repairs to large re-slating schemes."},
    {"eyebrow": "Fulwood · Preston · Lancashire", "h1": "Slate, tile", "h1_accent": "and flat roofs.",
     "lead": "A full spectrum of roofing and building services, from small repairs on private houses to social housing strip and re-slating schemes.",
     "img": ("1590384141345-417474f64538", "Close-up of grey slate roof tiles")},
    ["Which? Trusted Trader", "Rated 5.0 on Which?", "Homes & commercial", "Repairs to full re-roofs"],
    ["Slate roofs", "Tiled roofs", "EPDM rubber", "Felt roofing", "Single ply", "Fibreglass", "Roof repairs", "Chimneys", "Velux windows", "Fascias & soffits", "Guttering"],
    {"eyebrow": "What we do", "heading": ["Every kind of roof,", "every size of job."],
     "intro": "We carry out commercial and domestic contracts, and have strong ties with roofing merchants for the materials you need.",
     "items": [
         svc("Pitched roofs", "Tile and slate roofing.", "roof"),
         svc("Flat roofs", "EPDM rubber, felt, single ply and fibreglass.", "board"),
         svc("Roof repairs", "Repair work to any type of roof we fit.", "wrench"),
         svc("Chimneys", "Chimney work and chimney removals.", "house"),
         svc("Roof windows", "Velux window installation.", "sparkle"),
         svc("Gutters", "Fascias, soffits and guttering.", "drop"),
     ]},
    revs("alto-roofing-and-construction-ltd"),
    [["Roof repair", "wrench"], ["New roof", "roof"], ["Flat roof", "board"], ["Chimney", "house"], ["Gutters", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Alto Roofing and Construction Ltd"),
     {"q": "Do you take on small repairs?", "a": "Yes. We work on everything from small repairs on private houses to large re-slating schemes."},
     {"q": "Where do you work?", "a": "We are based in Lancashire and have worked across the UK, including the North West, the Midlands, London, Wales and Scotland."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07816 500902 or 07800 803392. We will gladly give you a free estimate."}],
    "Leaking roof, or time for a new one?",
    ["Preston", "Fulwood", "Lancashire", "North West"],
    [],
    free_quotes=True,
))

# 10. D S Building Services (UK) Ltd (Bolton) – no website found, Facebook only --------------
made.append(lead(
    "ds-building-services", "#1D8271",
    {"name": "DS Building Services", "short": "DS Building", "sub": "Building & Home Adaptations", "logo_icon": "house",
     "trade": "Builders & home adaptations", "town": "Bolton", "county": "Greater Manchester",
     "phone": "01204 652345", "phone_tel": "01204652345", "email": "dsbuildingservicesukltd@gmail.com",
     "hours": "", "company_line": "D S Building Services (UK) Ltd · Company no. 04720187"},
    {"title": "DS Building Services – Builders & Home Adaptations in Bolton",
     "description": "Family run builders in Bolton, trading since 2003. Wet rooms, ramps, grab rails and home adaptations, plus extensions, kitchens and bathrooms."},
    {"eyebrow": "Bolton · Greater Manchester", "h1": "Homes that", "h1_accent": "work for you.",
     "lead": "A family run business based in Bolton, trading since 2003. We specialise in adapting homes for independent living, inside and out.",
     "img": ("1796608437230-19a01932064b", "Accessible bathroom with a shower bench and white tiles")},
    ["Which? Trusted Trader", "Family run", "Trading since 2003", "Rated 5.0 on Which?"],
    ["Wet rooms", "Accessible bathrooms", "Access ramps", "Handrails", "Grab rails", "Step alterations", "Extensions", "Loft conversions", "Kitchens", "Plastering", "Brickwork"],
    {"eyebrow": "What we do", "heading": ["From a grab rail", "to an extension."],
     "intro": "Our customers include local authorities, the NHS and David Lloyd Leisure, as well as private, domestic and commercial customers.",
     "items": [
         svc("Accessible bathrooms", "Wet rooms, and accessible bathrooms and showers.", "drop"),
         svc("Ramps & rails", "Indoor and outdoor ramps, handrails and step alterations.", "shield"),
         svc("Extensions", "Extensions and loft conversions, including purpose built adaptations.", "house"),
         svc("Kitchens", "Kitchen installation and refurbishment.", "sparkle"),
         svc("Bathrooms", "Bathroom refurbishment.", "wrench"),
         svc("Building work", "Plastering, brickwork and home maintenance.", "hammer"),
     ]},
    revs("d-s-building-services-uk-limited"),
    [["Wet room", "drop"], ["Ramp / rails", "shield"], ["Extension", "house"], ["Kitchen", "sparkle"], ["Building work", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("D S Building Services (UK) Limited"),
     {"q": "Do you only do adaptations?", "a": "No. We also provide general building and construction work, including heating, plumbing and electrical installations."},
     {"q": "How long have you been trading?", "a": "DS Building Services is a family run business that has been trading since 2003."},
     QUOTE_FAQ("01204 652345 or 07809 861767")],
    "Want to make your home easier to live in?",
    ["Bolton", "Greater Manchester"],
    [],
))

print("\n".join(made))
