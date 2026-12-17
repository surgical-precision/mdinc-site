# Generates the static MD Inc. website. Edit PRODUCTS or EMAIL here, then run:
#   python3 tools/build.py .   (from the repository root)
# The output is plain HTML that needs no build step to host.
import sys, pathlib, html

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
EMAIL = "contact@mdinc.icu"

NAV = [("index.html", "Home"), ("iv-therapy.html", "IV Therapy"), ("store.html", "Store"),
       ("corporate.html", "Corporate"), ("technology.html", "Technology"), ("about.html", "About"),
       ("faq.html", "FAQ"), ("contact.html", "Book now")]

# (slug, name, price in CAD, short description)
PRODUCTS = [
    ("essential-hydration", "Essential Hydration", "149", "Clinically assessed IV fluid administration for appropriate patients."),
    ("recovery-infusion", "Recovery Infusion", "199", "Hydration and clinically appropriate electrolyte replacement."),
    ("multivitamin-infusion", "Multivitamin Infusion", "219", "Vitamin supplementation where clinically appropriate."),
    ("myers-cocktail", "Myers' Cocktail", "229", "A multinutrient infusion, subject to approved formulation and clinical eligibility."),
    ("premium-infusion", "Premium Infusion", "299", "Individualized infusion treatment following clinical assessment."),
]

PRICE_TODO = ''

SVG = '''<svg viewBox="0 0 320 360" role="img" aria-label="Illustration of an IV drip bag">
<rect x="150" y="0" width="20" height="26" rx="4" fill="#8fd3d7"/>
<path d="M90 26h140a16 16 0 0 1 16 16v130a60 60 0 0 1-60 60h-52a60 60 0 0 1-60-60V42a16 16 0 0 1 16-16z" fill="#E9F5F6" stroke="#8fd3d7" stroke-width="4"/>
<path d="M78 110h164v62a60 60 0 0 1-60 60h-44a60 60 0 0 1-60-60z" fill="#007F86"/>
<text x="160" y="80" text-anchor="middle" font-family="Lato,Verdana,sans-serif" font-weight="900" font-size="28" fill="#0B192C">MD Inc.</text>
<path d="M150 232h20v30h-20z" fill="#E9F5F6"/>
<rect x="146" y="262" width="28" height="44" rx="6" fill="#E9F5F6" stroke="#8fd3d7" stroke-width="3"/>
<circle class="drip" cx="160" cy="276" r="6" fill="#007F86"/>
<path d="M160 306c0 30-40 26-60 54" fill="none" stroke="#8fd3d7" stroke-width="5" stroke-linecap="round"/>
</svg>'''


def page(fname, title, desc, body):
    links = []
    for h, t in NAV:
        attrs = ' aria-current="page"' if h == fname else ""
        if h == "contact.html":
            attrs += ' class="cta"'
        links.append(f'<a href="{h}"{attrs}>{t}</a>')
    doc = f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="claude:search" content="Draft rebuild of a Toronto mobile IV therapy and healthcare company's website, page: {html.escape(title)}. Navy and medical-teal design with a treatment store, FAQ and a booking request form. Also called a business site or clinic site.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@700;900&family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap"><a class="logo" href="index.html"><img src="images/md-inc-logo.png" alt="MD Inc. home" width="300" height="214"></a><nav aria-label="Main">{"".join(links)}</nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<div><span class="flogo"><img src="images/md-inc-logo.png" alt="MD Inc." width="300" height="214"></span><br><strong>Melius Dissident (MD) Inc.</strong><br>Healthcare. Innovation. Accessibility.<br>Toronto, Ontario, Canada</div>
