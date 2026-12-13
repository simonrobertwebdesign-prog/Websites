"""Write engine/data/<slug>.json for batch 13 of preview leads (13 Dec 2026).

8 new leads from the scheduled run (fired 13 Dec, 15:52 Europe/London), researched in the cloud with Firecrawl.
Every fact comes from the business's own Which? Trusted Traders page, its own website or Companies House.
Reviews are real 5-star Which? reviews (5/5 on every score), word for word (trimmed with … only).
"Which? Trusted Traders Consumer" is the name Which? itself shows on reviews it collected by phone.
Photos: Unsplash (download_asset called for each one), credited per site.
"""
import json, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
U = "https://images.unsplash.com/photo-{}?ixlib=rb-4.1.0&auto=format&fit=crop&w={}&q=80"
PH = {  # photo id -> (photographer, username)
    "1751486289950-5c4898a4c773": ("Fabian Kleiser", "fabiankleiser"),
    "1758038097288-3ab26c5421aa": ("Savvas Sourmaidis", "savvas_sourmaidis"),
    "1560883123-04646fef95df": ("Pascal Meier", "zhpix"),
    "1775259928422-779c18e32007": ("Christian Rebero Twahirwa", "achrislive"),
    "1696987007764-7f8b85dd3033": ("Clay Banks", "claybanks"),
    "1618069455797-267de9e22126": ("Helen Thomas", "hlthomas"),
    "1578697413954-043f88933241": ("Axel Lopez", "axiel7"),
    "1645651964715-d200ce0939cc": ("benjamin lehman", "abject"),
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


def rev(text, where=None, who=None):
    return {"text": text, "who": who or f"Customer in {where}", "label": "Which? review"}


PHONE_REV = "Which? Trusted Traders Consumer"  # name Which? shows on reviews it took by phone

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

# 1. Exclusive Plumbing and Heating Ltd (Edgbaston, Birmingham) ------------------------
made.append(lead(
    "exclusive-plumbing-heating", "#1F4E8C",
    {"name": "Exclusive Plumbing & Heating", "short": "Exclusive", "sub": "Plumbing & Heating", "logo_icon": "drop",
     "trade": "Plumbers & heating engineers", "town": "Birmingham", "county": "West Midlands",
     "phone": "07904 125209", "phone_tel": "07904125209", "email": "exclusiveplumbingandheating8@gmail.com",
     "hours": "", "company_line": "Exclusive Plumbing and Heating Ltd · Company no. 10325327"},
    {"title": "Exclusive Plumbing & Heating – Plumbing, Heating & Gas in Birmingham",
     "description": "Long-established plumbing, heating and gas engineers in Edgbaston, Birmingham: boilers, repairs, servicing, landlord gas safety certificates and power flushing."},
    {"eyebrow": "Edgbaston · Birmingham", "h1": "Plumbing, heating and gas,", "h1_accent": "done properly.",
     "lead": "Exclusive Plumbing and Heating Ltd provide a full range of plumbing, heating and gas services, from repairs and servicing to new boilers, for homes, landlords and property developers.",
     "img": ("1751486289950-5c4898a4c773", "Insulated heating pipes with a pressure gauge")},
    ["Which? Trusted Trader", "Gas Safe registered", "Domestic & commercial", "Recommended by 100% of customers"],
    ["Boiler installation", "Boiler repairs", "Boiler servicing", "Gas repairs", "Landlord gas safety certificates", "Home buyer surveys", "Power flushing", "Unvented cylinders", "Underfloor heating", "Bathrooms", "Wet rooms", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Plumbing, heating and gas,", "home and business."],
     "intro": "Our client list is long and varied, ranging from first time buyers and home owners to property developers and estate agents.",
     "items": [
         svc("Boiler installations", "New boiler installations, plus servicing and repair work.", "flame"),
         svc("Servicing & repairs", "Servicing, emergency repairs and maintenance for plumbing and heating.", "wrench"),
         svc("Gas safety certificates", "Landlords gas safety checks and certificates for all appliances.", "shield"),
         svc("Power flushing", "Removes sludge and debris from your heating system.", "drop"),
         svc("Unvented cylinders", "Unvented hot water cylinder installation and maintenance.", "house"),
         svc("Underfloor heating", "All types of underfloor heating systems.", "sparkle"),
     ]},
    [rev("Illy and John replaced my ancient boiler with a new Worcester Bosch within the day. Very happy with the price, the quality, the attention to detail. Their work exceeded my expectations; new boiler is quiet, the radiators work better and the hot water is hotter! Wonderful!", "West Midlands"),
     rev("Ilie was prompt and efficient. He kept me informed and turned up on time. He diagnosed the fault which three previous plumbers had failed to do. He completed the work quickly to a high standard and cleaned up after the job thoroughly.", "West Midlands"),
     rev("Ilie and the team were nothing but polite and informative throughout. They kept the house spotless and worked professionally and quickly. … The price was competitive and we couldn’t have asked for more. Wouldn’t hesitate to use them again!", "Worcestershire")],
    [["Boiler", "flame"], ["Repair", "wrench"], ["Gas safety certificate", "shield"], ["Power flush", "drop"], ["Bathroom", "house"], ["Something else", "other"]],
    [WHICH_FAQ("Exclusive Plumbing and Heating"),
     {"q": "Do you work for landlords?", "a": "Yes. We carry out landlords gas safety checks and certificates, and our clients include property developers and estate agents."},
     {"q": "Are you accredited?", "a": "Our engineers are Gas Safe registered, and we are Baxi approved, Vaillant Advance and Worcester accredited installers."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07904 125209 or 0121 244 6126 for advice, guidance and a no obligation quote."}],
    "Need a plumber in Birmingham?",
    ["Birmingham", "Edgbaston", "West Midlands"],
    [],
))

# 2. Ecoflame West Midlands Ltd (Shirley, Solihull) -------------------------------------
made.append(lead(
    "ecoflame-west-midlands", "#B4471B",
    {"name": "Ecoflame", "short": "Ecoflame", "sub": "Heating, Plumbing & Bathrooms", "logo_icon": "flame",
     "trade": "Heating & gas engineers", "town": "Solihull", "county": "West Midlands",
     "phone": "0121 247 9739", "phone_tel": "01212479739", "email": "ecoflame.westmids@gmail.com",
     "hours": "", "company_line": "Ecoflame West Midlands Ltd · Company no. 14669930"},
    {"title": "Ecoflame – Boilers, Heating & Plumbing in Solihull",
     "description": "Gas Safe heating engineers in Solihull with over 30 years' experience in gas repair, installation and servicing, plus kitchen and bathroom installations."},
    {"eyebrow": "Solihull · West Midlands", "h1": "Warm homes, new boilers,", "h1_accent": "no job too small.",
     "lead": "Ecoflame has 3 highly trained heating engineers with over 30 years experience as gas repair, install and service engineers, and over 20 years in kitchens and bathrooms.",
     "img": ("1758038097288-3ab26c5421aa", "Close-up of a copper pipe")},
    ["Which? Trusted Trader", "Gas Safe engineers", "0% finance on Worcester boilers", "30+ years' experience"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Central heating", "Radiators", "Gas fires", "Gas cookers", "Power flushing", "Unvented cylinders", "Bathrooms", "Kitchens", "Emergency plumbing"],
    {"eyebrow": "What we do", "heading": ["Heating, plumbing", "and bathrooms."],
     "intro": "We offer a prompt, courteous service and respect your property as if it was our own. Large enough to cope, small enough to care.",
     "items": [
         svc("New boilers", "Boiler installations, with 0% finance available on Worcester boilers.", "flame"),
         svc("Servicing & repairs", "Annual boiler services and repairs to keep your boiler working efficiently.", "wrench"),
         svc("Heating systems", "Full and part central heating installations and radiators.", "house"),
         svc("Gas fires & cookers", "Gas fire installation, repair and servicing, and gas cookers.", "shield"),
         svc("Plumbing", "Plumbing repairs, emergency plumbing and unvented cylinders.", "drop"),
         svc("Kitchens & bathrooms", "Over 20 years' experience in kitchen and bathroom installations.", "sparkle"),
     ]},
    [rev("Ecoflame were excellent from start to finish. Dan was very tidy, neat and thorough throughout the work. He managed to fit the new boiler where I wanted it and clean up the pipe work from the old one. Very happy with the work - would highly recommend!", "West Midlands"),
     rev("Highly recommend fast, efficient and friendly service. Dan is always punctual, helpful and tidies up after any work. One happy customer!", "West Midlands"),
     rev("Helpful and courteous and very pleased with the work done. Have no hesitation in having them again.", "West Midlands")],
    [["New boiler", "flame"], ["Boiler service / repair", "wrench"], ["Heating", "house"], ["Gas fire", "shield"], ["Bathroom", "sparkle"], ["Something else", "other"]],
    [WHICH_FAQ("Ecoflame"),
     {"q": "Can I spread the cost of a new boiler?", "a": "Yes. We offer 0% finance on Worcester boilers."},
     {"q": "Do you fit bathrooms too?", "a": "Yes. Alongside heating and gas work we have over 20 years' experience in kitchen and bathroom installations."},
     QUOTE_FAQ("0121 247 9739")],
    "Need a heating engineer in Solihull?",
    ["Solihull", "West Midlands"],
    [],
))

# 3. Boiler Plumbing Installations Ltd (BPI, Leicester) ---------------------------------
made.append(lead(
    "bpi-heating", "#0E6B5C",
    {"name": "BPI Heating", "short": "BPI", "sub": "Boiler Plumbing Installations", "logo_icon": "flame",
     "trade": "Plumbing & heating engineers", "town": "Leicester", "county": "Leicestershire",
     "phone": "07971 176504", "phone_tel": "07971176504", "email": "fran@bpi-heating.com",
     "hours": "", "company_line": "Boiler Plumbing Installations Ltd · Company no. 14162813"},
    {"title": "BPI Heating – Boilers, Plumbing & Heating in Leicester",
     "description": "Gas Safe registered plumbing and heating engineers in Leicester since 2005: boiler installations, servicing and repairs, heat pumps, underfloor heating and landlord gas safety certificates."},
    {"eyebrow": "Leicester · Leicestershire", "h1": "Honest advice, fair prices,", "h1_accent": "quality work.",
     "lead": "Since 2005, BPI has been keeping homes across the area warm, safe and comfortable. Our team is Gas Safe registered and fully insured, so you can book with confidence.",
     "img": ("1560883123-04646fef95df", "Metal heating pipework")},
    ["Which? Trusted Trader", "Gas Safe registered", "Established 2005", "Fully insured"],
    ["New boilers", "Boiler servicing", "Boiler repairs", "Central heating", "Powerflushing", "Underfloor heating", "Air source heat pumps", "Air conditioning", "Landlord gas safety certificates", "Unvented cylinders", "Bathrooms", "General plumbing"],
    {"eyebrow": "What we do", "heading": ["Boilers, plumbing", "and heating."],
     "intro": "We are accredited installers for Worcester Bosch, Vaillant and Ideal, and can offer up to 12 years warranty on selected boilers.",
     "items": [
         svc("New boiler installation", "Boiler installations and upgrades, with up to 12 years warranty on selected boilers.", "flame"),
         svc("Servicing & repairs", "Boiler servicing, maintenance and repairs.", "wrench"),
         svc("Central heating", "Full central heating installation and powerflushing.", "house"),
         svc("Heat pumps & underfloor heating", "Air source heat pumps and underfloor heating.", "leaf"),
         svc("Landlord gas safety", "Thorough safety inspections so gas appliances meet legal standards.", "shield"),
         svc("Plumbing & bathrooms", "General plumbing and heating work of every kind, plus bathrooms.", "drop"),
     ]},
    [rev("First time I have used BPI and I found Fran professional, very thorough and nothing was too much trouble. Will definitely be using them again and I highly recommend them.", "Leicestershire"),
     rev("Reliable friendly service as always over many years. Reasonably priced and honest feedback for work done and further work/action required. Would and have highly recommend.", "Leicestershire"),
     rev("Excellent work throughout, including getting over problems encountered. I would trust them with any plumbing problems.", "Leicestershire")],
    [["New boiler", "flame"], ["Boiler service / repair", "wrench"], ["Heating", "house"], ["Heat pump", "leaf"], ["Gas safety certificate", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("BPI"),
     {"q": "Which boilers do you fit?", "a": "We are accredited installers for Worcester Bosch, Vaillant and Ideal, and can offer up to 12 years warranty on selected boilers."},
     {"q": "Are you Gas Safe registered?", "a": "Yes. Our team is Gas Safe registered and fully insured."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 07971 176504 to book your free quote."}],
    "Need a heating engineer in Leicester?",
    ["Leicester", "Leicestershire"],
    [],
    free_quotes=True,
))

# 4. J E C Electrical Ltd (Barnwood, Gloucester) ----------------------------------------
made.append(lead(
    "jec-electrical", "#1B5E20",
    {"name": "JEC Electrical", "short": "JEC", "sub": "Electrical & EV Charging", "logo_icon": "bolt",
     "trade": "Electricians & EV charger installers", "town": "Gloucester", "county": "Gloucestershire",
     "phone": "01452 764333", "phone_tel": "01452764333", "email": "rj@jecelectrical.co.uk",
     "hours": "", "company_line": "J E C Electrical Ltd · Company no. 07180383"},
    {"title": "JEC Electrical – Electricians & EV Charger Installers in Gloucester",
     "description": "Local, trusted electricians based in Gloucestershire since 1995: EV charge point installations, EICRs, inspections and the design, installation and maintenance of electrical services."},
    {"eyebrow": "Gloucester · Gloucestershire", "h1": "EV chargers and electrics,", "h1_accent": "local and trusted.",
     "lead": "Your local, trusted and reliable electricians in Gloucestershire. We specialise in EV charge point installations for home and business, EICRs, and the design, installation and maintenance of electrical services.",
     "img": ("1775259928422-779c18e32007", "Electric car charging at a modern home")},
    ["Which? Trusted Trader", "OZEV approved installer", "Founded in 1995", "Home & business"],
    ["Home EV chargers", "Business EV chargers", "EV grants", "EICRs", "Testing & inspection", "Emergency lighting", "Fire alarms", "Access control", "Security systems", "Data cabling", "Energy surveys", "Maintenance"],
    {"eyebrow": "What we do", "heading": ["EV charging and electrics,", "home and business."],
     "intro": "We are independent, so we can offer the EV charging solution for your car or van that best suits your needs, from free, no-obligation advice right through to installation and aftersales.",
     "items": [
         svc("Home EV chargers", "Domestic EV charge point installation, with grants claimed where applicable.", "car"),
         svc("Business EV chargers", "Commercial EV charge point installation for your business.", "bolt"),
         svc("EICR & testing", "Electrical Installation Condition Reports, periodic inspections and emergency lighting reports.", "search"),
         svc("Electrical installations", "Design, installation and maintenance of electrical services.", "bulb"),
         svc("Fire alarms & security", "Fire alarms, access control, security systems and data cabling.", "shield"),
         svc("Energy surveys", "Finding the parts of your premises that could benefit from energy saving solutions.", "leaf"),
     ]},
    [rev("… Of all four contacted JEC Electrical were my preferred choice. From first contact at their local office to full installation they were friendly , professional and it was clear that nothing was too much trouble for them. … If I have any electrical work in the future they will be my first choice and I would highly recommend them.", "Worcestershire"),
     rev("We had an EV charger installed. From initial contact through to advice about installation, estimating costs and the actual fitting of the charger, they could not have been more helpful. Work was completed on time and with no unexpected costs.", who=PHONE_REV),
     rev("The fitting of a charger was on time, at a competitive cost. The fitter was excellent, clean, tidy, very courteous and did an excellent job.", who=PHONE_REV)],
    [["Home EV charger", "car"], ["Business EV charger", "bolt"], ["EICR / testing", "search"], ["Electrical work", "bulb"], ["Alarms & security", "shield"], ["Something else", "other"]],
    [WHICH_FAQ("JEC Electrical"),
     {"q": "Can you help with EV charger grants?", "a": "Yes. As an OZEV approved installer we can claim grants where applicable, so contact us to find out what is currently available."},
     {"q": "Which areas do you cover?", "a": "Gloucestershire, Worcestershire, Herefordshire, Swindon and the surrounding areas."},
     QUOTE_FAQ("01452 764333")],
    "Need an EV charger or electrician?",
    ["Gloucester", "Gloucestershire", "Worcestershire", "Herefordshire", "Swindon"],
    [],
))

# 5. GT Bathrooms & Boilers Limited (Coalpit Heath, Bristol) ----------------------------
made.append(lead(
    "gt-bathrooms-boilers", "#2F4858",
    {"name": "GT Bathrooms & Boilers", "short": "GT", "sub": "Bathrooms & Boilers", "logo_icon": "drop",
     "trade": "Plumbing, heating & bathrooms", "town": "Coalpit Heath", "county": "Bristol",
     "phone": "01454 527357", "phone_tel": "01454527357", "email": "info@gt-plumbing-heating.co.uk",
     "hours": "", "company_line": "GT Bathrooms & Boilers Limited · Company no. 11730601"},
    {"title": "GT Bathrooms & Boilers – Plumbing, Heating & Bathrooms in Bristol and Bath",
     "description": "Independent plumbing, heating, bathroom and kitchen installation company with showrooms in Coalpit Heath and Bath. Gas Safe registered heating engineers."},
    {"eyebrow": "Coalpit Heath · Bristol & Bath", "h1": "New bathrooms and boilers,", "h1_accent": "designed with you.",
     "lead": "GT Bathrooms and Boilers was founded by Gary Tweedie, who has over 24 years' experience. All our heating engineers are fully qualified and Gas Safe registered.",
     "img": ("1696987007764-7f8b85dd3033", "Bright modern bathroom with a shower")},
    ["Which? Trusted Trader", "Gas Safe registered engineers", "Showrooms in Coalpit Heath & Bath", "Virtual Worlds 3D designs"],
    ["New boilers", "Boiler servicing", "Worcester boilers", "Bathrooms", "Shower rooms", "Kitchens", "Plumbing", "Heating", "Heat pumps", "Air conditioning", "Electrics", "Commercial work"],
    {"eyebrow": "What we do", "heading": ["Bathrooms, kitchens", "and heating."],
     "intro": "We use Virtual Worlds to help our customers visualise their new bathrooms and kitchens before any work starts.",
     "items": [
         svc("Boilers", "New boiler installations and boiler servicing in Bristol and Bath.", "flame"),
         svc("Bathrooms", "Bathroom and shower room renovations, designed in our showrooms.", "drop"),
         svc("Kitchens", "Kitchen installations, designed with Virtual Worlds.", "house"),
         svc("Plumbing & heating", "Plumbing and heating work by Gas Safe registered engineers.", "wrench"),
         svc("Heat pumps & air conditioning", "Heat pump and air conditioning installations.", "leaf"),
         svc("Commercial", "Commercial work across Bristol, Bath and further afield.", "check"),
     ]},
    [rev("As usual the boiler failed on a Friday. Contacted GT office Friday afternoon, Gary arrived Saturday morning and sorted it out straight away. Highly recommended", "Bristol City"),
     rev("… Gary himself came a couple of times to help me decide what was needed, then installed a new boiler and hot water system himself. At the showroom, Adam was very patient and helpful in doing item selection and the CAD design work for renewing my bathroom, shower room and downstairs loo. … I can thoroughly recommend them.", "South Gloucestershire"),
     rev("GT Bathrooms & Boilers recently renovated our shower room. … The whole process, from visiting their showroom to the guys carrying out the installation was completely painless. It was very obvious that everybody we dealt with knew what they were doing and were without exception, easy to deal with.", who=PHONE_REV)],
    [["New boiler", "flame"], ["Boiler service", "wrench"], ["Bathroom", "drop"], ["Kitchen", "house"], ["Heat pump / air con", "leaf"], ["Something else", "other"]],
    [WHICH_FAQ("GT Bathrooms & Boilers"),
     {"q": "Can I visit a showroom?", "a": "Yes. We have two showrooms and offices, one in Coalpit Heath and one in Bath."},
     {"q": "Which areas do you cover?", "a": "Bristol, Emersons Green, Lyde Green, Yate, Thornbury, Wotton-under-Edge, Bath and the surrounding areas."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01454 527357 (Bristol) or 01225 667827 (Bath) for a free boiler quote or bathroom survey."}],
    "Planning a new bathroom or boiler?",
    ["Bristol", "Coalpit Heath", "Emersons Green", "Yate", "Thornbury", "Bath"],
    [],
    free_quotes=True,
))

# 6. Chipping Sodbury Kitchens Limited (CSKB, Horfield, Bristol) ------------------------
made.append(lead(
    "cskb-kitchens-bathrooms", "#5A3E2B",
    {"name": "CSKB", "short": "CSKB", "sub": "Kitchens & Bathrooms", "logo_icon": "house",
     "trade": "Kitchen & bathroom designers", "town": "Bristol", "county": "Bristol",
     "phone": "0117 924 6165", "phone_tel": "01179246165", "email": "admin@cskb.co.uk",
     "hours": "", "company_line": "Chipping Sodbury Kitchens Limited · Company no. 04027289"},
    {"title": "CSKB – Kitchens, Bathrooms & Bedrooms in Bristol",
     "description": "Family run supplier of quality fitted kitchens, bathrooms and bedrooms, designing and installing from our Horfield showroom in Bristol."},
    {"eyebrow": "Horfield showroom · Bristol", "h1": "Kitchens and bathrooms,", "h1_accent": "designed and fitted.",
     "lead": "CSKB is a family run supplier of quality fitted kitchens, bathrooms and bedrooms, with over 20 years' experience designing, managing and installing projects from our Horfield showroom.",
     "img": ("1618069455797-267de9e22126", "White fitted kitchen with a sink")},
    ["Which? Trusted Trader", "TrustMark", "Family run", "Showroom in Horfield"],
    ["Fitted kitchens", "Bathrooms", "En-suites", "Shower rooms", "Cloakrooms", "Bedrooms", "Design", "Installation", "Tiling", "Ashleyann Kitchens", "Burger Kitchens", "Bespoke kitchens"],
    {"eyebrow": "What we do", "heading": ["Your kitchen or bathroom,", "start to finish."],
     "intro": "From the early design stages to supply and installation, our design and installation team have worked with us for many years.",
     "items": [
         svc("Kitchens", "Modern, traditional and bespoke kitchens, with cabinets custom made and fully assembled.", "house"),
         svc("Bathrooms", "From updating an en-suite or cloakroom to a full redesign and refit.", "drop"),
         svc("Bedrooms", "Fitted bedrooms designed and installed by our team.", "board"),
         svc("Design", "Our designers work with your ideas to plan a room that suits you.", "brush"),
         svc("Installation", "Full design and installation service, with our own long-standing team.", "hammer"),
         svc("Visit the showroom", "See kitchens and bathrooms at our showroom at 400 Gloucester Road, Horfield.", "pin"),
     ]},
    [rev("We have now had CSKB complete two bathrooms and on both occasions they did a fantastic job. All their fitters, plumbers and tilers were great craftsmen. Really recommend the company.", "City of Bristol"),
     rev("We are absolutely delighted with our new kitchen. The design is perfect and the quality of the kitchen is fantastic. The team was always helpful, professional and inspirational. We would highly recommend them.", "Gloucestershire"),
     rev("From ideas to execution CSKB provides a highly professional service. We now have a beautiful en-suite bathroom and at the same time had our hall floor and cloakroom tiled. Amazing work, great trades people all delivering the best for Lee who kept us informed throughout", "North Somerset")],
    [["Kitchen", "house"], ["Bathroom", "drop"], ["En-suite / shower room", "sparkle"], ["Bedroom", "board"], ["Tiling", "brush"], ["Something else", "other"]],
    [WHICH_FAQ("CSKB"),
     {"q": "Where is your showroom?", "a": "Our showroom is at 400 Gloucester Road, Horfield, Bristol BS7 8TR."},
     {"q": "Which kitchen brands do you sell?", "a": "Brands include Ashleyann Kitchens, made by a family run company in Wick, Scotland, and Burger Kitchens from Germany."},
     QUOTE_FAQ("0117 924 6165")],
    "Planning a new kitchen or bathroom?",
    ["Bristol", "Horfield", "the South West"],
    [],
))

# 7. Go Green Heating Ltd (formerly Go Green Gas Services Ltd, Melton Mowbray) -----------
made.append(lead(
    "go-green-heating", "#2E7D32",
    {"name": "Go Green Heating", "short": "Go Green", "sub": "Boilers, Gas & Plumbing", "logo_icon": "leaf",
     "trade": "Boiler engineers & plumbers", "town": "Melton Mowbray", "county": "Leicestershire",
     "phone": "01664 310719", "phone_tel": "01664310719", "email": "gogreengasservices@gmail.com",
     "hours": "Mon–Fri 8am–6pm", "company_line": "Go Green Heating Ltd · Company no. 13017441"},
    {"title": "Go Green Heating – Boiler Engineers in Melton Mowbray & Leicester",
     "description": "Gas Safe and LPG registered boiler engineers and plumbers in Melton Mowbray, serving Leicester, Grantham, Oakham and the surrounding areas."},
    {"eyebrow": "Melton Mowbray · Leicestershire", "h1": "Boilers, gas and plumbing,", "h1_accent": "fast and reliable.",
     "lead": "Our Gas Safe registered and LPG engineers specialise in boiler installations, air source heat pumps and plumbing, for homes and businesses around Melton Mowbray and Leicester.",
     "img": ("1578697413954-043f88933241", "Heating pipes connected to a wall")},
    ["Which? Trusted Trader", "Gas Safe & LPG registered", "BAXI accredited installer", "24/7 emergency call-outs"],
    ["Boiler installation", "Boiler servicing", "Boiler repair", "Gas safety checks", "Gas safety inspections", "LPG", "Air source heat pumps", "Underfloor heating", "Radiators", "Power flushing", "Emergency plumbing", "Gas fires"],
    {"eyebrow": "What we do", "heading": ["Boilers and plumbing,", "homes and businesses."],
     "intro": "Expert, comprehensive boiler and plumbing services for homes and businesses, with an emergency call-out service available.",
     "items": [
         svc("Boiler installation", "Expert boiler installations and replacements for efficient, reliable heating.", "flame"),
         svc("Boiler repairs & servicing", "Reliable boiler repairs and servicing to keep your heating running smoothly.", "wrench"),
         svc("Air source heat pumps", "Air source heat pump installation.", "leaf"),
         svc("Gas safety checks", "Gas safety testing and inspection.", "shield"),
         svc("Plumbing", "Burst pipes and comprehensive plumbing services.", "drop"),
         svc("Emergency calls", "Available 24/7 for urgent issues.", "clock"),
     ]},
    [rev("Steven was highly recommended to us and he certainly didn't disappoint. Steven is very polite and his communication before and while carrying out his work is excellent. He supplied and fitted a new boiler and pump to a very high standard and left the area spotless afterwards. … Will definitely be using Steve again and have no hesitation in recommending him", "Leicestershire"),
     rev("Yearly boiler service completed. Super easy as always especially given he knows the system so well after fitting a whole new system for me a few years ago. As always super friendly, explains anything I need and also gives advice on any other issues or projects I might have coming up!", who=PHONE_REV),
     rev("… Recently, I needed an urgent visit due to a carpenter drilling into my copper pipe. Steven arrived within an hour of calling him and repaired the pipe quickly and cheaply. I strongly recommend Go Green.", who=PHONE_REV)],
    [["New boiler", "flame"], ["Boiler service / repair", "wrench"], ["Heat pump", "leaf"], ["Gas safety check", "shield"], ["Plumbing", "drop"], ["Something else", "other"]],
    [WHICH_FAQ("Go Green"),
     {"q": "Do you work with LPG?", "a": "Yes. We are Gas Safe and LPG registered, and a BAXI accredited installer."},
     {"q": "Do you offer emergency call-outs?", "a": "Yes. We are available 24/7 for emergencies. Our office hours are Monday to Friday, 8am to 6pm."},
     {"q": "How do I get a quote?", "a": "Use the quote form on this page or call 01664 310719 for a free quote."}],
    "Need a boiler engineer near Melton Mowbray?",
    ["Melton Mowbray", "Leicester", "Grantham", "Oakham", "Leicestershire"],
    [],
    free_quotes=True,
))

# 8. GR8 Construction & Carpentry Ltd (Yateley, Hampshire) -------------------------------
made.append(lead(
    "gr8-construction", "#8C5A2B",
    {"name": "GR8 Construction & Carpentry", "short": "GR8", "sub": "Construction & Carpentry", "logo_icon": "hammer",
     "trade": "Builders & carpenters", "town": "Yateley", "county": "Hampshire",
     "phone": "07717 746166", "phone_tel": "07717746166", "email": "g8eth@hotmail.co.uk",
     "hours": "", "company_line": "GR8 Construction & Carpentry Ltd · Company no. 09378247"},
    {"title": "GR8 Construction & Carpentry – Builders in Yateley",
     "description": "Family-run construction company in Yateley providing building services to domestic customers across Hampshire, Surrey and Berkshire."},
    {"eyebrow": "Yateley · Hampshire, Surrey & Berkshire", "h1": "Building and carpentry,", "h1_accent": "done with care.",
     "lead": "We're an experienced, family-run construction company providing an array of building services to domestic customers in Yateley and the surrounding areas of Hampshire, Surrey and Berkshire.",
     "img": ("1645651964715-d200ce0939cc", "Hammer and drill on a wooden workbench")},
    ["Which? Trusted Trader", "Family run", "50+ years' experience between us", "Domestic building"],
    ["Garage conversions", "Extensions", "Loft conversions", "Home renovations", "Kitchen installations", "Home refurbishments", "Carpentry", "Plastering", "Bathrooms", "Bespoke gates", "Utility rooms", "Building services"],
    {"eyebrow": "What we do", "heading": ["Building work,", "start to finish."],
     "intro": "We cover all aspects of domestic construction, and with over 50 years of experience between us, we have a lot of knowledge of our craft.",
     "items": [
         svc("Garage conversions", "Turn your garage into extra living space, a utility area or a hallway extension.", "house"),
         svc("Extensions & lofts", "Extensions and loft conversions for more room at home.", "roof"),
         svc("Home renovations", "Renovations and refurbishments, from one room to the whole house.", "hammer"),
         svc("Kitchens", "Kitchen installations and refurbishments.", "board"),
         svc("Bathrooms", "Bathroom design and refurbishment.", "drop"),
         svc("Carpentry & joinery", "Carpentry and joinery, including bespoke gates.", "wrench"),
     ]},
    [rev("We are very happy to recommend Geoff at GR8 as he did a fantastic job with our Garage conversion and extended Hallway. Geoff is multi-skilled, clear in communication, and managed all elements of the project well. … I have no doubt that we would use GR8 for future projects. Thanks.", "Berkshire"),
     rev("Geoff and his team added a utility area inside our garage. They did a fantastic job. Right from the start Geoff was incredibly helpful. … I would definitely recommend him and his team.", "Hampshire"),
     rev("Fantastic all round. Open and honest, delivered everything as stated plus more. Timekeeping excellent, tidy, kept us involved in decisions and offered advice when needed. Happy to recommend - we couldn’t be happier", "Bracknell Forest")],
    [["Garage conversion", "house"], ["Extension / loft", "roof"], ["Renovation", "hammer"], ["Kitchen", "board"], ["Carpentry", "wrench"], ["Something else", "other"]],
    [WHICH_FAQ("GR8 Construction & Carpentry"),
     {"q": "Which areas do you cover?", "a": "Yateley and further afield around Hampshire, Surrey and Berkshire."},
     {"q": "Are you family run?", "a": "Yes. We're a family-run business that always seeks to truly understand the demands of our customers, so that we can deliver them the best possible results."},
     QUOTE_FAQ("07717 746166")],
    "Planning building work?",
    ["Yateley", "Camberley", "Hampshire", "Surrey", "Berkshire"],
    [],
))

print("\n".join(made))
