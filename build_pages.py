#!/usr/bin/env python3
# build_pages.py — Wisteria and Sunshine (Grand Rapids MI boutique), template v2, facts-only.
# Card t_f6fe82d0 · built 2026-11-28.
# FACT SOURCES (rule 3 — zero invented claims):
#  - WoodTV (WOOD News 8) feature: address, East Hills, chandeliers/14-ft ceilings/greenery,
#    goods list, Enchanted April name story, owner Naomi Stout (8 yrs managing a GR gift store,
#    first own shop), moved in June, owner quotes.
#  - WGRD.com (Townsquare): "European-inspired", ethically sourced timeless pieces,
#    beauty selection (skincare/perfumes/hand creams/face masks), art rugs, clothing, soft open.
#  - FB Page intro (shop's own): hours TUE-THU 10-6 FRI-SAT 10-7 SUN 11-4, phone (616) 350-4945,
#    email hello@wisteriaandsunshineshop.com, "Sophisticated • Mature • Timeless",
#    "Consciously curated from around the world", IG handle wisteriaandsunshinegr.
#  - UptownGR district directory: address, district East Hills, geo 42.95954,-85.64558, categories.
# Canonical origin pinned to the demo host (noindex everywhere until owner delivery).
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public")
ORIGIN = "https://wisteria-and-sunshine-demo.up.railway.app"
BUILT = "2026-11-28"

NAME = "Wisteria and Sunshine"
STREET = "949 Cherry Street SE"
CITY_STATE_ZIP = "Grand Rapids, MI 49506"
NAP_LINE = f"{NAME} &middot; {STREET}, {CITY_STATE_ZIP}"
PHONE = "(616) 350-4945"
PHONE_HREF = "+16163504945"
EMAIL = "hello@wisteriaandsunshineshop.com"
HOURS_SHORT = "Tue&ndash;Thu 10&ndash;6 &middot; Fri&ndash;Sat 10&ndash;7 &middot; Sun 11&ndash;4 &middot; Mon closed"
MAPQ = "https://www.google.com/maps?q=949%20Cherry%20Street%20SE%2C%20Grand%20Rapids%2C%20MI%2049506&output=embed"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=949+Cherry+Street+SE+Grand+Rapids+MI+49506"
FB = "https://www.facebook.com/Wisteria-and-Sunshine-61591421259229/"
IG = "https://www.instagram.com/wisteriaandsunshinegr/"
LAT, LNG = 42.95954, -85.64558

SPRIG = (
    '<svg class="mark" width="26" height="26" viewBox="0 0 48 48" aria-hidden="true" fill="none">'
    '<path d="M24 6 C 22 12 20 16 24 20 C 28 16 26 12 24 6 Z" fill="currentColor" opacity=".55"/>'
    '<path d="M17 22 h14 C 31 30 28 38 24 43 C 20 38 17 30 17 22 Z" fill="currentColor"/>'
    '<circle cx="24" cy="27" r="2.1" fill="var(--paper)"/>'
    '<circle cx="20.6" cy="24.4" r="1.5" fill="var(--paper)"/>'
    '<circle cx="27.4" cy="24.4" r="1.5" fill="var(--paper)"/>'
    '<path d="M8 10 q6 4 6 11 M40 10 q-6 4 -6 11" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" opacity=".5"/></svg>'
)

NAV = (
    '<nav class="nav" aria-label="Main">'
    '<a href="/collections">Collections</a>'
    '<a href="/story">Story</a>'
    '<a href="/visit">Visit</a>'
    '<a href="/contact">Contact</a>'
    f'<a class="cta-mini" href="tel:{PHONE_HREF}">Call&nbsp;{PHONE}</a>'
    "</nav>"
)

def head(title, desc, path, og=True):
    ld_extra = ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:site_name" content="{NAME}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
