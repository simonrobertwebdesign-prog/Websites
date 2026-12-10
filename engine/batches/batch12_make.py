"""Write engine/data/<slug>.json for batch 12 of preview leads (10 Dec 2026).

10 new leads from the scheduled evening run (fired 10 Dec, 18:44 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1650551182991-b07558247564": ("Immo Wegmann", "tinkerman"),
    "1732660513320-a6b489f3fece": ("Marc Zeman", "der_zeman"),
    "1560184897-ae75f418493e": ("Francesca Tosolini", "fromitaly"),
    "1711098256574-7b497260cdc9": ("Elise Brown", "elise_flauntdigital"),
    "1658758904121-ee49fc5e205c": ("Immo Wegmann", "tinkerman"),
    "1566664981274-ef2008590fe5": ("Belinda Fewings", "bel2000a"),
    "1659930087003-2d64e33181f7": ("Craft Kitties", "craftkitties"),
    "1758101755915-462eddc23f57": ("Toolmash Expo", "toolmash"),
    "1660330589693-99889d60181e": ("Raze Solar", "razesolar"),
    "1618840626133-54463084a141": ("Peter Herrmann", "tama66"),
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

# 1. J Child Mechanical Plumbing Gas Ltd (Renhold, Bedford) ---------------------------
made.append(lead(
    "j-child-plumbing", "#1D5C8C",
    {"name": "J Child Plumbing", "short": "J Child", "sub": "Plumbing, Heating & Gas", "logo_icon": "flame",
     "trade": "Plumbers & heating engineers", "town": "Renhold", "county": "Bedfordshire",
     "phone": "01462 413413", "phone_tel": "01462413413", "email": "info@jchildplumbing.co.uk",
     "hours": "", "company_line": "J Child Mechanical Plumbing Gas Ltd · Company no. 09024745"},
    {"title": "J Child Plumbing – Plumbing, Heating & Gas in Bedford",
     "description": "Gas Safe registered plumbing and heating engineers based in Renhold, looking after homes and businesses across Bedford, Milton Keynes and the surrounding towns since 2000."},
    {"eyebrow": "Renhold · Bedford", "h1": "Plumbing and heating,", "h1_accent": "done properly.",
     "lead": "From a dripping tap to a full bathroom refit or a new boiler, our Gas Safe registered engineers handle every job with the same level of care, from our base in Renhold since 2000.",
     "img": ("1650551182991-b07558247564", "Heating pipes and valves in a plant room")},
    ["Which? Trusted Trader", "Gas Safe registered (548390)", "Since 2000", "Domestic & commercial"],
    ["Boiler replacement", "Boiler servicing", "Boiler repair", "Central heating", "Radiators", "Underfloor heating", "Air source heat pumps", "Air conditioning", "Bathrooms", "Unvented cylinders", "Water softeners", "Plant rooms"],
    {"eyebrow": "What we do", "heading": ["Plumbing and heating,", "domestic and commercial."],
     "intro": "Gas engineers and plumbers specialising in maintenance, servicing and construction of plumbing, heating, ventilation, gas and other mechanical services, at home and at work.",
     "items": [
         svc("Boiler replacement", "Vaillant-approved boiler installations, with free estimates and no pressure sales.", "flame"),
         svc("Servicing & repairs", "Annual boiler servicing to keep your boiler running safely, plus boiler repairs.", "wrench"),
         svc("Central heating & controls", "Smart thermostats, radiator upgrades and full heating system installations.", "house"),
         svc("Bathrooms", "Repairs, replacements, sealing and full bathroom refits handled in-house.", "drop"),
         svc("Heat pumps & underfloor heating", "Air source heat pump and underfloor heating design and installation.", "leaf"),
         svc("Air conditioning", "Servicing, repairs and new installations for homes and businesses.", "sparkle"),
     ]},
    [rev("They're my go-to plumbers. They service my gas heating every year, and recently replaced my shower and kitchen tap. … They do the extra mile when necessary, staying on to sort out a problem. I have no hesitation in recommending them.", "Hertfordshire"),
     rev("The team displayed excellent customer service and went the extra mile to get out to us and fix our heating and hot water issues knowing we had a new baby in the house too. … Prompt and efficient service. Thank you! Would highly recommend", "Hertfordshire"),
     rev("The initial survey was informative and Alan and Mickey carried out a very professional job, seemingly never stopping for a break to get the work done to schedule (new boiler and radiators). … Definitely recommended.", "Bedford")],
    [["Boiler", "flame"], ["Boiler service", "wrench"], ["Heating", "house"], ["Bathroom", "drop"], ["Air conditioning", "sparkle"], ["Something else", "other"]],
    [WHICH_FAQ("J Child"),
     {"q": "Are you Gas Safe registered?", "a": "Yes, our registration number is 548390. We are Domestic and Commercial Gas Safe registered."},
     {"q": "Do you do commercial plumbing and heating?", "a": "Yes. Alongside our domestic work we handle commercial plumbing and heating for pubs, offices, schools and care homes, with planned maintenance contracts and one-off jobs."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01462 413413, and we will get back to you with a free written estimate."}],
    "Need a plumber or heating engineer?",
    ["Bedford", "Milton Keynes", "Stevenage", "Hitchin", "Letchworth Garden City", "Cambridge"],
    [],
    free_quotes=True,
))

# 2. M J Burrells Plumbing and Heating Ltd (Wilden, Bedford) --------------------------
made.append(lead(
    "mj-burrells", "#0F6E6E",
    {"name": "MJ Burrells", "short": "MJ Burrells", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Plumbers & heating engineers", "town": "Bedford", "county": "Bedfordshire",
     "phone": "01234 400173", "phone_tel": "01234400173", "email": "info@mjburrells.co.uk",
     "hours": "", "company_line": "M J Burrells Plumbing and Heating Ltd · Company no. 08963388"},
    {"title": "MJ Burrells – Plumbing & Heating in Bedford",
     "description": "A local family business providing professional heating and plumbing services across Bedfordshire, Hertfordshire and Buckinghamshire, for homes and businesses."},
    {"eyebrow": "Bedford · Bedfordshire", "h1": "Family run, local experts,", "h1_accent": "great service.",
     "lead": "MJ Burrells is a local family business providing professional heating and plumbing services across Bedfordshire, Hertfordshire, Buckinghamshire and surrounding areas.",
     "img": ("1732660513320-a6b489f3fece", "Plumber laying underfloor heating pipes")},
    ["Which? Trusted Trader", "Gas Safe registered engineers", "24/7 emergency plumbing", "Family run business"],
    ["Boiler installation", "Boiler servicing", "Boiler repairs", "Gas services", "Power flushing", "Central heating", "Plumbing", "Bathrooms", "Tiling", "Burst pipes", "Leaks", "Blockages"],
    {"eyebrow": "What we do", "heading": ["Heating and plumbing,", "home and business."],
     "intro": "We install and maintain heating and plumbing systems in both domestic and commercial settings, and our team supports you from first enquiry through to completion.",
     "items": [
         svc("Boilers", "Our Gas Safe registered engineers install and maintain boilers from all recognised manufacturers.", "flame"),
         svc("Gas services", "Boilers, gas fires and appliances kept in top working order, with inspections, testing and annual certification.", "shield"),
         svc("Plumbing & heating", "All general plumbing and heating works in domestic and commercial properties.", "wrench"),
         svc("24-hour emergencies", "On hand around the clock for burst pipes, leaks, blockages and other emergency repairs.", "clock"),
         svc("Power flushing", "Cleans sludge and corrosion from pipes and radiators so hot water can circulate properly.", "drop"),
         svc("Bathrooms & tiling", "Bathroom installations and renovations, plus floor and wall tiling.", "sparkle"),
     ]},
    [rev("Matt came to service the boiler - we had been having a few pressure issues which he explained the probable reasons for - was very knowledgeable and trustworthy and reasonably priced. … Would 100% recommend and use every time going forward …", "Bedford"),
     rev("Thank you for the excellent service. The work I requested was completed within 48 hours, which was fantastic. From start to finish, the service was efficient, professional and reliable. Excellent workmanship and, ultimately, great customer service. Would highly recommend!", "Bedford"),
     rev("We suddenly lost all our water supply and two people recommended Matt. What a great decision to contact him. Matt and Ryan were professional, knowledgeable and courteous. Matt diagnosed the issue quickly and replaced the faulty valve. We now have water! Life saver!", "Bedford")],
    [["Boiler", "flame"], ["Boiler service", "shield"], ["Plumbing", "wrench"], ["Emergency", "clock"], ["Bathroom", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("MJ Burrells"),
     {"q": "Do you offer emergency call-outs?", "a": "Yes. We provide 24/7 emergency plumbing services in Bedford for leaks, blockages and heating failures."},
     {"q": "Are your engineers qualified?", "a": "Yes. Every engineer in the MJ Burrells team holds qualifications from City & Guilds, and installations are completed and tested by Gas Safe-approved engineers."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01234 400173. We will arrange a convenient time to visit and give a free, no-obligation quote."}],
    "Need a plumber in Bedford?",
    ["Bedford", "Bedfordshire", "Hertfordshire", "Buckinghamshire"],
    [],
    free_quotes=True,
))

# 3. AGL uPVC Sprayers Limited (Stevenage, Hertfordshire) -----------------------------
made.append(lead(
    "agl-upvc-sprayers", "#3D4A5C",
    {"name": "AGL uPVC Sprayers", "short": "AGL", "sub": "uPVC Spraying", "logo_icon": "brush",
     "trade": "uPVC sprayers", "town": "Stevenage", "county": "Hertfordshire",
     "phone": "01438 487101", "phone_tel": "01438487101", "email": "upvc@aglupvc.co.uk",
     "hours": "", "company_line": "AGL uPVC Sprayers Limited · Company no. 10703735"},
    {"title": "AGL uPVC Sprayers – uPVC Spraying in Stevenage & Hertfordshire",
     "description": "Family run uPVC spraying for windows, doors, fascias, soffits, guttering, cladding and garage doors, based in Stevenage and Hitchin."},
    {"eyebrow": "Stevenage & Hitchin · Hertfordshire", "h1": "uPVC spraying with a durable,", "h1_accent": "factory like finish.",
     "lead": "We spray uPVC windows, doors, fascias, soffits, guttering, cladding, bifold doors and garage doors, with colours matched to Farrow & Ball, Dulux and RAL ranges.",
     "img": ("1560184897-ae75f418493e", "House porch with a black front door")},
    ["Which? Trusted Trader", "Family run, founded in 2010", "TrustMark member", "No subcontractors"],
    ["uPVC windows", "Front doors", "Bifold doors", "Garage doors", "Fascias", "Soffits", "Guttering", "Cladding", "Colour matching", "Roofline", "Flooring", "Refurbishment"],
    {"eyebrow": "What we do", "heading": ["A new colour,", "without new windows."],
     "intro": "AGL uPVC Sprayers provide property refurbishment services to homeowners: uPVC spraying, roof line supply and installation, flooring, and general refurbishment and building works.",
     "items": [
         svc("Windows & doors", "uPVC windows, front doors and bifold doors sprayed to a durable, factory like finish.", "brush"),
         svc("Garage doors", "Garage doors sprayed to a new colour.", "car"),
         svc("Roofline spraying", "Fascias, soffits, guttering and cladding sprayed to match.", "roof"),
         svc("Colour matching", "Colours matched to a wide range of manufacturers, including Farrow & Ball, Dulux and RAL.", "sparkle"),
         svc("Roofline fitting", "Supply and installation of fascias, soffits and guttering in various colours and styles.", "hammer"),
         svc("Flooring", "Supply and fitting of LVT, carpet, carpet tiles, wood, laminate and vinyl flooring.", "board"),
     ]},
    [rev("Absolutely brilliant service and I couldn’t be happier with the finished result. We have had our front door, garage door and meter box sprayed and they all look amazing — such a transformation. … I would 100% use them again and wouldn’t hesitate to recommend them to anyone looking to have their UPVC sprayed.", "Hertfordshire"),
     rev("We had two first-floor white UPVC windows that didn't match the new anthracite origin bi-fold doors on the ground floor. AGL did a fantastic job spray painting the frames - a complete transformation - it's incredible! The guys on the job were really efficient and AGL provided a professional, friendly service all round. Highly recommended.", "Hertfordshire"),
     rev("Excellent job completed on my UPvc door. The colour was matched perfectly and the work was quick, efficient and tidy with good consideration to my property.", "Hertfordshire")],
    [["Windows", "brush"], ["Front door", "house"], ["Garage door", "car"], ["Roofline", "roof"], ["Flooring", "board"], ["Something else", "other"]],
    [WHICH_FAQ("AGL uPVC Sprayers"),
     {"q": "What colours can you do?", "a": "Colours can be matched to a wide range of manufacturers, including Farrow & Ball, Dulux and RAL colour ranges."},
     {"q": "Which areas do you cover?", "a": "We are based in Stevenage & Hitchin, covering Hertfordshire, Cambridgeshire, parts of Essex, parts of Bedfordshire and the surrounding areas & villages."},
     QUOTE_FAQ("01438 487101")],
    "Want a new colour for your windows or doors?",
    ["Stevenage", "Hitchin", "Hertfordshire", "Cambridgeshire", "Bedfordshire", "Essex"],
    [],
))

# 4. F. T. Gearing Landscape Services Limited (Stevenage, Hertfordshire) --------------
made.append(lead(
    "ft-gearing", "#2F6B3A",
    {"name": "FT Gearing Landscape Services", "short": "FT Gearing", "sub": "Landscaping & Gardens", "logo_icon": "leaf",
     "trade": "Landscapers", "town": "Stevenage", "county": "Hertfordshire",
     "phone": "01438 369321", "phone_tel": "01438369321", "email": "sales@ft-gearing.co.uk",
     "hours": "", "company_line": "F. T. Gearing Landscape Services Limited · Company no. 01280116"},
    {"title": "FT Gearing Landscape Services – Landscaping in Stevenage, Hertfordshire",
     "description": "A family run landscape business established in 1961: garden maintenance, landscaping, fencing, patios, driveways and tree work across Herts, Beds and Cambs."},
    {"eyebrow": "Stevenage · Hertfordshire", "h1": "Landscaping and gardens,", "h1_accent": "family run since 1961.",
     "lead": "Gearing Landscape Services is an established, family run local business, providing a full range of hard and soft all-year-round landscaping services.",
     "img": ("1711098256574-7b497260cdc9", "Landscaped garden patio with furniture and plants")},
    ["Which? Trusted Trader", "Family run since 1961", "ISO 9001 & 14001 certified", "Domestic & commercial"],
    ["Garden maintenance", "Garden clearance", "Turfing", "Fencing", "Sheds", "Pergolas", "Summer-houses", "Driveways", "Patios", "Concrete bases", "Stump grinding", "Tree work"],
    {"eyebrow": "What we do", "heading": ["Hard and soft landscaping,", "all year round."],
     "intro": "From garden maintenance and clearance to new patios, driveways and fencing, we take on projects however small or large.",
     "items": [
         svc("Garden maintenance", "Hedge trimming, grass cutting, lawn care, weed control and shrub planting.", "leaf"),
         svc("Patios & driveways", "Patios, driveways, paths, steps and concrete bases.", "board"),
         svc("Fencing & garden buildings", "Fencing, sheds, pergolas and summer-houses.", "house"),
         svc("Turfing & clearance", "Garden clearance, turfing and seeding.", "check"),
         svc("Tree work", "Tree removal, reductions, thinning, planting and stump grinding.", "scissors"),
         svc("Commercial grounds", "Grounds maintenance for commercial sites, hotel and housing association estates and schools.", "shield"),
     ]},
    [rev("F T Gearing have done an excellent job of replacing a very dilapidated fence. The whole job was done in a very professional way all the way from responding promptly to my initial contact, coming to see the job, the quotation and the men turning up on time and thoroughly cleaning up afterwards. … The new fence is neat and looks good. …", "Hertfordshire"),
     rev("I really appreciated how from the moment we met to quote, to the moment the work was completed I felt that the only thing that mattered was doing a good job that met my needs.", "Hertfordshire"),
     rev("FT Gearing Landscape Services Ltd have given us a beautiful patio, very attractive paving and two large steps - one outside our living room and one outside our music room. … We would certainly employ FT Gearing Landscape Services Ltd again. They did excellent work - with promptness, politeness and efficiency.", "Hertfordshire")],
    [["Garden maintenance", "leaf"], ["Patio or driveway", "board"], ["Fencing", "house"], ["Turfing", "check"], ["Tree work", "scissors"], ["Something else", "other"]],
    [WHICH_FAQ("FT Gearing Landscape Services"),
     {"q": "How long have you been going?", "a": "Gearing Landscape Services is a family owned business established in 1961."},
     {"q": "Who do you work for?", "a": "Our customers include domestic customers as well as local businesses, business parks, local authorities, hotels, housing associations, care homes and schools."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01438 369321 to discuss your project and arrange a free no obligation quote."}],
    "Planning work in your garden?",
    ["Stevenage", "Hertfordshire", "Bedfordshire", "Cambridgeshire"],
    [],
    free_quotes=True,
))

# 5. RS Heating Ltd (Ware, Hertfordshire) ---------------------------------------------
made.append(lead(
    "rs-heating", "#B4441E",
    {"name": "RS Heating", "short": "RS Heating", "sub": "Heating & Plumbing", "logo_icon": "flame",
     "trade": "Heating engineers", "town": "Ware", "county": "Hertfordshire",
     "phone": "01920 460250", "phone_tel": "01920460250", "email": "office@rsheatingltd.com",
     "hours": "", "company_line": "RS Heating Ltd · Company no. 06538582"},
    {"title": "RS Heating – Boilers & Central Heating in Ware, Hertfordshire",
     "description": "A family run business with 30 years heating and plumbing experience. Level 3 accredited Worcester installers with Gas Safe registered engineers, based in Herts."},
    {"eyebrow": "Ware · Hertfordshire", "h1": "Heating and plumbing,", "h1_accent": "with a personal service.",
     "lead": "A family run business with 30 years heating and plumbing experience behind us, offering a bespoke service tailored to your home and workmanship you can rely on.",
     "img": ("1658758904121-ee49fc5e205c", "Close-up of heating pipework and controls")},
    ["Which? Trusted Trader", "Worcester accredited installer", "Gas Safe registered engineers", "Interest free finance available"],
    ["New boilers", "Boiler servicing", "Boiler repairs", "Central heating", "Radiators", "Heating controls", "Power flushing", "Underfloor heating", "Unvented cylinders", "Water softeners", "Immersion heaters", "Gas safety checks"],
    {"eyebrow": "What we do", "heading": ["Quality heating services", "across Hertfordshire."],
     "intro": "We cater to all domestic and business customers’ central heating systems and gas services requirements.",
     "items": [
         svc("Boiler installations", "Modern condensing boilers from Worcester Bosch, with a free home survey and a bespoke quote.", "flame"),
         svc("Servicing & repairs", "Boiler servicing and repairs by Gas Safe registered engineers.", "wrench"),
         svc("Central heating", "Central heating installation and servicing, radiators and power flushing.", "house"),
         svc("Heating controls", "Worcester accredited wireless heating controls.", "bulb"),
         svc("Hot water", "Unvented cylinders, immersion heaters and water softeners.", "drop"),
         svc("Gas safety", "Gas safety testing and inspection.", "shield"),
     ]},
    [rev("Have used RS Heating several times over the last seven years (boiler replacement and servicing, general repairs, and more recently a HWC replacement from a vented to an unvented system. Scott and the team have always delivered high-quality work at a competitive price, plus they are very reliable. I wouldn't use anyone else.", "Hertfordshire"),
     rev("New boiler fit. Scott responded quickly with a visit then produced an accurate quote. The job went well on the day, and the work was completed as promised within the day. All very neat and all packaging etc. was removed from the flat at the end. Good support from the office as well. Very happy with the whole process.", "Hertfordshire"),
     rev("… My old boiler completely broke down and RS were able to bring the work forward at very short notice, so I was only without heat for two days. An excellent job, carried out with the minimum of disruption, by a very pleasant engineer. The office is easy to contact and everyone has been very helpful.", "Hertfordshire")],
    [["New boiler", "flame"], ["Boiler service", "wrench"], ["Central heating", "house"], ["Hot water", "drop"], ["Gas safety", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("RS Heating"),
     {"q": "Can I spread the cost of a new boiler?", "a": "Yes. 0% interest free credit is available on selected Worcester Bosch boilers."},
     {"q": "Are you accredited?", "a": "Yes. We are level 3 accredited Worcester installers, and our engineers are Gas Safe registered."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01920 460250. A Gas Safe accredited engineer will survey your home and provide a bespoke quote."}],
    "Looking for a new boiler?",
    ["Ware", "Welwyn", "Broxbourne", "Hertfordshire"],
    [],
    free_quotes=True,
))

# 6. Imagine Home Improvements Ltd (Southampton, Hampshire) ---------------------------
made.append(lead(
    "imagine-home-improvements", "#5B3C88",
    {"name": "Imagine Home Improvements", "short": "Imagine", "sub": "Windows, Doors & Home Improvements", "logo_icon": "house",
     "trade": "Windows, doors & home improvements", "town": "Southampton", "county": "Hampshire",
     "phone": "07570 150663", "phone_tel": "07570150663", "email": "imaginehomeimprovements@outlook.com",
     "hours": "", "company_line": "Imagine Home Improvements Ltd · Company no. 11632700"},
    {"title": "Imagine Home Improvements – Windows, Doors & Bathrooms in Southampton",
     "description": "A family-run business founded by cousins Brad and Jay: windows, doors, conservatories, fascias, bathrooms and building works across Hampshire."},
    {"eyebrow": "Southampton · Hampshire", "h1": "Quality you deserve,", "h1_accent": "dependability you can count on.",
     "lead": "A family-run business founded by cousins Brad and Jay, with over 40 years of combined experience in the window and building industry.",
     "img": ("1566664981274-ef2008590fe5", "Doorway into a garden conservatory")},
    ["Which? Trusted Trader", "Family-run business", "A* rated glass as standard", "We cover all of Hampshire"],
    ["Windows", "Doors", "Bi-fold doors", "Composite doors", "Conservatories", "Conservatory roofs", "Fascias & soffits", "Guttering", "Cladding", "Decking", "Bathrooms", "Building works"],
    {"eyebrow": "What we do", "heading": ["Windows, doors", "and so much more."],
     "intro": "From start to finish, we take pride in delivering the highest standards of craftsmanship and reliability, on projects large or small.",
     "items": [
         svc("Windows", "Design, supply and fit of windows, bay windows and vertical sliders, double and triple glazed.", "check"),
         svc("Doors", "Composite and uPVC doors, French doors, sliding patio doors and bespoke bi-fold doors.", "house"),
         svc("Conservatories", "Bespoke conservatories designed and built to fit your exact requirements, and roof conversions.", "sparkle"),
         svc("Fascias, soffits & gutters", "Fascias, soffits, guttering and cladding.", "roof"),
         svc("Bathrooms", "A complete bespoke service to help you have the beautiful bathroom you’ve always wanted.", "drop"),
         svc("Building works", "Building works, decking and balustrades.", "hammer"),
     ]},
    [rev("Recently had 6 windows & our front door replaced by Brad & Jay. They were brilliant from start to finish, very professional, rectified product issues we hadn't even noticed, completed the job to a high standard within the time frame & budget agreed.", "Southampton"),
     rev("Imagine Homes have built us a bathroom which is better than we could have ever imagined! Jay and Brad and their team, are all highly skilled professionals who produce high quality workmanship. … They are tidy, friendly, respectful and honest and keep you well informed at all stages of the project. …", "Southampton"),
     rev("New patio door and Windows installed and old defective ones removed Very helpful with guiding us through choice of replacement Excellent work carried out and Very diligent clearing up afterwards Very competitive price Very courteous Would highly recommend", "Southampton")],
    [["Windows", "check"], ["Doors", "house"], ["Conservatory", "sparkle"], ["Fascias & gutters", "roof"], ["Bathroom", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Imagine Home Improvements"),
     {"q": "Who runs the business?", "a": "Imagine Home Improvements is a family-run business founded by cousins Brad and Jay, with over 40 years of combined experience in the window and building industry."},
     {"q": "What glass do you use?", "a": "We always use A* rated glass as standard, for energy efficiency and durability."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07570 150663 for a free quote. We cover all areas within Hampshire."}],
    "Thinking about new windows or doors?",
    ["Southampton", "Hampshire"],
    [],
    free_quotes=True,
))

# 7. FPJ Carpentry Limited (Waterlooville, Hampshire) ---------------------------------
made.append(lead(
    "fpj-carpentry", "#8A5A2B",
    {"name": "FPJ Carpentry", "short": "FPJ", "sub": "Carpentry & Building", "logo_icon": "hammer",
     "trade": "Carpenters & builders", "town": "Waterlooville", "county": "Hampshire",
     "phone": "07966 458816", "phone_tel": "07966458816", "email": "paul@fpjcarpentry.co.uk",
     "hours": "", "company_line": "FPJ Carpentry Limited · Company no. 08437127"},
    {"title": "FPJ Carpentry – Carpentry & Building in Waterlooville, Hampshire",
     "description": "A family owned carpentry and building business, completing projects throughout Hampshire and the South West, from bespoke carpentry to kitchens and loft conversions."},
    {"eyebrow": "Waterlooville · Hampshire", "h1": "Bespoke carpentry", "h1_accent": "and building work.",
     "lead": "As a family owned limited company of over 40 years, our focus on quality and service has seen our business thrive and grow, solely through recommendation.",
     "img": ("1659930087003-2d64e33181f7", "Carpenter marking a line on a wooden board")},
    ["Which? Trusted Trader", "Family owned", "Level 3 NVQ in carpentry & joinery", "Free quotes"],
    ["Carpentry", "Joinery", "Fitted wardrobes", "Doors", "Kitchens", "Loft conversions", "Extensions", "Porches", "Garage conversions", "Conservatories", "Roofing", "Double glazing"],
    {"eyebrow": "What we do", "heading": ["All aspects of building", "and carpentry."],
     "intro": "We have completed countless projects throughout Hampshire and the South West, and we put dedication and passion into our work every day.",
     "items": [
         svc("Carpentry & joinery", "All carpentry to a high standard, from bespoke wardrobes to new doors.", "hammer"),
         svc("Kitchens", "Kitchen design, installation, worktops and tiling.", "board"),
         svc("Conversions & extensions", "Loft conversions, garage conversions, extensions and porches.", "house"),
         svc("Conservatories", "Conservatory repairs, maintenance and roof replacement.", "sparkle"),
         svc("Roofing & double glazing", "Roofing, warm roofs, and double glazing installation and repairs.", "roof"),
         svc("Bedrooms & bathrooms", "Fitted bedrooms and wardrobes, and bathroom installation.", "drop"),
     ]},
    [rev("I was a little worried when I placed the order with FPJ without ever having met him. But he turned up as agreed and the Howdens units were delivered as promised. Paul and his colleague George then put in four days hard work and the result is stunning. They were punctual, polite and helpful. …", "", "Which? Trusted Traders customer"),
     rev("Paul installed 2 Velux windows for us. The work was carried out very professionally and on time. Both he and Harrison were very pleasant and gave us confidence that we had made the right choices of windows for the rooms. …", "", "John in Hampshire"),
     rev("Work done excellent. Complete re-roofing in two days. Flexible due to weather conditions. Comment from neighbour \"Looks like a new Conservatory\"", "", "Richard - Customer in Hampshire")],
    [["Carpentry", "hammer"], ["Kitchen", "board"], ["Conversion", "house"], ["Conservatory", "sparkle"], ["Roofing", "roof"], ["Something else", "other"]],
    [WHICH_FAQ("FPJ Carpentry"),
     {"q": "How long have you been going?", "a": "We are a family owned limited company of over 40 years, and the business has grown solely through recommendation and a very loyal client base."},
     {"q": "Which areas do you cover?", "a": "We have completed countless projects throughout Hampshire and the South West."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07966 458816 for a free quote."}],
    "Planning some carpentry or building work?",
    ["Waterlooville", "Hampshire", "South West"],
    [],
    free_quotes=True,
))

# 8. WTF Electrical Services Ltd (Southampton, Hampshire) -----------------------------
made.append(lead(
    "wtf-electrical", "#C2410C",
    {"name": "WTF Electrical Services", "short": "WTF Electrical", "sub": "Electrical Services", "logo_icon": "bolt",
     "trade": "Electricians", "town": "Southampton", "county": "Hampshire",
     "phone": "023 8030 8683", "phone_tel": "02380308683", "email": "hello@wtfelectrical.com",
     "hours": "", "company_line": "WTF Electrical Services Ltd · Company no. 13396193"},
    {"title": "WTF Electrical Services – Electrician in Southampton & the New Forest",
     "description": "A local family business serving the New Forest, Southampton and Hampshire. NICEIC Approved Contractor, Which? Trusted Trader and TrustMark accredited."},
    {"eyebrow": "Southampton · New Forest · Hampshire", "h1": "Straight talking solutions,", "h1_accent": "no jargon.",
     "lead": "WTF Electrical Services Ltd is a local family business founded in 2021, serving the New Forest, Southampton and Hampshire, for private and business customers alike.",
     "img": ("1758101755915-462eddc23f57", "Electrician testing an electrical panel with a multimeter")},
    ["Which? Trusted Trader", "NICEIC Approved Contractor", "TrustMark accredited", "ECA Member"],
    ["Rewires", "New circuits", "Fuse boards", "Fault finding", "EICRs", "Landlord certificates", "Electric showers", "Outdoor wiring", "Outdoor lighting", "CCTV", "PAT testing", "Emergency lighting"],
    {"eyebrow": "What we do", "heading": ["Anything electrical,", "done right."],
     "intro": "Straight talking advice and the right solution at a competitive price to suit your budget.",
     "items": [
         svc("Installations & new circuits", "From simple like-for-like replacements to new circuits.", "bolt"),
         svc("Rewires & fuse boards", "Rewires and fuse board upgrades.", "wrench"),
         svc("Fault finding", "Tracking down and fixing those nuisance problems.", "search"),
         svc("Inspections & EICRs", "Periodic inspections, EICRs and landlord safety certificates.", "shield"),
         svc("Outdoor electrics", "Outdoor wiring, sockets and lighting.", "bulb"),
         svc("CCTV & testing", "CCTV, PAT testing and emergency lighting.", "check"),
     ]},
    [rev("Danny came when he said he would, equipped to do the work, which was done to our satisfaction. He was pleasant and tidied up after himself. … He did not push us to spend money unnecessarily.", "Southampton"),
     rev("Danny went above and beyond to accommodate my requests - from the big jobs to the little - as he performed an EICR and various electrical jobs around the home. He was punctual and communicated throughout in a friendly and extremely clear way, both in person and via email. … We highly recommend Danny.", "Hampshire"),
     rev("Danny was polite, very professional arrived when he said he would and always thoroughly explained what he needed to do to complete the necessary electrical repairs. We would not hesitate in thoroughly recommending him.", "Southampton")],
    [["Installation", "bolt"], ["Rewire / fuse board", "wrench"], ["Fault finding", "search"], ["EICR", "shield"], ["Outdoor", "bulb"], ["Something else", "other"]],
    [WHICH_FAQ("WTF Electrical Services"),
     {"q": "Are you qualified?", "a": "Yes. I am City and Guilds qualified to Level 3 NVQ with ongoing CPD training, and a regularly assessed NICEIC Approved Contractor/Domestic Installer, so I can notify Part P building control on my work."},
     {"q": "Do you offer a warranty?", "a": "Yes. We offer a two-year non-insurance backed no quibble warranty on installations and supplied non consumable parts."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 023 8030 8683. We offer free, no obligation surveys and advice for quotations."}],
    "Need an electrician?",
    ["Southampton", "New Forest", "Hampshire"],
    [],
    free_quotes=True,
))

# 9. Silver Sparks Ltd (New Milton, Hampshire) ----------------------------------------
made.append(lead(
    "silver-sparks", "#475569",
    {"name": "Silver Sparks", "short": "Silver Sparks", "sub": "Electrical Engineers", "logo_icon": "bolt",
     "trade": "Electricians", "town": "New Milton", "county": "Hampshire",
     "phone": "01425 620243", "phone_tel": "01425620243", "email": "phil@silversparks.net",
     "hours": "", "company_line": "Silver Sparks Ltd · Company no. 06470149"},
    {"title": "Silver Sparks – Electricians in New Milton & the New Forest",
     "description": "A local family business, established in 2002 and NICEIC Approved, covering the New Forest, south Hampshire and the eastern edge of Dorset."},
    {"eyebrow": "New Milton · New Forest", "h1": "Everything electrical,", "h1_accent": "from a socket to a rewire.",
     "lead": "We are a local family business serving the New Forest, Christchurch and Lymington areas, offering everything electrical from a new socket or light fitting to a complete rewire.",
     "img": ("1660330589693-99889d60181e", "Electrician working on an electrical panel")},
    ["Which? Trusted Trader", "NICEIC Approved", "Established in 2002", "TrustMark registered"],
    ["Rewires", "Fuse boards", "Sockets", "Lighting", "Electric showers", "EICRs", "Landlord certificates", "Outdoor wiring", "Underfloor heating", "Storage heaters", "Electrical heating", "Emergency call-outs"],
    {"eyebrow": "What we do", "heading": ["Electrical work", "for the New Forest."],
     "intro": "Our goal is to provide you with the best service and installation of electrical services, and to build long term relationships with our clients.",
     "items": [
         svc("Electrical installations", "A full range of electrical installations, including rewires, lighting and fuse boards.", "bolt"),
         svc("Electrical inspections", "EICRs for commercial and domestic customers, and landlord safety certificates.", "search"),
         svc("Heating & hot water", "Installation and repair of electrical heating, including underfloor heating and storage heaters.", "flame"),
         svc("Repairs", "Electrical repairs and emergency call-outs.", "wrench"),
         svc("Outdoor electrics", "Outdoor wiring and lighting.", "bulb"),
         svc("Electric showers", "Electric shower installation.", "drop"),
     ]},
    [rev("We asked Phil to fit new kitchen downlighters as the ones we had were not working at all well. Shortly before he was due to attend the outside PIR lights came on permanently and we asked him to deal with this as well. This was not a problem for him and both jobs were completed on the same day. We found him easy to speak to and obviously capable and competent.", "Hampshire"),
     rev("Had excellent service by Phil. We had a light moved and socket moved out the way for new doors and windows and also had 4 lights exchanged for new ones. Phil was very accommodating as we needed a few visits to get the work done. Always timely and kept me updated throughout. Would highly recommend. Thanks again.", "Hampshire"),
     rev("… We have used Phil on a number of occasions, at two of our homes, and as usual he was efficient, tidy, thorough, polite and reasonably priced. All done promptly and to our satisfaction.", "Hampshire")],
    [["Installation", "bolt"], ["Inspection / EICR", "search"], ["Heating", "flame"], ["Repair", "wrench"], ["Outdoor", "bulb"], ["Something else", "other"]],
    [WHICH_FAQ("Silver Sparks"),
     {"q": "Which areas do you cover?", "a": "We cover the New Forest area, south Hampshire, and the eastern edge of Dorset, including Christchurch and Lymington."},
     {"q": "Are you accredited?", "a": "Yes. We are NICEIC Approved, a Which? Trusted Trader and TrustMark registered."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01425 620243. We offer free advice and surveys for quotations."}],
    "Need an electrician in the New Forest?",
    ["New Milton", "New Forest", "Christchurch", "Lymington", "South Hampshire", "East Dorset"],
    [],
    free_quotes=True,
))

# 10. All About Gas, Heating And Plumbing Services Limited (Havant, Hampshire) --------
made.append(lead(
    "all-about-gas", "#1E3A8A",
    {"name": "All About Gas", "short": "All About Gas", "sub": "Gas, Heating & Plumbing", "logo_icon": "flame",
     "trade": "Gas, heating & plumbing engineers", "town": "Havant", "county": "Hampshire",
     "phone": "07834 069488", "phone_tel": "07834069488", "email": "admin@allaboutgas.uk.com",
     "hours": "", "company_line": "All About Gas, Heating And Plumbing Services Limited · Company no. 06304205"},
    {"title": "All About Gas – Heating & Plumbing in Havant, Hampshire",
     "description": "Over 30 years' experience in the gas and plumbing industry, working in domestic and commercial premises across Portsmouth, Hampshire, West Sussex and Surrey."},
    {"eyebrow": "Havant · Hampshire", "h1": "Gas, heating and plumbing,", "h1_accent": "done reliably.",
     "lead": "All About Gas, Heating and Plumbing Services Ltd have over 30 years' experience in the gas and plumbing industry, working in both domestic and commercial premises.",
     "img": ("1618840626133-54463084a141", "Close-up of metal pipework")},
    ["Which? Trusted Trader", "Gas Safe registered (223016)", "Vaillant & Worcester accredited", "Since 2007"],
    ["Boiler installation", "Boiler repairs", "Boiler servicing", "Central heating", "Radiators", "Gas safety checks", "Gas cookers", "Gas fires", "Unvented cylinders", "Power flushing", "Emergency plumbing", "Commercial heating"],
    {"eyebrow": "What we do", "heading": ["Heating and plumbing,", "home and business."],
     "intro": "From emergency boiler breakdowns to complete system upgrades, for homes and commercial premises.",
     "items": [
         svc("Boiler installations", "New boilers fitted by Vaillant and Worcester accredited installers.", "flame"),
         svc("Repairs & servicing", "Boiler repairs and servicing to keep your heating running safely.", "wrench"),
         svc("Central heating & hot water", "Central heating and hot water repairs, radiators and unvented cylinders.", "house"),
         svc("Gas safety checks", "Gas safety testing and inspection, including gas cookers and gas fires.", "shield"),
         svc("Power flushing", "Power flushing and descaling for your heating system.", "drop"),
         svc("Commercial heating", "Commercial boiler services and industrial heating.", "check"),
     ]},
    [rev("Just used them for a couple of plumbing jobs and as usual a very good service. I have used them in the past to service my boiler and other heating jobs as well. Appointments always kept, technicians certainly know their stuff, and the work is done to a high standard. Would certainly recommend!", "Hampshire"),
     rev("Four old radiators were replaced & pipework adjusted, system refilled & checked. Engineer arrived promptly & worked quickly, tidied up & hoovered when done. Invoice was as agreed. Have used this firm several times, all their engineers are prompt, helpful and competent. Highly recommended.", "Hampshire"),
     rev("All About Gas is an outstanding company. They have been servicing my boiler and heating system for the last ten years and I have been hugely impressed with the service they provide. … In summary, I would not hesitate to recommend this company - their staff and the quality of their work is excellent.", "Portsmouth")],
    [["New boiler", "flame"], ["Boiler repair / service", "wrench"], ["Heating", "house"], ["Gas safety check", "shield"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("All About Gas"),
     {"q": "How long have you been going?", "a": "All About Gas, Heating and Plumbing Services Ltd has been delivering heating and plumbing services since 2007, with over 30 years' experience in the gas and plumbing industry."},
     {"q": "Which areas do you cover?", "a": "Portsmouth, Hampshire, West Sussex and Surrey."},
     QUOTE_FAQ("07834 069488")],
    "Need a gas engineer?",
    ["Havant", "Portsmouth", "Hampshire", "West Sussex", "Surrey"],
    [],
))

print("\n".join(made))