<div><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="contact.html">Request an appointment</a><br><a href="faq.html">Questions</a></div>
<div>Our services are not for medical emergencies. If you have an emergency, call 911 or go to the nearest emergency department.<br>&copy; <span id="year">2026</span> Melius Dissident (MD) Inc.</div>
</div></footer>
<script src="js/main.js"></script>
</body>
</html>
'''
    (out / fname).write_text(doc)


def product_cards(with_button=True):
    cards = []
    for slug, name, price, desc in PRODUCTS:
        btn = f'<a class="btn small" href="contact.html?service={slug}">Request this</a>' if with_button else ""
        cards.append(f'<div class="card product" id="{slug}"><div class="label">IV treatment</div><h3>{name}</h3><p>{desc}</p><div class="price">C${price} <small>CAD</small></div>{btn}</div>')
    return "".join(cards)


HOW = '''<ol class="steps">
<li><h3>Select a service</h3>Explore our available treatments and request an appointment.</li>
<li><h3>Complete your assessment</h3>A qualified healthcare professional reviews your medical history and determines whether treatment is right for you.</li>
<li><h3>Receive your treatment</h3>An authorized healthcare professional gives your treatment at your home or another approved location.</li>
<li><h3>Follow-up care</h3>You receive aftercare instructions and any follow-up recommendations.</li>
</ol>'''

page("index.html", "MD Inc. | Mobile IV therapy in Toronto",
     "Melius Dissident (MD) Inc. brings clinically assessed IV infusion therapy to your home in Toronto.", f'''
<section class="hero"><div class="wrap">
<div><div class="kicker">Healthcare. Innovation. Accessibility.</div>
<h1>Bringing healthcare to you</h1>
<p>Melius Dissident (MD) Inc. is a Toronto healthcare company that makes medical services easier to reach through mobile healthcare, IV infusion therapy and new medical technology.</p>
<p>We combine clinical expertise, personal care and convenience to deliver care outside traditional clinics.</p>
<a class="btn" href="contact.html">Book an appointment</a><a class="btn ghost" href="iv-therapy.html">Explore our services</a>
</div>{SVG}</div></section>
<section class="band"><div class="wrap">
<h2>Healthcare at your convenience</h2>
<p class="lead">Receive clinically appropriate infusion therapy in the comfort of your home anywhere in Toronto, from qualified healthcare professionals.</p>
<ul class="checks"><li>Mobile IV infusion therapy</li><li>Personal clinical assessment before every treatment</li><li>Professional healthcare services</li><li>Convenient appointment scheduling</li></ul>
</div></section>
<section class="band alt"><div class="wrap"><h2>How it works</h2>{HOW}</div></section>
<section class="band"><div class="wrap">
<h2>Treatments</h2>
<p class="lead">Every treatment depends on your clinical assessment. Your healthcare professional may recommend a different option, or none.</p>
<div class="grid">{product_cards(False)}</div>
<p style="margin-top:20px"><a class="btn" href="store.html">See prices and book</a></p>
</div></section>
<section class="band alt"><div class="wrap">
<h2>The future of healthcare</h2>
<p class="lead">MD Inc. is exploring where medicine, artificial intelligence and technology meet, to make healthcare and medical education easier to reach.</p>
<a class="btn" href="technology.html">See what we're developing</a>
</div></section>
<section class="band"><div class="wrap">
<h2>Partner with us</h2>
<p class="lead">We welcome collaboration with healthcare professionals, businesses, institutions and technology partners.</p>
<a class="btn" href="contact.html?service=partnership">Contact us</a>
</div></section>''')

page("iv-therapy.html", "IV Therapy | MD Inc.",
     "How MD Inc.'s mobile IV infusion therapy works in Toronto, from assessment to follow-up.", f'''
<section class="band"><div class="wrap">
<h1>Mobile IV therapy</h1>
<p class="lead">IV (intravenous) therapy delivers fluids, and where appropriate vitamins or electrolytes, directly into a vein through a small catheter. We bring it to your home or another approved location in Toronto.</p>
<ul class="checks">
<li>A clinical assessment and your consent before any treatment</li>
<li>Treatments follow physician-authorized protocols</li>
<li>Given by licensed nurses and nurse practitioners</li>
<li>Aftercare instructions once your treatment is done</li>
</ul>
</div></section>
<section class="band alt"><div class="wrap"><h2>How it works</h2>{HOW}</div></section>
<section class="band"><div class="wrap">
<h2>Is IV therapy right for me?</h2>
<p>IV therapy isn't suitable for everyone. Your healthcare professional reviews your history, medicines and allergies first, and may decline or change a treatment if it isn't safe for you. Evidence for many elective wellness infusions is limited, so we don't promise specific health results.</p>
<p><a class="btn" href="store.html">See treatments</a> <a href="faq.html">Read common questions</a></p>
</div></section>''')

page("store.html", "Store | MD Inc.", "MD Inc. IV treatments and prices in Toronto. Request a booking online.", f'''
<section class="band"><div class="wrap">
<h1>Store</h1>
<p class="lead">Choose a treatment and send a booking request. There's no online checkout yet: we confirm your appointment and payment by email, and your healthcare professional confirms the treatment is right for you before it starts.</p>
<div class="grid">{product_cards()}</div>{PRICE_TODO}
<p class="note">Prices are in Canadian dollars. Every treatment is subject to clinical assessment and eligibility. Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>''')

page("corporate.html", "Corporate and partnerships | MD Inc.",
     "IV therapy days for workplaces, studios and partner organizations in Toronto.", '''