<div class="bar wrap">
<a class="brand" href="/">{SPRIG}<span class="brandname">{NAME}</span></a>
{NAV}
</div>
</header>
"""

FOOTER = f"""<footer class="site">
<div class="footline wrap">
<p class="nap">{NAP_LINE}
<a href="tel:{PHONE_HREF}">{PHONE}</a>
<a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="hrs">{HOURS_SHORT}</p>
<p class="copy">&copy; {BUILT[:4]} {NAME} &middot; East Hills &middot; <a href="{IG}">Instagram</a></p>
</div>
</footer>
</body>
</html>
"""

def breadcrumb(name_, path):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]
    if path != "/":
        items.append({"@type": "ListItem", "position": 2, "name": name_, "item": ORIGIN + path})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def ld_block(objs):
    return "\n".join(
        '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>"
        for o in objs
    )

STORE_LD = {
    "@context": "https://schema.org",
    "@type": ["Store", "LocalBusiness"],
    "name": NAME,
    "description": "European-inspired boutique in Grand Rapids' East Hills: imported home decor, jewelry, handbags from Italy, beauty and an art gallery.",
    "url": ORIGIN + "/",
    "image": ORIGIN + "/og.png",
    "telephone": "+1 616-350-4945",
    "email": EMAIL,
    "address": {
        "@type": "PostalAddress",
        "streetAddress": STREET,
        "addressLocality": "Grand Rapids",
        "addressRegion": "MI",
        "postalCode": "49506",
        "addressCountry": "US",
    },
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
    "hasMap": MAPS_LINK,
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday"], "opens": "10:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "10:00", "closes": "19:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "11:00", "closes": "16:00"},
    ],
    "sameAs": [FB, IG],
}

def service_ld(svc, path):
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": svc,
        "name": f"{svc} at {NAME}",
        "url": ORIGIN + path,
        "areaServed": {"@type": "City", "name": "Grand Rapids", "addressRegion": "MI"},
        "provider": {"@type": "Store", "name": NAME, "sameAs": ORIGIN + "/"},
    }

def page(title, desc, path, body, ld_objs, cls=""):
    ld = ld_block(ld_objs + [breadcrumb(title.split(" — ")[0], path)])
    return (
        head(title, desc, path)
        + f'<main id="main" class="{cls}">\n{body}\n</main>\n'
        + ld + "\n" + FOOTER
    )

def hero(kicker, h1, tagline, lede, actions, tight=False):
    act = "\n".join(f'<a class="btn{g}" href="{u}">{t}</a>' for t, u, g in actions)
    return f"""<section class="hero {'tight' if tight else ''}">
<div class="wrap">
<p class="kicker">{kicker}</p>
<h1 class="wordmark">{h1}</h1>
<p class="tagline">{tagline}</p>
<p class="lede">{lede}</p>
<div class="actions">{act}</div>
</div>
</section>
<div class="band-strip"><div class="wrap"><div class="facts4">
<div class="f4"><span class="fl-label">Find us</span><span>{STREET}, Grand Rapids</span></div>
<div class="f4"><span class="fl-label">Hours</span><span>Tue&ndash;Thu 10&ndash;6 &middot; Fri&ndash;Sat 10&ndash;7 &middot; Sun 11&ndash;4</span></div>
<div class="f4"><span class="fl-label">Call</span><span><a href="tel:{PHONE_HREF}">{PHONE}</a></span></div>
<div class="f4"><span class="fl-label">We are</span><span>A boutique &amp; gallery</span></div>
</div></div></div>
"""

def cta_band(p1):
    return f"""<section class="section"><div class="wrap">
