"""Write engine/data/<slug>.json for batch 17 of preview leads (21 Dec 2026).

10 new leads from the scheduled evening run (fired 21 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1669725341213-7379ff6c90d5": ("e24", "e_heizung_24"),
    "1493895565436-93db25637518": ("Peter Boccia", "peterboccia"),
    "1584774354932-62ceb99e6053": ("Ra Dragon", "radragon"),
    "1587725950196-6ef36e3b474e": ("hessam nabavi", "hessamnbv"),
    "1771372012124-f7696f374a5a": ("GoodLifeConstruction", "goodlifeconstruction"),
    "1523495909838-79c67b15be34": ("Alex Perz", "adventureregistry"),
    "1753442538250-4814397bc38a": ("همَّام", "pkseva"),
    "1778731525362-d4236da27aa4": ("Franco Debartolo", "francotheshooter"),
    "1723258339959-61093d7d86d3": ("Alex Tyson", "alextyson195"),
    "1761472823286-9f6093ed6663": ("Lara John", "lara_j"),
}
UTM = "?utm_source=simonrobert_web_design&utm_medium=referral"

# Real 5-star Which? reviews, copied word for word from each business's Which? page (21 Dec 2026).
REVIEWS = {
    "west-yorkshire-heating-plumbing-services-ltd": [
        {"who": "Customer in West Yorkshire", "text": "We have used David, and more recently his son Mark, for more than 10 years. Over that time they have replaced the boiler, replaced most of the radiators in the house and also completed a number of other jobs. … Always very professional and very friendly. Would highly recommend."},
        {"who": "Customer in West Yorkshire", "text": "I have been using West Yorkshire Heating and Plumbing for a number of years. Their work is always to an impeccable standard, they are always reliable and are willing to go the extra mile … No job is too small or too big. …"},
        {"who": "Customer in West Yorkshire", "text": "David and Mark from West Yorkshire Heating and Plumbing Services LTD recently replaced my old boiler with a new Worcester Bosch and did a superb job! … The pipework looks pristine! … A wonderful family business …"},
    ],
    "dg-services-ne-limited": [
        {"who": "Customer in Tyne and Wear", "text": "DG Services did a huge amount of work for us. We had an extension built, glazier work done, internal walls changed and plastering throughout. … DG Services helped us make our house in to a home. …"},
        {"who": "Customer in Tyne and Wear", "text": "D G Services replaced or repaired all my windows, front and back doors, added a new conservatory, new roofline and fascias to my porch. … They are good value for money and leave the place clean and tidy. …"},
        {"who": "Helen in Tyne and Wear", "text": "We have used DG Services in the past and when we needed a new front door they were the only company we would consider. … We will always use DG Services in future."},
    ],
    "purdy-s-plumbing-heating-ltd": [
        {"who": "Customer in York", "text": "Stuart came out with five minutes notice. An excellent plumber and response time. He did a superb job and offered spot on advice going forward. … A true gentleman. Can be relied upon without question."},
        {"who": "Ray in West Yorkshire", "text": "… Stuart not only honoured his agreement to come out and do the work and on the date agreed (how many trades don't these days), his work was of a high standard, he talked us through the issues and gave sound advice and options. …"},
        {"who": "Customer in Greater London", "text": "Stuart Purdy is a very rare find - a tradesman who is helpful, communicative, trustworthy and knows what he is doing. … I can't recommend Stuart highly enough."},
    ],
    "celtic-plumbing-heating-ltd": [
        {"who": "Alison", "text": "I was recommended Celtic Plumbing through a friend and I am very impressed with their services. Richard conducts himself in a friendly and professional manner and has carried out the work to a high standard. … Celtic Plumbing has my full recommendation."},
        {"who": "Customer in Vale of Glamorgan", "text": "Jon was recommended by a friend … Jon gave a great competitive price. … Work completed fast and all paper work left with instruction … I would not hesitate recommend this company and use again."},
        {"who": "Philip", "text": "Richard fixed the noisy radiator valve for me. He was very professional and efficient. He was also friendly and happy to answer all my questions. I would highly recommend him."},
    ],
    "river-gods-limited": [
        {"who": "Customer in Caerdydd", "text": "Rivergods revamped our tired bathroom completely - moving everything around. Nothing was too much trouble, Paul advised on fittings, listened to our ideas and made sure that we were happy with everything. … Diolch yn fawr Paul"},
        {"who": "Customer in Cardiff", "text": "We are really pleased that we used Trusted Traders to help us select the firm to carry out a bathroom refurbishment. River Gods (Paul, Paul and Hannah) were very professional from the first scoping visit … I will not hesitate to use them in future …"},
        {"who": "Customer in Cardiff", "text": "We were really impressed with River Gods right from the first visit. They made the process and organization of getting our bathroom re-done feel so straightforward. The communication was excellent and very responsive and the work was done to a really high standard. …"},
    ],
    "m-a-f-plumbing-heating-gas-services-limited": [
        {"who": "Customer in Darlington", "text": "Installation of a new boiler and changed some radiators. He was very professional, absolutely knows his stuff and also a very nice chap. … I would not hesitate to recommend. Thank you for an excellent job."},
        {"who": "Customer in Darlington", "text": "Excellent service and communication throughout. Mark took time to explain what needed to be done and why. He cleared up after himself and made the whole process fairly painless. …"},
        {"who": "Mrs miah", "text": "I have recently had 10 new radiators fitted in my house by mark. I found him to be very reliable and trustworthy. He finished the job in one day and has done a fantastic job of it. …"},
    ],
    "climate-cardiff-limited": [
        {"who": "Customer in Carmarthenshire", "text": "We had Climate do several jobs for us including a boiler replacement and shower cubicle . Nothing was too much trouble. They were reliable and polite and mindful of our property. If you want professional , dependable and trustworthy traders look no further. …"},
        {"who": "Customer in Cardiff", "text": "Climate Cardiff were responsive, helpful, and did top-quality work throughout. They adapted to changing circumstances in the job and gave sound advice on how to proceed with the work in light of that. …"},
        {"who": "Customer in Cardiff", "text": "… After one phone call I was told that they could probably send someone out that day or at the latest, the following day. … The team were polite, careful, skilled and professional and left us with a working system. …"},
    ],
    "electrical-services-cardiff-ltd": [
        {"who": "Benjamin in Cardiff", "text": "I have no hesitation utilising their services for the past 20yrs. Services are delivered in friendly efficient and effective manner. Highly recommendable electrical company."},
        {"who": "Phil in Sir Fynwy", "text": "We used Electrical Services to replace aged lighting in a community centre hall with the latest A+ energy efficient LED lights. … Very good communication, arrived promptly and completed the work neatly and quickly. …"},
        {"who": "Customer in Greater London", "text": "Martin both inspected the electrical system of our home when we were considering buying it and then came back to complete the recommended work once we owned it. … When he carried out the work, he was efficient and quick. …"},
    ],
    "r-thomas-plumbing-and-heating-ltd": [
        {"who": "Customer in Cardiff", "text": "Rory has been doing plumbing work for us for around 8 years now. … His work is great, he doesn't make a mess, he turns up when he says he will, he doesn't disappear mid-job, he makes good suggestions and above all he's honest. We wouldn't use anyone else now."},
        {"who": "Customer in Newport", "text": "I’ve been using Rory’s services for over 12 years. He’s very knowledgeable, dependable and competitively priced … The last major job in Feb 2024 was a complete bathroom and cloakroom toilet strip out and refit. I was really impressed with the finish …"},
        {"who": "Customer in Cardiff", "text": "I have known Rory for nearly ten years, during which time he has carried out work at my property on a number of occasions and always to a very high standard. … I have no reservations about recommending him to others."},
    ],
    "persson-electrical-ltd": [
        {"who": "Customer in North Yorkshire", "text": "… Dale was very easy to deal with from initial quote through to completion of the job. … The job was left clean and tidy at the end of each day … Would recommend Dale for any solar installation, very happy with the work done for me."},
        {"who": "Customer in North Yorkshire", "text": "Dale and the team are top notch electricians! They put in a new consumer unit, new long tails and did loads of other refitting and upgrade work in our house. Professional, tidy, made good recommendations and high quality job throughout. …"},
        {"who": "Customer in North Yorkshire", "text": "Dale was recommended by a friend of a friend. He installed both solar panels, battery and car charger. … The install was very clean and tidy with clear instructions. …"},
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

# 1. West Yorkshire Heating & Plumbing Services Ltd (Shipley) – website says "Site not found" --
made.append(lead(
    "west-yorkshire-heating", "#C4571A",
    {"name": "West Yorkshire Heating & Plumbing", "short": "WY Heating", "sub": "Heating & Plumbing", "logo_icon": "flame",
     "trade": "Boilers, heating & plumbing", "town": "Shipley", "county": "West Yorkshire",
     "phone": "01274 581319", "phone_tel": "01274581319", "email": "westyorkshireheating@gmail.com",
     "hours": "", "company_line": "West Yorkshire Heating & Plumbing Services Ltd · Company no. 04121338"},
    {"title": "West Yorkshire Heating & Plumbing – Boilers & Plumbing in Shipley",
     "description": "Small, family-run heating and plumbing business in Shipley, established in 1997. Boilers, gas fires, central heating, bathrooms and plumbing repairs."},
    {"eyebrow": "Shipley · West Yorkshire", "h1": "From a leaking tap", "h1_accent": "to a new boiler.",
     "lead": "We are a small, family-run business, established by David Tiffany in 1997. Our priority is customer care and professional service.",
     "img": ("1669725341213-7379ff6c90d5", "White radiator in front of a window")},
    ["Which? Trusted Trader", "Family-run since 1997", "Worcester Accredited Installers", "Rated 5.0 on Which?"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Gas fires", "Gas cookers", "Central heating", "Power flushing", "Underfloor heating", "Gas safety testing", "LPG", "Bathrooms", "Wet rooms", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Heating, gas", "and plumbing."],
     "intro": "We are qualified to work with natural gas and LPG, and members of the Association of Plumbing & Heating Engineers (APHC).",
     "items": [
         svc("Boilers", "Boiler installation, repair and servicing by Worcester Accredited Installers.", "flame"),
         svc("Gas fires & cookers", "Gas fire repair and servicing, and gas cooker installation.", "wrench"),
         svc("Central heating", "Full central heating systems, power flushing and underfloor heating.", "house"),
         svc("Bathrooms", "Full bathroom refurbishment, wet rooms and accessible showers.", "sparkle"),
         svc("Plumbing", "Everything from a leaking tap to emergency plumbing.", "drop"),
         svc("Gas safety", "Gas safety testing for your home.", "shield"),
     ]},
    revs("west-yorkshire-heating-plumbing-services-ltd"),
    [["Boiler", "flame"], ["Gas fire", "wrench"], ["Central heating", "house"], ["Bathroom", "sparkle"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("West Yorkshire Heating & Plumbing Services Ltd"),
     {"q": "Who will do the work?", "a": "David and Mark. Both are City & Guilds qualified and apprentice-trained, and David has over 30 years of experience."},
     {"q": "Can I pay by card?", "a": "Yes. Most debit and credit cards are accepted."},
     QUOTE_FAQ("01274 581319 or 07775 851193")],
    "Boiler playing up?",
    ["Shipley", "West Yorkshire"],
    [],
))

# 2. DG Services (NE) Ltd (North Shields) – Which? link gives a security error ----------------
made.append(lead(
    "dg-services", "#7A5BA6",
    {"name": "DG Services", "short": "DG Services", "sub": "Windows, Doors & Building", "logo_icon": "house",
     "trade": "Windows, doors & building work", "town": "North Shields", "county": "Tyne & Wear",
     "phone": "0191 251 0171", "phone_tel": "01912510171", "email": "info@dgservices.co.uk",
     "hours": "", "company_line": "DG Services (NE) Ltd · Company no. 08366307"},
    {"title": "DG Services – Windows, Doors & Extensions in North Shields",
     "description": "Family owned company in Cullercoats, North Shields. Windows, doors, conservatories, roofline, extensions and building work, with free no obligation quotes."},
    {"eyebrow": "Cullercoats · North Shields", "h1": "New windows, doors", "h1_accent": "and more room.",
     "lead": "A family owned and operated company on St George's Road, just behind the Metro station, offering windows, doors, conservatories and building work.",
     "img": ("1493895565436-93db25637518", "Black front door on a brick house with purple wisteria")},
    ["Which? Trusted Trader", "Family owned", "TrustMark", "Rated 5.0 on Which?"],
    ["Extensions", "Conservatories", "Orangeries", "Garden rooms", "Composite doors", "Bi-fold doors", "Patio doors", "French doors", "UPVC windows", "Sash windows", "Warm roofs", "Roofline", "Double glazing repairs"],
    {"eyebrow": "What we do", "heading": ["Windows, doors", "and building work."],
     "intro": "Over 90% of our business comes from word of mouth recommendations and repeat business from satisfied clients.",
     "items": [
         svc("Windows", "UPVC, sash and tilt and turn windows, with a choice of glass.", "board"),
         svc("Doors", "Composite, UPVC, French, patio, stable and bi-fold doors.", "house"),
         svc("Conservatories", "Conservatories, orangeries, garden rooms and warm roofs.", "sparkle"),
         svc("Extensions", "Extensions, garage conversions and building services.", "hammer"),
         svc("Roofline", "Roofline and guttering repairs.", "roof"),
         svc("Repairs", "Double glazing and conservatory repairs.", "wrench"),
     ]},
    revs("dg-services-ne-limited"),
    [["Windows", "board"], ["Doors", "house"], ["Conservatory", "sparkle"], ["Extension", "hammer"], ["Repair", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("DG Services (NE) Limited"),
     {"q": "Can I come and see your products?", "a": "Yes. You are welcome to come and browse our doors, conservatories, roofline and window products at 7 St George's Road, Cullercoats, NE30 3JX."},
     {"q": "Who will be working at my home?", "a": "Our own fitters, who carry identification and DBS clearance cards."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 0191 251 0171. Our quotations are free, with no obligation."}],
    "Time for new windows or doors?",
    ["Cullercoats", "North Shields", "Tyne & Wear"],
    [],
    free_quotes=True,
))

# 3. Purdy's Plumbing & Heating Ltd (York) – homepage still has odd template wording ----------
made.append(lead(
    "purdys-plumbing", "#B8641B",
    {"name": "Purdy's Plumbing & Heating", "short": "Purdy's", "sub": "Plumbing & Heating · York", "logo_icon": "wrench",
     "trade": "Plumbing, heating & gas", "town": "York", "county": "North Yorkshire",
     "phone": "07963 587141", "phone_tel": "07963587141", "email": "stuart@purdysplumbing.com",
     "hours": "", "company_line": "Purdy's Plumbing & Heating Ltd · Company no. 11457054"},
    {"title": "Purdy's Plumbing & Heating – Plumber & Gas Engineer in York",
     "description": "Stuart Purdy is an ex-Army Royal Engineer and Gas Safe registered plumber in York. Boilers, plumbing, gas, LPG, caravans and boats, with 24/7 emergency call outs."},
    {"eyebrow": "York · North Yorkshire", "h1": "Ex-Army engineer.", "h1_accent": "Proper plumber.",
     "lead": "My name is Stuart. I am an ex-Army Royal Engineer, Gas Safe registered and City & Guilds qualified, and I take a huge amount of pride in my work.",
     "img": ("1584774354932-62ceb99e6053", "Coil of shiny copper tubing")},
    ["Which? Trusted Trader", "Gas Safe registered", "DBS checked & fully insured", "Rated 5.0 on Which?"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Gas safety testing", "Radiators", "Power flushing", "Underfloor heating", "Drainage", "Leaks", "LPG", "Caravans", "Boats", "Emergency plumbing"],
    {"eyebrow": "What I do", "heading": ["Plumbing, gas", "and heating."],
     "intro": "Purdy's is a family business. You can expect an efficient, polite and clean job, with prices agreed upfront where possible.",
     "items": [
         svc("Boilers", "Boiler installations, repairs and servicing.", "flame"),
         svc("Plumbing", "Pipe work, drainage, toilets, sinks, showers and leaks.", "drop"),
         svc("Heating", "Radiators, power flushing and underfloor heating.", "house"),
         svc("Gas", "Gas safety testing, gas cookers and gas fires.", "shield"),
         svc("Caravans & boats", "LPG, gas and heating work for caravans and boats.", "wrench"),
         svc("Emergencies", "Emergency call outs, 24 hours a day, 7 days a week.", "clock"),
     ]},
    revs("purdy-s-plumbing-heating-ltd"),
    [["Emergency", "clock"], ["Boiler", "flame"], ["Plumbing", "drop"], ["Heating", "house"], ["Caravan / boat", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("Purdy's Plumbing & Heating Ltd"),
     {"q": "Are you qualified?", "a": "Yes. I am Gas Safe registered, City & Guilds qualified, DBS checked and fully insured."},
     {"q": "Do you work on caravans and boats?", "a": "Yes. I do gas, LPG and heating work for caravans and boats, as well as homes."},
     QUOTE_FAQ("07963 587141")],
    "Need a plumber in York?",
    ["York", "North Yorkshire"],
    [],
))

# 4. Celtic Plumbing & Heating Ltd (Penarth / Cardiff) – website sends people to a dating site --
made.append(lead(
    "celtic-plumbing", "#1F8A5B",
    {"name": "Celtic Plumbing & Heating", "short": "Celtic Plumbing", "sub": "Plumbing & Heating", "logo_icon": "flame",
     "trade": "Boilers, plumbing & bathrooms", "town": "Penarth", "county": "Vale of Glamorgan",
     "phone": "07973 785339", "phone_tel": "07973785339", "email": "jonathanleatheam@gmail.com",
     "hours": "", "company_line": "Celtic Plumbing and Heating Ltd · Company no. 04607016"},
    {"title": "Celtic Plumbing & Heating – Boilers & Plumbing in Penarth & Cardiff",
     "description": "Plumbing, heating, gas and boiler services in Penarth and Cardiff from Gas Safe registered engineers. New boilers, radiators, bathrooms and emergency plumbing."},
    {"eyebrow": "Penarth · Cardiff", "h1": "Cardiff's heating,", "h1_accent": "in good hands.",
     "lead": "A friendly and reliable team of fully qualified plumbing and heating engineers, working hard to maintain our reputation in Cardiff.",
     "img": ("1587725950196-6ef36e3b474e", "White radiator with a control valve")},
    ["Which? Trusted Trader", "Gas Safe registered engineers", "Public liability insurance", "Rated 4.9 on Which?"],
    ["Boiler installation", "Gas safety testing", "Radiators", "Central heating", "Power flushing", "Underfloor heating", "LPG", "Unvented cylinders", "Bathroom design", "Bathroom refurbishment", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Plumbing, heating,", "gas and boilers."],
     "intro": "One stop for your plumbing, heating, gas and boiler jobs, only a phone call away.",
     "items": [
         svc("New boilers", "Boiler installation by Gas Safe registered engineers.", "flame"),
         svc("Heating", "Radiators, central heating and underfloor heating.", "house"),
         svc("Power flushing", "Power flushing for your heating system.", "drop"),
         svc("Bathrooms", "Bathroom design, supply and refurbishment.", "sparkle"),
         svc("Emergency plumbing", "Help when something goes wrong.", "clock"),
         svc("Gas safety", "Gas safety testing and inspection.", "shield"),
     ]},
    revs("celtic-plumbing-heating-ltd"),
    [["New boiler", "flame"], ["Heating", "house"], ["Bathroom", "sparkle"], ["Emergency", "clock"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Celtic Plumbing & Heating Ltd"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. All our engineers are registered with the Gas Safe Register."},
     {"q": "Are you insured?", "a": "Yes. Our services are covered by our full public liability insurance policy."},
     QUOTE_FAQ("07973 785339")],
    "Need a new boiler?",
    ["Penarth", "Cardiff", "Vale of Glamorgan"],
    [],
))

# 5. River Gods Ltd (Cardiff) – site not built for phones ---------------------------------------
made.append(lead(
    "river-gods", "#1F7A8C",
    {"name": "River Gods", "short": "River Gods", "sub": "Bathrooms & Kitchens", "logo_icon": "drop",
     "trade": "Bathrooms & kitchens", "town": "Cardiff", "county": "South Wales",
     "phone": "029 2048 4944", "phone_tel": "02920484944", "email": "info@rivergodscardiff.co.uk",
     "hours": "", "company_line": "River Gods Ltd · Company no. 09079569"},
    {"title": "River Gods – Bathrooms & Kitchens in Cardiff, South Wales",
     "description": "Bathrooms and kitchens designed, supplied and installed in Cardiff and across South Wales. Contemporary, traditional and bespoke, with free no-obligation quotes."},
    {"eyebrow": "Cardiff · South Wales", "h1": "Dreaming of a", "h1_accent": "beautiful bathroom?",
     "lead": "We design, supply and install surprisingly affordable contemporary, traditional and bespoke bathrooms and kitchens right across South Wales.",
     "img": ("1771372012124-f7696f374a5a", "Bathroom with a freestanding bath and double basin")},
    ["Which? Trusted Trader", "Supply & installation", "Bespoke design service", "Kitchens & bathrooms"],
    ["Bathroom design", "Bathroom refurbishment", "Wet rooms", "Accessible bathrooms", "Kitchen design", "Kitchen installation", "Granite worktops", "Joinery", "Plastering", "Extensions", "Garage conversions", "Loft conversions"],
    {"eyebrow": "What we do", "heading": ["We do all the work,", "start to finish."],
     "intro": "We work with you through every stage from planning to building, to suit your needs, your taste and your budget.",
     "items": [
         svc("Bathrooms", "Bathroom design, supply and refurbishment.", "drop"),
         svc("Wet rooms", "Wet rooms, and accessible bathrooms and showers.", "shield"),
         svc("Kitchens", "Kitchen design, installation and refurbishment.", "house"),
         svc("Worktops & joinery", "Granite worktops, joinery and carpentry.", "board"),
         svc("Bespoke design", "A design service to create a room made just for you.", "sparkle"),
         svc("Building work", "Extensions, plastering, and loft and garage conversions.", "hammer"),
     ]},
    revs("river-gods-limited"),
    [["New bathroom", "drop"], ["Wet room", "shield"], ["New kitchen", "house"], ["Worktops", "board"], ["Building work", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("River Gods Limited"),
     {"q": "Do you supply everything as well as fit it?", "a": "Yes. We do all the work, supply and installation."},
     {"q": "Will you make a mess?", "a": "We are considerate and respectful in your home, and we clean up at the end of each day."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 029 2048 4944 or 07403 119504 for a free no-obligation quotation. We can visit you at home, including evenings and weekends."}],
    "Ready for a new bathroom or kitchen?",
    ["Cardiff", "South Wales"],
    [],
    free_quotes=True,
))

# 6. MAF Plumbing Heating & Gas Services Ltd (Darlington) – spelling mistakes, wrong company no. --
made.append(lead(
    "maf-plumbing", "#B5472F",
    {"name": "MAF Plumbing & Heating", "short": "MAF Plumbing", "sub": "Plumbing, Heating & Gas", "logo_icon": "flame",
     "trade": "Plumbing, heating & gas", "town": "Darlington", "county": "County Durham",
     "phone": "01325 242098", "phone_tel": "01325242098", "email": "markfryer@outlook.com",
     "hours": "", "company_line": "MAF Plumbing Heating & Gas Services Ltd · Company no. 10309087"},
    {"title": "MAF Plumbing & Heating – Plumber & Heating Engineer in Darlington",
     "description": "Boiler installations, repairs and servicing, bathrooms and plumbing in Darlington, Stockton, Middlesbrough, Yarm and Hartlepool. Gas Safe registered, 24 hour emergencies."},
    {"eyebrow": "Darlington · Teesside", "h1": "Boilers, bathrooms", "h1_accent": "and burst pipes.",
     "lead": "Honest, reliable and efficient plumbing and heating throughout Darlington and the surrounding areas, at hours that suit you.",
     "img": ("1523495909838-79c67b15be34", "Vintage cast iron radiator")},
    ["Which? Trusted Trader", "Gas Safe registered", "Baxi Approved Installer", "Rated 4.9 on Which?"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Fault finding", "Central heating", "Radiators", "Power flushing", "Gas fires", "Landlord inspections", "Bathroom design", "Leaks", "Blockages", "Emergency plumber"],
    {"eyebrow": "What we do", "heading": ["Every part", "of the job."],
     "intro": "We take care of every aspect of the job, from small plumbing repairs to complete central heating installations.",
     "items": [
         svc("Boilers", "Boiler installation, fault finding, repairs and servicing.", "flame"),
         svc("Central heating", "Full systems, radiators and power flushing.", "house"),
         svc("Bathrooms", "Bathroom design, including 3D, and full installation.", "sparkle"),
         svc("Plumbing", "Leaks, blockages, taps, toilets and showers.", "drop"),
         svc("Gas safety", "Gas safety checks and landlord inspections.", "shield"),
         svc("Emergencies", "24 hour emergency plumber.", "clock"),
     ]},
    revs("m-a-f-plumbing-heating-gas-services-limited"),
    [["Emergency", "clock"], ["Boiler", "flame"], ["Central heating", "house"], ["Bathroom", "sparkle"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("M.A.F Plumbing Heating & Gas Services Limited"),
     {"q": "Which areas do you cover?", "a": "Darlington, Stockton-on-Tees, Middlesbrough, Yarm, Hartlepool and the surrounding areas."},
     {"q": "Can you help in an emergency?", "a": "Yes, 24 hours a day. Call Mark on 01325 242098 or 07921 517436."},
     QUOTE_FAQ("01325 242098 or 07921 517436")],
    "Need a plumber in Darlington?",
    ["Darlington", "Stockton-on-Tees", "Middlesbrough", "Yarm", "Hartlepool"],
    [],
))

# 7. Climate (Cardiff) Ltd – same text in two service boxes, no Which? reviews shown ------------
made.append(lead(
    "climate-cardiff", "#2B6CB0",
    {"name": "Climate Cardiff", "short": "Climate Cardiff", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Plumbing, boilers & heating", "town": "Cardiff", "county": "South Glamorgan",
     "phone": "029 2045 1204", "phone_tel": "02920451204", "email": "dave@climatecardiff.com",
     "hours": "", "company_line": "Climate (Cardiff) Ltd · Company no. 05458503"},
    {"title": "Climate Cardiff – Plumbers & Heating Engineers in Roath, Cardiff",
     "description": "Plumbing, boilers, central heating, underfloor heating and bathrooms in Cardiff from qualified Gas Safe Register engineers. Emergency call outs and free quotes."},
    {"eyebrow": "Roath · Cardiff", "h1": "Leaking tap?", "h1_accent": "Broken boiler? Call us.",
     "lead": "An established Cardiff plumbing and heating company, with fully qualified and experienced Gas Safe Register engineers.",
     "img": ("1753442538250-4814397bc38a", "Water running from a tap into a sink")},
    ["Which? Trusted Trader", "Gas Safe Register engineers", "Emergency call outs", "Senior citizen discount"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "LPG boilers", "Central heating", "Underfloor heating", "Radiators", "Leaking toilets", "Burst pipes", "Dripping taps", "Bathroom fitting", "Insurance work"],
    {"eyebrow": "What we do", "heading": ["More than just", "a heating company."],
     "intro": "Plumbing, boilers, heating and gas, with impartial advice and high standards.",
     "items": [
         svc("Boilers", "Gas and LPG boilers supplied, fitted, serviced and maintained.", "flame"),
         svc("Central heating", "Energy efficient systems installed, serviced and maintained.", "house"),
         svc("Underfloor heating", "Easy to maintain, with consistent heat throughout your room.", "board"),
         svc("Plumbing", "Leaking toilets, burst pipes, dripping taps and radiators.", "drop"),
         svc("Bathrooms", "Bathroom suites supplied and fitted, or fitting only.", "sparkle"),
         svc("Emergencies", "Emergency call outs, and insurance work welcome.", "clock"),
     ]},
    revs("climate-cardiff-limited"),
    [["Emergency", "clock"], ["Boiler", "flame"], ["Central heating", "house"], ["Bathroom", "sparkle"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Climate (Cardiff) Limited"),
     {"q": "Are you Gas Safe registered?", "a": "Yes. Our team are fully qualified and experienced Gas Safe Register engineers."},
     {"q": "Can you just fit a bathroom I have bought?", "a": "Yes. We can supply and fit all kinds of bathroom suites, and we also offer a fitting only service."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 029 2045 1204 or 07973 658034 for a free quote."}],
    "Need a plumber in Cardiff?",
    ["Cardiff", "Roath"],
    [],
    free_quotes=True,
))

# 8. Electrical Services (Cardiff) Ltd – website gives a security error ---------------------------
made.append(lead(
    "electrical-services-cardiff", "#B7791F",
    {"name": "Electrical Services Cardiff", "short": "Electrical Services", "sub": "Electricians · Cardiff", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Cardiff", "county": "South Glamorgan",
     "phone": "029 2062 4910", "phone_tel": "02920624910", "email": "sales@electricalservicescardiff.com",
     "hours": "", "company_line": "Electrical Services (Cardiff) Ltd · Company no. 05673241"},
    {"title": "Electrical Services Cardiff – Family-Run Electricians in Cardiff",
     "description": "Family-run electricians in Cardiff with a reputation built over 30 years. Rewiring, fuse boards, lighting, testing, alarms, CCTV and 24 hour emergencies."},
    {"eyebrow": "Cardiff · South Glamorgan", "h1": "Cardiff electricians", "h1_accent": "you can rely on.",
     "lead": "A well established, family-run electrical contracting company that has built up its reputation over the last 30 years.",
     "img": ("1778731525362-d4236da27aa4", "Kitchen island with pendant lights")},
    ["Which? Trusted Trader", "Family-run", "Available 24 hours", "Rated 5.0 on Which?"],
    ["Rewiring", "Fuse boards", "Electrical repairs", "Electrical testing", "Landlord certificates", "Electric showers", "Outdoor wiring", "LED lighting", "Emergency lighting", "CCTV", "Alarms", "Door entry", "Data cabling"],
    {"eyebrow": "What we do", "heading": ["One-off jobs", "to annual maintenance."],
     "intro": "Whether you need a one-off job done quickly or annual maintenance, we can do it, at very competitive prices.",
     "items": [
         svc("Rewiring & repairs", "Rewiring, electrical installations and repairs.", "bolt"),
         svc("Fuse boards", "Fuse boards and electric showers.", "board"),
         svc("Lighting", "LED upgrades, outdoor lighting and emergency lighting.", "bulb"),
         svc("Testing", "Electrical testing and landlord safety certificates.", "search"),
         svc("Alarms & CCTV", "Alarms, CCTV, door entry and access control.", "shield"),
         svc("Emergencies", "Engineers available 24 hours a day in the event of a fault.", "clock"),
     ]},
    revs("electrical-services-cardiff-ltd"),
    [["Emergency", "clock"], ["Rewiring", "bolt"], ["Fuse board", "board"], ["Lighting", "bulb"], ["Testing", "search"], ["Something else", "other"]],
    [WHICH_FAQ("Electrical Services Cardiff Ltd"),
     {"q": "How will I know it's you at the door?", "a": "All our staff are uniformed and carry ID passes."},
     {"q": "Can you help in an emergency?", "a": "Yes. Our engineers are available 24 hours a day in the event of a fault. Call 029 2062 4910 or 07976 224208."},
     QUOTE_FAQ("029 2062 4910 or 07976 224208")],
    "Need an electrician in Cardiff?",
    ["Cardiff", "South Glamorgan"],
    [],
))

# 9. R Thomas Plumbing and Heating Ltd (Cardiff) – no phone number on site, broken email link -----
made.append(lead(
    "r-thomas-plumbing", "#2F855A",
    {"name": "R Thomas Plumbing & Heating", "short": "R Thomas", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Boilers, plumbing & bathrooms", "town": "Cardiff", "county": "South Glamorgan",
     "phone": "07766 496303", "phone_tel": "07766496303", "email": "claire@rt-mechanical.co.uk",
     "hours": "", "company_line": "R Thomas Plumbing and Heating Ltd · Company no. 08185897"},
    {"title": "R Thomas Plumbing & Heating – Boilers & Bathrooms in Cardiff",
     "description": "Cardiff plumbing and heating company established in 2012. Boiler installation, servicing and repairs, bathrooms and plumbing for homes and larger projects."},
    {"eyebrow": "Cyncoed · Cardiff", "h1": "Boilers, bathrooms,", "h1_accent": "done to last.",
     "lead": "Established in 2012 and based in Cardiff, with a strong reputation for professionalism, honesty and attention to detail.",
     "img": ("1723258339959-61093d7d86d3", "Large white bathroom with a bath")},
    ["Which? Trusted Trader", "Established 2012", "Homes & larger projects", "Rated 5.0 on Which?"],
    ["Boiler installation", "Boiler repair", "Boiler servicing", "Bathrooms", "Radiators", "Power flushing", "Underfloor heating", "Gas safety testing", "Leak detection", "Drainage", "Unvented cylinders", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Warm homes and", "new bathrooms."],
     "intro": "Dependable plumbing you can trust, delivered on time and at competitive prices.",
     "items": [
         svc("Boilers", "Boiler installation, servicing and repairs.", "flame"),
         svc("Bathrooms", "Bathroom plumbing, from small changes to a full refit.", "sparkle"),
         svc("Heating", "Radiators, power flushing and underfloor heating.", "house"),
         svc("Plumbing", "Leak detection, drainage and general maintenance.", "drop"),
         svc("Gas safety", "Gas safety testing and inspection.", "shield"),
         svc("Larger projects", "Heating and plumbing for councils, housing associations and colleges.", "hammer"),
     ]},
    revs("r-thomas-plumbing-and-heating-ltd"),
    [["Boiler", "flame"], ["Bathroom", "sparkle"], ["Heating", "house"], ["Leak", "drop"], ["Larger project", "hammer"], ["Something else", "other"]],
    [WHICH_FAQ("R Thomas Plumbing and Heating Ltd"),
     {"q": "Where do you work?", "a": "We are based in Cardiff and work throughout South Wales and the West of England."},
     {"q": "Do you take on larger projects?", "a": "Yes. We have worked on projects for Cardiff Council, Swansea Council, Wales and West Housing Association, and Cardiff and Vale College."},
     QUOTE_FAQ("07766 496303")],
    "Boiler or bathroom on your list?",
    ["Cardiff", "Cyncoed", "South Wales"],
    [],
))

# 10. Persson Electrical Ltd (Sutton-in-Craven) – misspelt page address, still says 2023 ----------
made.append(lead(
    "persson-electrical", "#3B7A57",
    {"name": "Persson Electrical", "short": "Persson Electrical", "sub": "Electrical, Solar & EV", "logo_icon": "bolt",
     "trade": "Electricians & solar installers", "town": "Sutton-in-Craven", "county": "North Yorkshire",
     "phone": "07740 498699", "phone_tel": "07740498699", "email": "info@perssonelectrical.com",
     "hours": "", "company_line": "Persson Electrical Ltd · Company no. 12157117"},
    {"title": "Persson Electrical – Solar, Battery & Electrician near Skipton",
     "description": "NICEIC approved and MCS accredited electricians near Skipton. Solar panels, battery storage, EV chargers, rewiring, fuse boards and testing across Yorkshire."},
    {"eyebrow": "Skipton · Craven · Yorkshire", "h1": "Solar, batteries", "h1_accent": "and electrics.",
     "lead": "NICEIC approved and MCS accredited, with over 25 years' experience in the electrical contracting industry.",
     "img": ("1761472823286-9f6093ed6663", "Houses with solar panels under a rainbow")},
    ["Which? Trusted Trader", "NICEIC approved contractor", "MCS accredited", "Rated 5.0 on Which?"],
    ["Solar panels", "Battery storage", "EV chargers", "Rewiring", "Fuse boards", "Electric showers", "Landlord certificates", "EICRs", "Outdoor wiring", "CCTV", "Alarms", "Home automation", "Commercial fire alarms"],
    {"eyebrow": "What we do", "heading": ["From one socket", "to a solar roof."],
     "intro": "Honest, practical advice, and any job small or large. We work in homes, businesses and on farms.",
     "items": [
         svc("Solar panels", "Domestic, commercial and agricultural solar, on-roof or in-roof.", "sparkle"),
         svc("Battery storage", "Battery storage, including added to a solar system you already have.", "board"),
         svc("EV chargers", "Electric vehicle charging points for homes and businesses.", "car"),
         svc("Electrics", "Rewiring, fuse boards, electric showers and repairs.", "bolt"),
         svc("Testing", "EICRs, inspections and landlord certificates.", "search"),
         svc("CCTV & alarms", "CCTV, alarms, access control and home automation.", "shield"),
     ]},
    revs("persson-electrical-ltd"),
    [["Solar", "sparkle"], ["Battery", "board"], ["EV charger", "car"], ["Electrics", "bolt"], ["Testing", "search"], ["Something else", "other"]],
    [WHICH_FAQ("Persson Electrical Ltd"),
     {"q": "Can you add a battery to my solar panels?", "a": "Yes. We can add battery storage to an existing solar system."},
     {"q": "Which areas do you cover?", "a": "We are based near Skipton and work around Yorkshire, mainly North Yorkshire and the Craven area, and are happy to work nationally."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07740 498699 for a free quotation."}],
    "Thinking about solar?",
    ["Skipton", "Sutton-in-Craven", "Keighley", "Craven", "North Yorkshire", "Yorkshire"],
    [],
    free_quotes=True,
))

print("\n".join(made))