<section class="band"><div class="wrap">
<h1>Corporate services and partnerships</h1>
<p class="lead">Workplaces, gyms, studios and wellness businesses can offer IV therapy without hiring clinical staff. We handle the healthcare professionals, scheduling and medical supplies.</p>
<div class="grid">
<div class="card"><h3>Pop-up days</h3><p>A one-off or regular IV day at your office or studio.</p></div>
<div class="card"><h3>Recurring schedule</h3><p>A fixed slot your staff or members can book into.</p></div>
<div class="card"><h3>Co-branded offers</h3><p>IV therapy built into your own memberships or events.</p></div>
</div>
<p style="margin-top:24px"><a class="btn" href="contact.html?service=corporate">Ask about corporate services</a></p>
<p class="note">Every participant has their own clinical assessment and consent before treatment.</p>
</div></section>
<section class="band alt"><div class="wrap">
<h2>Investors and business partners</h2>
<p class="lead">We're open to conversations with investors, healthcare institutions and technology partners interested in our healthcare and technology work.</p>
<a class="btn" href="contact.html?service=partnership">Start a conversation</a>
</div></section>''')

DIVS = [
    ("MD Healthcare", True, "Mobile IV therapy, home healthcare and clinical services."),
    ("MD Health AI", False, "AI-supported patient intake, symptom structuring, risk assessment, clinical handoff and documentation."),
    ("MD Medical Education", False, "Interactive 3D anatomy with integrated USMLE-style learning in pathology, pathophysiology, microbiology and pharmacology."),
    ("MD Medical Pods", False, "Technology-enabled healthcare access points in places like airports, malls and universities."),
    ("Medical Minute", False, "Short medical education videos and patient education content."),
]
divcards = "".join(
    f'<div class="card"><span class="badge{" live" if live else ""}">{"Established" if live else "In development"}</span><h3>{n}</h3><p>{d}</p></div>'
    for n, live, d in DIVS)
page("technology.html", "Technology | MD Inc.", "MD Inc.'s healthcare technology and medical education initiatives.", f'''
<section class="band"><div class="wrap">
<h1>Technology and innovation</h1>
<p class="lead">Alongside our healthcare services, MD Inc. is developing ideas that use technology to connect patients and healthcare providers, and to improve medical education.</p>
<div class="grid">{divcards}</div>
<p class="note" style="margin-top:20px">Projects marked "In development" are research and development initiatives. They are not available as products or services. Any AI tool we build will support, not replace, qualified clinical oversight.</p>
<p><a class="btn" href="contact.html?service=partnership">Partner or invest with us</a></p>
</div></section>''')

page("about.html", "About | MD Inc.", "About Melius Dissident (MD) Inc., a Toronto healthcare and medical technology company founded in 2022.", '''
<section class="band"><div class="wrap">
<h1>About MD Inc.</h1>
<p class="lead">Melius Dissident (MD) Inc. was founded in Toronto in November 2022 to improve access to healthcare through mobile, patient-centred medical services.</p>
<p>Our core service is IV infusion therapy delivered outside traditional healthcare settings, including in patients' homes. We manage clinical documentation, scheduling, medical supplies and logistics so care can come to the patient.</p>
<div class="grid">
<div class="card"><h3>Our mission</h3><p>To make healthcare more accessible, convenient and personalized by combining qualified healthcare professionals, medical innovation and technology.</p></div>
<div class="card"><h3>Our vision</h3><p>To transform how people access healthcare by bringing medical services directly to patients, and by developing technology that bridges the gap between patients and healthcare providers.</p></div>
</div>
</div></section>
<section class="band alt"><div class="wrap">
<h2>Leadership</h2>
<div class="card"><h3>Simratpal Chohan, MD</h3><p>Founder &amp; Chief Medical Officer</p></div>
</div></section>''')

FAQ = [
    ("What is IV therapy?", "IV (intravenous) therapy delivers fluids, and where appropriate vitamins or electrolytes, directly into a vein through a small catheter placed in your arm."),
    ("Who gives the treatment?", "Treatments are given by licensed nurses and nurse practitioners following physician-authorized protocols."),
    ("Is IV therapy safe?", "For suitable people, IV therapy is generally well tolerated, but it carries risks such as bruising, soreness or swelling at the needle site, vein irritation and, rarely, infection or allergic reaction. That's why every treatment starts with a clinical assessment."),
    ("How long does a treatment take?", "It depends on the treatment. We'll give you the expected time when we confirm your booking."),
    ("Do I need a prescription?", "You don't need to bring one. Every treatment is authorized under our clinical protocols after your assessment."),
    ("Can I have treatment at home?", "Yes, anywhere in Toronto, as long as your assessment shows treatment is suitable for you."),
    ("What's in each infusion?", "Each treatment uses a formulation approved by our clinical team. We'll tell you exactly what's in yours before your appointment."),
    ("Can I customize my infusion?", "Sometimes. Any change has to be approved by our clinical team as safe for you."),
    ("Is it covered by insurance?", "Elective IV therapy is generally not covered by OHIP. Some private plans may differ, so check with your insurer."),
    ("What areas do you serve?", "Toronto, Ontario."),
    ("Can I book for more than one person?", 'Yes. For groups, workplaces or events, see <a href="corporate.html">corporate services</a> or contact us. Each person has their own assessment.'),
    ("What's your cancellation policy?", "Please contact us as early as you can if you need to cancel or reschedule."),
    ("What side effects are possible?", "Most people have none. Some notice bruising or soreness at the needle site, a cool feeling in the arm, or a brief taste in the mouth. Tell your healthcare professional straight away if you feel unwell during or after treatment."),
    ("Who shouldn't have IV therapy?", "It may not be suitable if you have heart, kidney or liver disease, are pregnant or breastfeeding, have allergies to any ingredient, or take certain medicines. Your assessment covers this, so share your full history."),
]
faq_html = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
page("faq.html", "FAQ | MD Inc.", "Answers to common questions about MD Inc.'s mobile IV therapy in Toronto.", f'''
<section class="band"><div class="wrap">
<h1>Frequently asked questions</h1>
{faq_html}
<p style="margin-top:24px">Still have a question? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>''')

opts = "".join(f'<option value="{s}">{n}</option>' for s, n, *_ in PRODUCTS)
page("contact.html", "Book now | MD Inc.", "Request an IV therapy appointment in Toronto, or contact MD Inc. about partnerships.", f'''
<section class="band"><div class="wrap">
<h1>Request an appointment</h1>
<p class="lead">Send us your details and we'll reply by email to confirm. You can also email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<form id="booking-form" novalidate>
<label>Full name<input id="name" name="name" required autocomplete="name"></label>
<label>Email<input id="email" name="email" type="email" required autocomplete="email"></label>
<label>Phone (optional)<input id="phone" name="phone" type="tel" autocomplete="tel"></label>
<label>What are you interested in?<select id="service" name="service">{opts}<option value="corporate">Corporate or group services</option><option value="partnership">Partnership or investment</option><option value="not-sure">Not sure yet</option></select></label>
<label>Neighbourhood in Toronto<input id="location" name="location" autocomplete="address-level2"></label>
<label>Preferred date<input id="date" name="date" type="date"></label>
<label>Anything else we should know?<textarea id="message" name="message" rows="4"></textarea></label>
<label class="hp" aria-hidden="true">Leave this empty<input id="website" name="website" tabindex="-1" autocomplete="off"></label>
<button class="btn" type="submit">Send request</button>
<p id="form-status" role="status"></p>
</form>
<p class="note">Please don't include medical history in this form. Your healthcare professional will go through it privately during your assessment.</p>
</div></section>''')

page("404.html", "Page not found | MD Inc.", "This page could not be found.", '''
<section class="band"><div class="wrap">
<h1>Page not found</h1>
<p class="lead">The page you're looking for isn't here. It may have moved when our website was rebuilt.</p>
<a class="btn" href="index.html">Go to the home page</a>
</div></section>''')

print("written", sorted(p.name for p in out.glob("*.html")))