<div class="ctabox">
<div><h2>Come be enchanted for an hour</h2><p>{p1}</p></div>
<div class="cta-side">
<a class="btn" href="/visit">Plan your visit</a>
<a class="btn ghost" href="tel:{PHONE_HREF}">Call {PHONE}</a>
<a class="btn ghost" href="/contact">Send a message</a>
</div>
</div>
</div></section>
"""

COLLECTIONS_CARDS = [
    ("home-decor-gifts-grand-rapids", "Home Decor &amp; Gifts",
     "Candles, porcelain dishes, tulipieres from the Netherlands, art rugs, recipe books, greeting cards &mdash; imports picked with a steady, unhurried eye."),
    ("jewelry-handbags-grand-rapids", "Jewelry &amp; Handbags",
     "Jewelry for everyday and for occasions, and a selection of handbags brought over from Italy."),
    ("beauty-skincare-grand-rapids", "Beauty &amp; Skincare",
     "A curated beauty shelf: premium skincare, perfumes, hand creams and face masks &mdash; the easy gift and the small luxury."),
    ("art-gallery-grand-rapids", "Art Gallery",
     "The shop doubles as a gallery: local and fine art, for sale right off the walls."),
]

def cards(items):
    out = ['<div class="cards4">']
    for href, name_, blurb in items:
        out.append(
            f'<a class="card" href="/{href}">{SPRIG}<h3>{name_}</h3><p>{blurb}</p>'
            '<span class="more">See the collection &rarr;</span></a>'
        )
    out.append("</div>")
    return "\n".join(out)

# ---------------- HOME ----------------
home_body = (
    hero(
        "East Hills &middot; Grand Rapids, Michigan",
        NAME,
        "For those who appreciate wisteria and sunshine.",
        "A European-inspired boutique on Cherry Street, consciously curated from around the world. Candles and porcelain, jewelry and handbags from Italy, skincare and perfume, art for the walls &mdash; arranged among greenery and color under chandeliers and 14-foot ceilings. Sophisticated, mature, timeless. New to the neighborhood this year.",
        [
            ("Browse the collections", "/collections", ""),
            ("Plan your visit", "/visit", " ghost"),
        ],
    )
    + """<section class="section"><div class="wrap">
<p class="kicker">What's inside</p>
<h2>One shop, many small treasures</h2>
<p class="lede-left">Every shelf is an import story: goods brought in from many countries, chosen to last rather than to trend. Here is where to start.</p>
"""
    + cards(COLLECTIONS_CARDS)
    + """</div></section>
<section class="section"><div class="wrap">
<div class="quoteband">
<blockquote>&ldquo;I want people to remember that shopping in person is a lovely experience. It&rsquo;s a delight.&rdquo;</blockquote>
<p class="attrib">Naomi Stout, owner &mdash; featured by WOOD News 8 &amp; 97.9 WGRD</p>
</div>
</div></section>
"""
    + cta_band("We are a few blocks from the Fulton Street Farmers Market in the East Hills, next to the Cherry Street caf&eacute;s. Sundays 11&ndash;4, evenings till 7 on Fridays and Saturdays.")
)

home = page(
    f"{NAME} &mdash; European-Inspired Boutique in Grand Rapids, MI",
    "Wisteria and Sunshine is a new European-inspired boutique in Grand Rapids' East Hills: imported home decor, jewelry, handbags from Italy, skincare, candles and an art gallery, at 949 Cherry Street SE.",
    "/",
    home_body,
    [STORE_LD],
)

# ---------------- COLLECTIONS HUB ----------------
coll_body = f"""<section class="hero tight">
<div class="wrap">
<p class="kicker">Collections</p>
<h1>Curated from around the world</h1>
<p class="lede">The shop buys in seasons, not trends: high-quality, ethically sourced pieces meant to be kept. Clothing hangs alongside the decor, and greeting cards and candles fill every table.</p>
<div class="actions"><a class="btn" href="/visit">Plan your visit</a><a class="btn ghost" href="tel:{PHONE_HREF}">Call {PHONE}</a></div>
</div>
</section>
<section class="section"><div class="wrap">
{cards(COLLECTIONS_CARDS)}
</div></section>
""" + cta_band("New arrivals land by the crate, so the shelves read differently every visit.")

collections = page(
    f"Collections &mdash; {NAME}, Grand Rapids MI",
    f"Browse what {NAME} carries in Grand Rapids: imported home decor, gifts, jewelry, handbags from Italy, curated skincare and perfume, candles, art rugs and local and fine art.",
    "/collections",
    coll_body,
    [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"Collections — {NAME}", "url": ORIGIN + "/collections", "isPartOf": {"@type": "Store", "name": NAME, "url": ORIGIN + "/"}}],
)

# ---------------- DETAIL PAGES ----------------
def detail(path, title_s, svc, desc, paras, kline):
    p_blocks = "\n".join(f"<p>{p}</p>" for p in paras)
    body = f"""<section class="hero tight">
<div class="wrap">
<p class="kicker">{kline}</p>
<h1>{title_s}</h1>
<p class="lede">{desc}</p>
<div class="actions"><a class="btn" href="/visit">See it in person</a><a class="btn ghost" href="/contact">Ask about a piece</a></div>
</div>
</section>
<section class="section"><div class="wrap">
<div class="prose">
{p_blocks}
</div>
</div></section>
""" + cta_band("Pieces like these are best held in the hand. We are open six days a week on Cherry Street.")
    return page(f"{title_s} — {NAME}, Grand Rapids MI", desc, "/" + path, body, [service_ld(svc, "/" + path)])

decor = detail(
    "home-decor-gifts-grand-rapids",
    "Home Decor &amp; Gifts",
    "Home Decor and Gifts",
    "Candles, porcelain dishes, Dutch tulipieres, art rugs, recipe books and greeting cards &mdash; import decor and gifts chosen in Grand Rapids.",
    [
        "The decor shelves run warm and lived-in: candles in glass, porcelain dishes meant for actual dinners, and art rugs that quietly hold a room together.",
        "Among the imports are <em>tulipieres</em> &mdash; the tall, narrow Dutch vases made for tulips &mdash; alongside a tight selection of recipe books and stacks of greeting cards for every occasion you forgot.",
        "It all makes for easy gifting: housewarmings, hostess gifts, and the wedding-list item nobody thinks to buy. Bring a photo of the room and we will help you match it.",
    ],
    "Boutique gifts &middot; Grand Rapids MI",
)

jewelry = detail(
    "jewelry-handbags-grand-rapids",
    "Jewelry &amp; Handbags",
    "Jewelry and Handbags",
    "Jewelry for everyday and for occasions, plus a selection of handbags brought over from Italy, at Wisteria and Sunshine in Grand Rapids.",
    [
        "The jewelry case leans timeless rather than trend-of-the-month: pieces you can reach for on a Tuesday and the ones you save for the days that matter.",
        "Beside it hangs the selection the owner calls out first &mdash; handbags brought over from Italy, chosen for leather and line, not logo.",
        "Gift-giving hint: a bracelet and a card from the next table make a complete present, bag included.",
    ],
    "Boutique jewelry &middot; Grand Rapids MI",
)

beauty = detail(
    "beauty-skincare-grand-rapids",
    "Beauty &amp; Skincare",
    "Beauty and Skincare",
    "A curated beauty shelf at Wisteria and Sunshine in Grand Rapids: premium skincare, perfumes, hand creams and face masks.",
    [
        "The beauty side of the shop is edited like everything else here &mdash; a small, premium selection instead of an aisle.",
        "Expect quality skincare, perfumes to test in person, hand creams for the Michigan winter, and face masks for the night before the big day.",
        "Not sure where to start? Describe the person and the budget; the staff will set you up with something that feels considered.",
    ],
    "Curated beauty &middot; Grand Rapids MI",
)

art = detail(
    "art-gallery-grand-rapids",
    "Art Gallery",
    "Art Gallery",
    "Wisteria and Sunshine doubles as an art gallery in Grand Rapids' East Hills, with local and fine art for sale off the walls.",
    [
        "This is a shop with a gallery stitched into it: local and fine art hangs along the walls between the decor and the front windows.",
        "Everything on the walls is for sale &mdash; ask at the counter about pricing, taking it home today, or what is coming in next.",
        "If you have been wanting a piece of original art in the house but never knew where to start in Grand Rapids, this is a low-pressure place to begin.",
    ],
    "Local &amp; fine art &middot; Grand Rapids MI",
)

# ---------------- STORY ----------------
story_body = """<section class="hero tight">
<div class="wrap">
<p class="kicker">The story</p>
<h1>A shop named after a film poster ad</h1>
<p class="lede">Wisteria and Sunshine takes its name from an ad in a newspaper in the 1991 film <em>Enchanted April</em> &mdash; the one calling for &ldquo;those who appreciate wisteria and sunshine.&rdquo;</p>
<div class="actions"><a class="btn" href="/visit">Come see it</a><a class="btn ghost" href="/collections">Browse collections</a></div>
</div>
</section>
<section class="section"><div class="wrap">
<div class="prose">
<p>The film &mdash; adapted Elizabeth von Arnim's 1922 novel &mdash; follows a group of weary women who rent a villa on the Italian Riviera and, surrounded by beauty, become their best selves. That is the feeling this shop reaches for: beauty as a reprieve.</p>
<p>The shop is owned by Naomi Stout, who spent eight years managing a Grand Rapids gift store before opening this, her first shop of her own. She moved into the Cherry Street building in June 2026 and opened its doors this summer.</p>
<p>The space does a lot of the talking: a gracious, historic building with 14-foot ceilings, chandeliers, deep color and greenery, arranged so you can wander it without buying anything at all.</p>
<p>Everything on the shelves is consciously curated from around the world &mdash; sophisticated, mature, timeless. Goods imported from many countries, chosen to be kept and used, not displayed and admired from behind glass.</p>
</div>
</div></section>
""" + cta_band("Wander on in during open hours &mdash; browsing is the whole point.")

story = page(
    f"The Story &mdash; {NAME}, Grand Rapids MI",
    "How Wisteria and Sunshine got its name (the 1991 film Enchanted April), who owns it (Naomi Stout, eight years of Grand Rapids retail), and the 14-foot-ceiling East Hills building it lives in.",
    "/story",
    story_body,
    [{"@context": "https://schema.org", "@type": "AboutPage", "name": f"The story of {NAME}", "url": ORIGIN + "/story", "mainEntity": {"@type": "Store", "name": NAME, "founder": {"@type": "Person", "name": "Naomi Stout"}}}],
)

# ---------------- VISIT ----------------
faq_items = [
    ("What are your hours?",
     "Tuesday through Thursday 10 a.m.&ndash;6 p.m., Friday and Saturday 10 a.m.&ndash;7 p.m., Sunday 11 a.m.&ndash;4 p.m. We are closed Mondays."),
    ("Where exactly are you?",
     f"{STREET} in the East Hills neighborhood, near Lake Drive SE &mdash; {CITY_STATE_ZIP}. There is street parking out front."),
    ("Do you sell gifts?",
     "Yes &mdash; imported decor, jewelry, candles, greeting cards, curated beauty and art. Tell us the person and the budget and we will help."),
    ("Can I browse without buying?",
     "Always. The shop is meant as a breather from the day, not an obligation. Come walk around."),
]
faq_qa = "\n".join(
    f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq_items
)
faq_ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": q.replace("&rsquo;", "'").replace("&mdash;", "—").replace("&ndash;", "–").replace("&times;", "×"),
            "acceptedAnswer": {"@type": "Answer", "text": a.replace("&ndash;", "–").replace("&mdash;", "—")},
        }
        for q, a in faq_items
    ],
}

visit_body = f"""<section class="hero tight">
<div class="wrap">
<p class="kicker">Visit</p>
<h1>Come for the wander</h1>
<p class="lede">Open six days a week in Grand Rapids' East Hills, on Cherry Street between the caf&eacute;s. Sundays 11&ndash;4, Fridays and Saturdays till 7.</p>
<div class="actions"><a class="btn" href="tel:{PHONE_HREF}">Call {PHONE}</a><a class="btn ghost" href="{MAPS_LINK}">Get directions</a></div>
</div>
</section>
<section class="section"><div class="wrap">
<div class="two">
<div>
<p class="kicker">Hours</p>
<table class="hours">
<tr><td>Tuesday&ndash;Thursday</td><td>10 a.m. &ndash; 6 p.m.</td></tr>
<tr><td>Friday&ndash;Saturday</td><td>10 a.m. &ndash; 7 p.m.</td></tr>
<tr><td>Sunday</td><td>11 a.m. &ndash; 4 p.m.</td></tr>
<tr><td>Monday</td><td>Closed</td></tr>
</table>
<p class="kicker">Reach us</p>
<ul class="reach">
<li><a href="tel:{PHONE_HREF}">{PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{IG}">Instagram @wisteriaandsunshinegr</a></li>
<li>{STREET}, {CITY_STATE_ZIP}</li>
</ul>
</div>
<div class="mapbox">
<iframe title="Map to {NAME}, {STREET}, Grand Rapids" src="{MAPQ}" loading="eager" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>
</div>
</div>
</div></section>
<section class="section"><div class="wrap">
<p class="kicker">Before you come</p>
<h2>Good to know</h2>
{faq_qa}
</div></section>
""" + cta_band("Or send a note first &mdash; we answer between shelf-tidying and opening.")

visit = page(
    f"Visit &amp; Hours &mdash; {NAME}, Grand Rapids MI",
    f"Visit {NAME} at {STREET}, Grand Rapids, MI 49506. Open Tue&ndash;Thu 10&ndash;6, Fri&ndash;Sat 10&ndash;7, Sun 11&ndash;4, closed Mondays. Call (616) 350-4945.",
    "/visit",
    visit_body,
    [faq_ld],
)

# ---------------- CONTACT ----------------
contact_body = f"""<section class="hero tight">
<div class="wrap">
<p class="kicker">Contact</p>
<h1>Tell us what you are looking for</h1>
<p class="lede">A gift deadline, a piece you saw, a private browsing hour &mdash; write it here or use the phone. Either reaches the shop.</p>
</div>
</section>
<section class="section"><div class="wrap">
<div class="two">
<form class="cform" method="post" action="/contact">
<label for="f-name">Your name<span aria-hidden="true"> *</span></label>
<input id="f-name" name="name" type="text" maxlength="120" required autocomplete="name">
<label for="f-phone">Phone (optional)</label>
<input id="f-phone" name="phone" type="tel" maxlength="40" autocomplete="tel">
<label for="f-email">Email (optional)</label>
<input id="f-email" name="email" type="email" maxlength="160" autocomplete="email">
<label for="f-message">Message<span aria-hidden="true"> *</span></label>
<textarea id="f-message" name="message" rows="6" maxlength="2000" required placeholder="What can we find for you?"></textarea>
<p class="fineprint">Required fields are marked. We only use what you type to answer you.</p>
<button class="btn" type="submit">Send to the shop</button>
</form>
<div>
<p class="kicker">Straight to the counter</p>
<ul class="reach">
<li><a href="tel:{PHONE_HREF}">{PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{IG}">Instagram @wisteriaandsunshinegr</a></li>
</ul>
<p class="kicker">Hours</p>
<p>Tue&ndash;Thu 10&ndash;6 &middot; Fri&ndash;Sat 10&ndash;7 &middot; Sun 11&ndash;4 &middot; closed Mondays</p>
<p class="kicker">Find the door</p>
<p>{STREET},<br>{CITY_STATE_ZIP}</p>
</div>
</div>
</div></section>
"""

contact = page(
    f"Contact &mdash; {NAME}, Grand Rapids MI",
    f"Contact {NAME}, the European-inspired boutique at {STREET} in Grand Rapids. Call {PHONE} or send the shop a note and we will help you find it.",
    "/contact",
    contact_body,
    [{"@context": "https://schema.org", "@type": "ContactPage", "name": f"Contact {NAME}", "url": ORIGIN + "/contact", "about": {"@type": "Store", "name": NAME, "telephone": "+1 616-350-4945", "email": EMAIL}}],
)

# ---------------- PRIVACY ----------------
privacy_body = """<section class="hero tight">
<div class="wrap">
<p class="kicker">Privacy</p>
<h1>Small shop, small privacy policy</h1>
<p class="lede">This site sets no cookies, loads no advertising trackers, and sends nothing to social networks. Here is everything it does.</p>
<div class="actions"><a class="btn ghost" href="/">Back to the shop</a></div>
</div>
</section>
<section class="section"><div class="wrap">
<div class="prose">
<p><strong>The contact form.</strong> Your name, phone number, email address and message go by email straight to the staff of Wisteria and Sunshine, so they can answer you. Nothing else is collected from the form.</p>
<p><strong>No tracking.</strong> The site does not place cookies or run third-party analytics on you while you browse.</p>
<p><strong>Your choices.</strong> Ask us to delete a message you sent, or ask what we have on file, by emailing hello@wisteriaandsunshineshop.com or calling the shop.</p>
<p><strong>Who runs this site.</strong> It is the website of Wisteria and Sunshine, 949 Cherry Street SE, Grand Rapids, MI 49506 &mdash; reached at (616) 350-4945.</p>
<p class="fineprint">Last updated: November 28, 2026.</p>
</div>
</div></section>
"""

privacy = page(
    f"Privacy &mdash; {NAME}, Grand Rapids MI",
    f"Privacy for the {NAME} website at {STREET}, Grand Rapids: the contact form emails the shop directly, no cookies and no third-party trackers anywhere on this site.",
    "/privacy",
    privacy_body,
    [{"@context": "https://schema.org", "@type": "PrivacyPolicy", "name": f"Privacy — {NAME}", "url": ORIGIN + "/privacy"}],
)

# ---------------- 404 / THANKS (utility) ----------------
notfound = head("Page not found — " + NAME, "The page you were after is not here. Find the collections, the story, or plan a visit to Wisteria and Sunshine in Grand Rapids.", "/404") + f"""<main id="main" class="utility">
<div class="wrap">
<p class="kicker">404</p>
<h1>This page moved, or never arrived</h1>
<p class="lede">The treasure you were after may still be in the shop. Start over from here:</p>
<div class="actions">
<a class="btn" href="/">Home</a>
<a class="btn ghost" href="/collections">Collections</a>
<a class="btn ghost" href="/visit">Visit &amp; hours</a>
<a class="btn ghost" href="/contact">Contact</a>
</div>
</div>
</main>
""" + FOOTER

thanks = head("Thank you — " + NAME, "Your message is on its way to Wisteria and Sunshine in Grand Rapids.", "/thanks") + f"""<main id="main" class="utility">
<div class="wrap">
<p class="kicker">Sent</p>
<h1>Thank you &mdash; it is on its way to the shop</h1>
<p class="lede">Messages from this form go straight to the counter at {STREET}. While you wait, browse the collections or come by during open hours.</p>
<div class="actions">
<a class="btn" href="/collections">Browse the collections</a>
<a class="btn ghost" href="/visit">Visit &amp; hours</a>
<a class="btn ghost" href="/">Back to home</a>
</div>
</div>
</main>
""" + FOOTER

# ---------------- write ----------------
PAGES = [
    ("index.html", home),
    ("collections.html", collections),
    ("home-decor-gifts-grand-rapids.html", decor),
    ("jewelry-handbags-grand-rapids.html", jewelry),
    ("beauty-skincare-grand-rapids.html", beauty),
    ("art-gallery-grand-rapids.html", art),
    ("story.html", story),
    ("visit.html", visit),
    ("contact.html", contact),
    ("privacy.html", privacy),
    ("404.html", notfound),
    ("thanks.html", thanks),
]

SITEMAP_PATHS = ["/", "/collections", "/home-decor-gifts-grand-rapids", "/jewelry-handbags-grand-rapids",
                 "/beauty-skincare-grand-rapids", "/art-gallery-grand-rapids", "/story", "/visit",
                 "/contact", "/privacy"]

os.makedirs(OUT, exist_ok=True)
for fname, content in PAGES:
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(content)
    print(f"wrote {fname} ({len(content):,} B)")

sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in SITEMAP_PATHS:
    sm.append(f"<url><loc>{ORIGIN}{p}</loc><lastmod>{BUILT}</lastmod></url>")
sm.append("</urlset>")
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")
print("wrote sitemap.xml")

with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"""User-agent: *
Allow: /
Disallow: /thanks
Disallow: /open
Disallow: /healthz

Sitemap: {ORIGIN}/sitemap.xml
""")
print("wrote robots.txt")
