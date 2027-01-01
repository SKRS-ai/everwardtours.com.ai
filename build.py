#!/usr/bin/env python3
"""EverWard Tours — static site generator.
Builds the full site into ./site from shared chrome + page data.
Brand: forest #0B3D2E, deep #082e22, gold #C6A664, cream #F6F1E7,
Playfair Display + Inter. Canonical domain https://everwardtours.com.
"""
import json, os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
BASE = "https://everwardtours.com"

def U(pid, w=1600):
    return f"https://images.unsplash.com/{pid}?q=80&w={w}&auto=format&fit=crop"

IMG = {
    "hero": U("photo-1540541338287-41700207dee6", 2000),
    "hero_beach": U("photo-1507525428034-b723cf961d3e", 2000),
    "paris": U("photo-1502602898657-3e91760cbb34"),
    "maldives": U("photo-1514282401047-d79a71a590e8"),
    "tokyo": U("photo-1540959733332-eab4deabeeaf"),
    "santorini": U("photo-1613395877344-13d4a8e0d49e"),
    "kyoto": U("photo-1493976040374-85c8e12f0c0e"),
    "machu": U("photo-1526392060635-9d6019884377"),
    "capetown": U("photo-1580060839134-75a5edca2e99"),
    "reykjavik": U("photo-1504893524553-b855bce32c67"),
    "bali": U("photo-1537996194471-e657df975ab4"),
    "hotel_room": U("photo-1611892440504-42a792e24d32"),
    "hotel_pool": U("photo-1571896349842-33c89424de2d"),
    "hotel_lobby": U("photo-1566073771259-6a8506099945"),
    "villa": U("photo-1582719508461-905c673771fd"),
    "flight": U("photo-1436491865332-7a61a109cc05"),
    "jet": U("photo-1569629743817-70d8db6c323b"),
    "cruise": U("photo-1548574505-5e239809ee19"),
    "safari": U("photo-1516426122078-c23e76319801"),
    "spa": U("photo-1544161515-4ab6ce6db874"),
    "culinary": U("photo-1414235077428-338989a2e8c0"),
    "family": U("photo-1510414842594-a61c69b5ae57"),
    "northern": U("photo-1531366936337-7c912a4589a7"),
    "ryokan": U("photo-1545569341-9eb8b30979d9"),
    "hotel": U("photo-1564501049412-61c2a3083791"),
    "car": U("photo-1503376780353-7e6692767b70"),
    "phone": U("photo-1512941937669-90a1b58e7e9c"),
    "desk": U("photo-1450101499163-c8848c66ca85"),
    "london": U("photo-1513635269975-59663e0ac1ad"),
    "newyork": U("photo-1496442226666-8d4d0e62e6e9"),
    "dubai": U("photo-1512453979798-5ea266f8880c"),
    "rome": U("photo-1552832230-c0197dd311b5"),
    "yoga": U("photo-1545205597-3d9d02c29597"),
    "hike": U("photo-1551632811-561732d1e306"),
    "temple": U("photo-1528181304800-259b08848526"),
    "yacht": U("photo-1567899378494-47b22a2ae96a"),
    "airport": U("photo-1530521954074-e64f6810b32d"),
    "traveler": U("photo-1488646953014-85cb44e25828"),
}

# ---------------- shared chrome ----------------

def head(title, desc, path, ld=None, og_img=None):
    url = BASE + ("/" + path if path else "/")
    ldjson = ""
    if ld:
        ldjson = '<script type="application/ld+json">\n' + json.dumps(ld, indent=2) + "\n</script>\n"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="EverWard Tours">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/{og_img or 'og-image.jpg'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{BASE}/assets/{og_img or 'og-image.jpg'}">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,700;0,800;1,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{ldjson}</head>
"""

NAV = [
    ("results.html", "Stays"),
    ("sectors.html", "Sectors"),
    ("discover.html", "Discover"),
    ("concierge.html", "Concierge"),
    ("aviation.html", "Aviation"),
    ("partners.html", "Partners"),
    ("about.html", "About"),
]

SERVICES = [
    ("results.html?type=stays", "Stays"),
    ("results.html?type=flights", "Flights"),
    ("results.html?type=cars", "Cars"),
    ("results.html?type=tours", "Tours"),
    ("results.html?type=cruises", "Cruises"),
    ("results.html?type=events", "Events"),
    ("results.html?type=esims", "eSIMs"),
    ("results.html?type=insurance", "Travel Insurance"),
]

def header(active=""):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a></li>'
        for href, label in NAV)
    services = "".join(f'<a href="{href}">{label}</a>' for href, label in SERVICES)
    return f"""<body>
<div class="topbar">Travel Well. Travel Protected.</div>
<header class="site-header">
  <div class="header-in">
    <a class="brand" href="index.html" aria-label="EverWard Tours — home">
      <img src="assets/logo-mark.svg" alt="EverWard Tours emblem — a gold crown above a shield with a compass star">
      <span><span class="brand-name">EVERWARD</span><div class="brand-sub">TOURS</div></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-label="Toggle navigation">☰</button>
    <nav class="main-nav" aria-label="Main navigation"><ul>{links}</ul></nav>
    <div class="header-cta">
      <a class="btn btn-ghost btn-sm" href="login.html" data-signin-link>Sign In</a>
      <a class="btn btn-gold btn-sm" href="register.html">Join Circle</a>
    </div>
  </div>
  <div class="service-strip"><div class="wrap">{services}</div></div>
</header>
"""

BAND_TILES = [
    ("Solomon Kin LLC", "https://www.solomonkinllc.com/", "https://www.solomonkinllc.com/assets/solomon-kin-seal.png", None),
    ("Solomon Kin Records", "https://www.solomonkinrecords.com/", "WORDMARK", "Solomon Kin Records"),
    ("Solomon Kin Construction", "https://solomonkinconstruction.com/", "https://solomonkinconstruction.com/favicon.svg", None),
    ("HarborLink Partners", "https://harborlinkpartners.com/", "https://harborlinkpartners.com/HarborLinkPartners1.png", None),
    ("REALAiiD", "https://realaiid.com/", "https://realaiid.com/RealAiIDlogo.png", None),
    ("REALAi Machines", "https://realaimachines.com/", "https://realaimachines.com/AIM.png", None),
    ("REALAi Terra", "https://realaiterravc.com/", "https://realaiterravc.com/terra-mark.svg", None),
    ("AI-IPVB", "https://aiipvb.com/", "https://aiipvb.com/favicon.svg", None),
    ("Cast AI Stars", "http://castaistars.com/", "http://castaistars.com/castaistars.png", None),
    ("KinRealm Pictures", "https://kinrealmpictures.com/", "https://kinrealmpictures.com/assets/kinrealm-logo.svg", None),
    ("Kin Yellow", "https://kinyellow.com/", "https://kinyellow.com/favicon.svg", None),
    ("Global Citizen Joe", "https://gcjcoffee.com/", "WORDMARK", "Global Citizen Joe"),
    ("Thin Black &amp; Brown Lines USA", "https://tbblusa.org/", "https://tbblusa.org/tbblusalogo.png", None),
]

def band():
    tiles = []
    for name, url, logo, word in BAND_TILES:
        if logo == "WORDMARK":
            color = "#3e2723" if "Citizen" in name else "#14213d"
            chip = f'<span class="sknb-chip"><span class="sknb-word" style="color:{color}">{word}</span></span>'
        else:
            chip = f'<span class="sknb-chip"><img src="{logo}" alt="{name} logo" loading="lazy"></span>'
        tiles.append(f'<a class="sknb-tile" href="{url}" aria-label="{name}">{chip}<span class="sknb-name">{name}</span></a>')
    return ('<div class="sknb"><p class="sknb-title">The Solomon Kin Family of Brands</p>'
            '<p class="sknb-sub">EverWard Tours is part of a family of companies — visit our sister brands.</p>'
            '<div class="sknb-row">' + "".join(tiles) + "</div></div>")

def footer():
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="assets/logo-light.svg" alt="EverWard Tours logo">
        <p>Explore a world of curated journeys, stay connected, and let us handle the details. Every trip is hand-built around a protected budget, verified partners, and human support that stays with you from first click to final boarding.</p>
      </div>
      <div>
        <h4>Book</h4>
        <ul>
          <li><a href="results.html?type=stays">Stays</a></li>
          <li><a href="results.html?type=flights">Flights</a></li>
          <li><a href="results.html?type=cars">Cars</a></li>
          <li><a href="results.html?type=tours">Tours &amp; Activities</a></li>
          <li><a href="results.html?type=cruises">Cruises</a></li>
          <li><a href="results.html?type=esims">eSIMs</a></li>
          <li><a href="results.html?type=insurance">Travel Insurance</a></li>
        </ul>
      </div>
      <div>
        <h4>EverWard</h4>
        <ul>
          <li><a href="sectors.html">Sectors</a></li>
          <li><a href="discover.html">Discover</a></li>
          <li><a href="guide.html">Destination Guides</a></li>
          <li><a href="circle.html">EverWard Circle</a></li>
          <li><a href="concierge.html">Concierge — 24/7</a></li>
          <li><a href="aviation.html">Private Aviation</a></li>
          <li><a href="fleet.html">Ground Fleet</a></li>
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="partners.html">Become a Partner</a></li>
          <li><a href="extranet.html">Partner Extranet</a></li>
          <li><a href="media.html">Media &amp; Press</a></li>
          <li><a href="support.html">Support</a></li>
          <li><a href="glossary.html">Travel Glossary</a></li>
          <li><a href="legal.html">Legal</a></li>
        </ul>
      </div>
    </div>
  </div>
  {band()}
  <div class="wrap footer-legal">
    <p>© <span data-year>2027</span> EverWard Tours. Travel Well. Travel Protected.™ &nbsp;·&nbsp;
    <a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a> · <a href="cookies.html">Cookies</a></p>
    <p>EverWard Tours is a travel curation and concierge platform. Bookings are completed with our verified travel partners (including Booking.com, Expedia, Viator and GetYourGuide) under those partners' terms; EverWard may earn a commission on partner bookings at no additional cost to you. Photography: Unsplash. EverWard Tours is listed in the Kin Yellow directory.</p>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
"""

def page(fname, title, desc, active, body, ld=None, body_attrs=""):
    doc = head(title, desc, fname, ld) + header(active)
    if body_attrs:
        doc = doc.replace("<body>", f"<body {body_attrs}>", 1)
    doc += body + footer()
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(doc)
    print("wrote", fname)

def dest_card(d, w=900):
    return f"""<article class="card">
      <img class="card-img" src="{U(d['img'], w)}" alt="{html.escape(d['alt'])}" loading="lazy">
      <div class="card-body">
        <h3>{d['name']}</h3>
        <p class="meta">{d['country']} · EverWard Curated Score <b>{d['score']}</b></p>
        <p>{d['blurb']}</p>
        <div class="card-foot">
          <span class="price-note"><b>{d['stays']}</b> curated stays</span>
          <a class="btn btn-forest btn-sm" href="destination-{d['slug']}.html">Explore</a>
        </div>
      </div>
    </article>"""

ORG_LD = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "EverWard Tours",
    "url": BASE + "/",
    "logo": BASE + "/assets/logo-mark-512.png",
    "slogan": "Travel Well. Travel Protected.",
    "description": "Curated travel marketplace and concierge: stays, flights, cars, tours, cruises, events, eSIMs and travel protection, hand-built around a protected budget and verified partners.",
}

# ---------------- data ----------------

DESTINATIONS = [
    dict(slug="paris", name="Paris", country="France", img="photo-1502602898657-3e91760cbb34",
         alt="The Eiffel Tower above Paris rooftops at golden hour", score="9.6", stays="1,240+",
         blurb="Grand boulevards, museum mornings and café evenings — the EverWard desk's most-booked city, curated arrondissement by arrondissement.",
         season="Apr–Jun &amp; Sep–Oct", language="French (English widely spoken)", currency="Euro (EUR)",
         getting="Charles de Gaulle &amp; Orly airports; the Métro covers the city — EverWard arranges private transfers on request.",
         intro="Paris rewards travellers who plan the shape of a day, not just its sights. Our Paris file pairs the icons — the Eiffel Tower, the Louvre, Montmartre — with the quieter city: market streets in the Marais, bookstalls along the Seine, and bistros the concierge desk actually books for its own team.",
         stays_note="Boutique hotels in the Marais and Saint-Germain, grand hotels near the Opéra, and family residences by the Champ de Mars.",
         experiences=["Seine evening cruise with dinner", "Skip-the-line Louvre masterpieces tour", "Montmartre food &amp; wine walking tour"]),
    dict(slug="maldives", name="Maldives", country="Indian Ocean", img="photo-1514282401047-d79a71a590e8",
         alt="Overwater villas above a turquoise Maldivian lagoon", score="9.8", stays="180+",
         blurb="Overwater villas, house reefs and seaplane arrivals — protected end-to-end, including the transfers most travellers forget to plan.",
         season="Nov–Apr (dry season)", language="Dhivehi &amp; English", currency="Maldivian rufiyaa (MVR); USD widely accepted",
         getting="Velana International Airport (Malé), then seaplane or speedboat to your island — EverWard coordinates the connection with your resort.",
         intro="In the Maldives the journey is the resort: one island, one hotel, and water in every direction. The EverWard desk matches you to the right island shape — house-reef islands for snorkellers, sandbank lagoons for swimmers, larger islands with kids' clubs for families — and protects the seaplane connection that makes the arrival work.",
         stays_note="Overwater villas, beach villas with private pools, and family two-bedroom residences across the atolls.",
         experiences=["Sunset dolphin cruise by dhoni", "Private sandbank picnic &amp; snorkel", "House-reef guided night snorkel"]),
    dict(slug="tokyo", name="Tokyo", country="Japan", img="photo-1540959733332-eab4deabeeaf",
         alt="Tokyo Tower and the Tokyo skyline at dusk", score="9.7", stays="2,050+",
         blurb="Neon districts, silent shrines and the world's best-run rail — with a concierge who plans around rush hour, not through it.",
         season="Mar–May &amp; Oct–Nov", language="Japanese (English in major venues)", currency="Japanese yen (JPY)",
         getting="Haneda &amp; Narita airports; Suica transit cards and pre-booked airport transfers arranged by the desk.",
         intro="Tokyo runs on precision, and a good itinerary should too. Our Tokyo file sequences the city by neighbourhood — Asakusa at dawn, Ginza for craft and cuisine, Shibuya after dark — with restaurant reservations, tea ceremony and sumo-season tickets handled by the concierge before you land.",
         stays_note="Ryokan-style suites in Asakusa, design hotels in Shibuya and Shinjuku, and grand hotels above Tokyo Station.",
         experiences=["Private tea ceremony in Asakusa", "Tsukiji &amp; Toyosu food walk with a local guide", "Day trip to Mt. Fuji &amp; Hakone hot springs"]),
    dict(slug="santorini", name="Santorini", country="Greece", img="photo-1613395877344-13d4a8e0d49e",
         alt="Whitewashed cave houses and blue domes above the Santorini caldera", score="9.7", stays="640+",
         blurb="Caldera-edge cave suites, volcanic beaches and sunset catamarans — the Aegean at its most theatrical.",
         season="May–Oct", language="Greek (English widely spoken)", currency="Euro (EUR)",
         getting="Santorini (Thira) Airport or the Athinios ferry port; caldera transfers arranged by the desk.",
         intro="Santorini is a volcano wearing a wedding dress. Stay on the caldera rim in Oia or Imerovigli for the sunset geometry, sail the caldera at golden hour, and walk the cliff path to Fira before the cruise crowds land. Our file times all of it around the island's daily rhythms.",
         stays_note="Cave suites with private plunge pools in Oia, caldera-view hotels in Imerovigli, and beach resorts in Kamari.",
         experiences=["Catamaran sunset cruise with dinner", "Akrotiri &amp; Santo Wines heritage tour", "Caldera hot springs swim &amp; sail"]),
    dict(slug="kyoto", name="Kyoto", country="Japan", img="photo-1493976040374-85c8e12f0c0e",
         alt="A vermilion pagoda among Kyoto maple trees", score="9.6", stays="890+",
         blurb="Temple gardens, tea houses and bamboo groves — Japan's old capital, paced the way it asks to be paced: slowly.",
         season="Mar–May &amp; Oct–Nov", language="Japanese (English in major venues)", currency="Japanese yen (JPY)",
         getting="Kansai Airport then JR Haruka express to Kyoto Station; machiya stays cluster in Gion and Higashiyama.",
         intro="Kyoto holds seventeen UNESCO sites and a thousand small ceremonies. Our Kyoto file builds early starts at Fushimi Inari, a private garden hour at Arashiyama, and evenings in Gion where the desk's restaurant relationships matter most. Pair it with Tokyo for the complete Japan arc.",
         stays_note="Machiya townhouse stays in Gion, ryokan with kaiseki dining, and riverside hotels along the Kamo.",
         experiences=["Private Zen garden &amp; tea experience", "Arashiyama bamboo grove at dawn", "Fushimi Inari twilight walk with a guide"]),
    dict(slug="machu-picchu", name="Machu Picchu", country="Peru", img="photo-1526392060635-9d6019884377",
         alt="The stone citadel of Machu Picchu beneath Huayna Picchu peak", score="9.5", stays="310+",
         blurb="The Inca citadel done right: altitude-paced days in the Sacred Valley, the right train, and entry tickets secured before you fly.",
         season="May–Sep (dry season)", language="Spanish &amp; Quechua (English in tourism)", currency="Peruvian sol (PEN)",
         getting="Fly to Cusco, acclimatise in the Sacred Valley, then rail to Aguas Calientes — entry circuits are timed and must be pre-booked.",
         intro="Machu Picchu is a logistics puzzle wrapped in a wonder: altitude, timed entry circuits, and trains that sell out. The EverWard desk sequences Cusco and the Sacred Valley first, books the correct circuit for your pace, and puts a private guide at the gate so the citadel reads as a story, not a queue.",
         stays_note="Sacred Valley lodges for acclimatisation, Cusco courtyard hotels, and the sanctuary-side hotel at Aguas Calientes.",
         experiences=["Private guided citadel tour, Circuit 2", "Sacred Valley markets &amp; Maras salt terraces", "Vistadome rail journey through the Urubamba gorge"]),
    dict(slug="cape-town", name="Cape Town", country="South Africa", img="photo-1580060839134-75a5edca2e99",
         alt="Table Mountain rising behind Cape Town and its harbour", score="9.4", stays="720+",
         blurb="Table Mountain, the Cape Peninsula and Winelands day trips — a city where the scenery starts at the hotel window.",
         season="Nov–Mar (southern summer)", language="English, Afrikaans &amp; Xhosa", currency="South African rand (ZAR)",
         getting="Cape Town International Airport; the desk arranges transfers and a private driver for Peninsula days.",
         intro="Cape Town stacks a flat-topped mountain, two oceans and a wine country into one postcode. Our file pairs a Table Mountain morning with the Peninsula loop — Chapman's Peak, Cape Point, the Boulders penguins — and a Winelands day in Stellenbosch and Franschhoek, with the driving handled for you.",
         stays_note="V&amp;A Waterfront grand hotels, Sea Point residences, and Winelands farm stays.",
         experiences=["Table Mountain &amp; city private tour", "Cape Peninsula full-day drive", "Stellenbosch &amp; Franschhoek wine tram day"]),
    dict(slug="reykjavik", name="Reykjavík", country="Iceland", img="photo-1504893524553-b855bce32c67",
         alt="A river winding through Iceland's highland interior", score="9.5", stays="430+",
         blurb="Golden Circle routes, glacier lagoons and aurora forecasts — Iceland planned around the weather, not despite it.",
         season="Sep–Mar for aurora; Jun–Aug for midnight sun", language="Icelandic (English everywhere)", currency="Icelandic króna (ISK)",
         getting="Keflavík International Airport, 45 minutes from the capital; winter itineraries use super-jeep partners with proper kit.",
         intro="Iceland's weather writes the itinerary — our desk reads it daily. Base in Reykjavík for the Golden Circle, chase the aurora on the clearest night of your stay (we re-sequence around the forecast), and add the south coast's waterfalls and black beaches with drivers who know winter roads.",
         stays_note="Design hotels in the old town, aurora lodges outside the light pollution, and south-coast farm stays.",
         experiences=["Northern lights super-jeep hunt", "Golden Circle with geothermal lagoon stop", "South coast waterfalls &amp; black beach day"]),
    dict(slug="bali", name="Bali", country="Indonesia", img="photo-1537996194471-e657df975ab4",
         alt="A Balinese temple gate framing Mount Agung at sunrise", score="9.5", stays="1,480+",
         blurb="Jungle villas in Ubud, surf beaches in Uluwatu and temple mornings — the island balanced between energy and stillness.",
         season="Apr–Oct (dry season)", language="Indonesian &amp; Balinese (English in tourism)", currency="Indonesian rupiah (IDR)",
         getting="Ngurah Rai International Airport (Denpasar); private drivers are the island's circulatory system — the desk books yours.",
         intro="Bali is two holidays in one island: the green interior of Ubud — rice terraces, temples, yoga shalas — and the surf-and-sunset coast from Seminyak to Uluwatu. Our file splits the stay between both, with a private driver threading the days and ceremonies checked against the Balinese calendar.",
         stays_note="Private-pool jungle villas in Ubud, clifftop resorts in Uluwatu, and beach clubs' partner hotels in Seminyak.",
         experiences=["Sunrise at Lempuyang &amp; Tirta Gangga", "Ubud temples, terraces &amp; monkey forest day", "Uluwatu temple &amp; kecak fire dance at sunset"]),
]

SECTORS = [
    dict(slug="luxury", name="Luxury Escapes", img="hero", tag="The Crown Standard",
         alt="A luxury resort pool at dusk",
         intro="Grand hotels, private villas and suites with a view — luxury at EverWard means the details are handled before you know they exist: the transfer is waiting, the table is booked, the room is the one in the photograph.",
         points=["Caldera suites, overwater villas &amp; grand-hotel floors", "Private transfers and VIP arrival handling", "Concierge-secured dining and access"],
         dests=["maldives", "santorini", "paris"]),
    dict(slug="family", name="Family Getaways", img="family", tag="Every Generation",
         alt="A family walking together along a bright beach",
         intro="Trips that work for the smallest traveller and the oldest alike: interconnecting rooms confirmed in writing, kid-paced days, and support that answers at 2 a.m. when a fever does.",
         points=["Family rooms &amp; residences, confirmed configurations", "Kid-paced itineraries with rest built in", "24/7 concierge for the unexpected"],
         dests=["tokyo", "cape-town", "bali"]),
    dict(slug="adventure", name="Adventure Tours", img="hike", tag="Earn the View",
         alt="Hikers crossing a mountain trail with packs",
         intro="Treks, safaris, glaciers and volcanoes — with vetted local operators, proper kit lists, and altitude and weather sequenced by people who have walked the route.",
         points=["Licensed local operators, verified by the desk", "Altitude &amp; season pacing built into every route", "Gear lists and preparation briefings"],
         dests=["machu-picchu", "reykjavik", "cape-town"]),
    dict(slug="cultural", name="Cultural Tours", img="temple", tag="Go Deeper",
         alt="Travellers at an ornate temple complex in Southeast Asia",
         intro="Ancient capitals, living traditions and guides who open doors: private tea masters, after-hours museum hours, and festivals timed to the local calendar.",
         points=["Private expert guides, not megaphone tours", "Ceremonies &amp; festivals checked against local calendars", "After-hours and small-group access where it exists"],
         dests=["kyoto", "machu-picchu", "paris"]),
    dict(slug="wellness", name="Wellness Retreats", img="spa", tag="Return Renewed",
         alt="A serene spa treatment room with warm towels and orchids",
         intro="Thermal springs, jungle yoga shalas and spa hotels where the programme is the point — sequenced gently, with travel days that never undo the retreat.",
         points=["Retreat programmes vetted by the wellness desk", "Gentle travel pacing — no red-eye into a detox", "Onsen, hammam, Ayurveda &amp; alpine traditions"],
         dests=["bali", "kyoto", "reykjavik"]),
    dict(slug="culinary", name="Culinary Tours", img="culinary", tag="Eat the Destination",
         alt="A chef's tasting menu plated in a fine-dining restaurant",
         intro="Market mornings with chefs, vineyard afternoons, and the tables locals queue for — food as the itinerary, not a break from it.",
         points=["Chef-led market &amp; street-food walks", "Winery, farm &amp; producer access", "The hard reservations, secured by the concierge"],
         dests=["paris", "tokyo", "cape-town"]),
]

STAYS = [
    dict(name="Le Marais Boutique Stay", area="Le Marais, 4th arrondissement", score="9.4",
         img="hotel_lobby", tags="luxury boutique couples", name_key="le marais boutique stay",
         points=["Rooftop terrace over the Marais", "Breakfast included", "Free cancellation"],
         blurb="A Haussmann townhouse turned 28-room boutique hotel — quiet courtyard, strong coffee, and the Marais at the door."),
    dict(name="Saint-Germain Grand Hotel", area="Saint-Germain-des-Prés, 6th", score="9.1",
         img="hotel_room", tags="luxury spa couples", name_key="saint-germain grand hotel",
         points=["Full spa &amp; hammam", "River-view suites", "Concierge favourite"],
         blurb="Left Bank grandeur with a serious spa floor — the desk's pick for a first Paris stay done properly."),
    dict(name="Montmartre Garden Hotel", area="Montmartre, 18th", score="8.8",
         img="hotel_pool", tags="family boutique value", name_key="montmartre garden hotel",
         points=["Garden pool", "Family rooms to 5 guests", "Village feel, Métro at the corner"],
         blurb="A garden hotel in the village-within-the-city — space for families, and Sacré-Cœur a short climb away."),
    dict(name="Eiffel View Residence", area="Champ de Mars, 7th", score="9.6",
         img="hero", tags="luxury view couples", name_key="eiffel view residence",
         points=["Tower-view balconies", "Private chef on request", "Airport transfer included"],
         blurb="Residence-style suites where the Tower fills the window — serviced, private, and quietly spectacular."),
    dict(name="Canal Loft Suites", area="Canal Saint-Martin, 10th", score="8.7",
         img="villa", tags="family value boutique", name_key="canal loft suites",
         points=["Loft kitchens", "Washer in every suite", "Local, lived-in neighbourhood"],
         blurb="Loft living by the canal — for travellers who cook a little, stay a while, and skip the lobby scene."),
    dict(name="Opéra Palace Hotel", area="Opéra, 9th", score="9.2",
         img="hotel", tags="luxury spa pool", name_key="opera palace hotel",
         points=["Indoor pool &amp; spa", "Grand café terrace", "Galeries Lafayette next door"],
         blurb="Belle Époque scale near the Opéra — the classic Paris grand hotel, with the department stores as neighbours."),
]

ACTIVITIES = [
    dict(name="Seine Evening Cruise with Dinner", area="Departs Pont de l'Alma", score="9.3",
         img="cruise", tags="couples evening", name_key="seine evening cruise",
         points=["3-course dinner aboard", "Live commentary", "Instant confirmation"],
         blurb="The city's monuments lit from the water — the EverWard desk's most re-booked Paris evening."),
    dict(name="Skip-the-Line Louvre Masterpieces Tour", area="Louvre, 1st arrondissement", score="9.5",
         img="paris", tags="culture small-group", name_key="louvre masterpieces tour",
         points=["Timed entry, no queue", "Expert licensed guide", "Max 12 guests"],
         blurb="Mona Lisa, Winged Victory and the Italian masters in three focused hours — not a seven-hour march."),
    dict(name="Montmartre Food &amp; Wine Walk", area="Montmartre, 18th", score="9.4",
         img="culinary", tags="food small-group", name_key="montmartre food wine walk",
         points=["6 tasting stops", "Local chef-guide", "Wine cellar finale"],
         blurb="Boulangerie, fromagerie, pâtisserie and a cellar pour — Montmartre eaten properly, hill and all."),
    dict(name="Eiffel Tower Summit Access", area="Champ de Mars, 7th", score="9.2",
         img="traveler", tags="icon flexible", name_key="eiffel tower summit access",
         points=["Summit floor included", "Flexible entry window", "Hosted check-in"],
         blurb="Pre-booked summit access with a host to walk you through security — the view without the legendary queue."),
]

# ---------------- page: home ----------------

def search_panel():
    tabs = [("stays", "Stays"), ("flights", "Flights"), ("cars", "Cars"), ("tours", "Tours"),
            ("cruises", "Cruises"), ("events", "Events"), ("esims", "eSIMs"), ("insurance", "Insurance")]
    tab_html = "".join(
        f'<button type="button" data-type="{t}" class="{"active" if t == "stays" else ""}">{label}</button>'
        for t, label in tabs)
    return f"""<form class="search-panel" id="ew-search" aria-label="Search EverWard travel">
      <div class="search-tabs" role="tablist">{tab_html}</div>
      <div class="search-body">
        <div class="search-grid">
          <div class="field"><label for="f-dest" data-dest-label>Destination</label>
            <input id="f-dest" name="dest" type="text" placeholder="Paris, Maldives, Tokyo…" autocomplete="off"></div>
          <div class="field"><label for="f-from">From (flights)</label>
            <input id="f-from" name="from" type="text" placeholder="PHL" maxlength="12" autocomplete="off"></div>
          <div class="field"><label for="f-in">Check-in / Depart</label>
            <input id="f-in" name="in" type="date"></div>
          <div class="field"><label for="f-out">Check-out / Return</label>
            <input id="f-out" name="out" type="date"></div>
          <div class="field"><label for="f-guests">Guests</label>
            <select id="f-guests" name="guests">
              <option value="1">1 guest</option><option value="2" selected>2 guests</option>
              <option value="3">3 guests</option><option value="4">4 guests</option>
              <option value="5">5 guests</option><option value="6">6+ guests</option>
            </select></div>
          <button class="btn btn-gold" type="submit">Search</button>
        </div>
        <p class="search-note">EverWard curates and protects your trip; bookings are completed with our verified partners at the same price you'd pay direct — often better, with the concierge attached.</p>
      </div>
    </form>"""

def build_home():
    pop = {d["slug"]: d for d in DESTINATIONS}
    popular = "".join(dest_card(pop[s]) for s in ["paris", "maldives", "tokyo"])
    featured = "".join(dest_card(pop[s]) for s in ["santorini", "kyoto", "bali"])
    acts = "".join(f"""<article class="card">
        <img class="card-img" src="{IMG[a['img']]}" alt="{html.escape(a['name'])} — Paris experience" loading="lazy">
        <div class="card-body"><h3>{a['name']}</h3>
        <p class="meta">{a['area']} · EverWard Curated Score <b>{a['score']}</b></p>
        <p>{a['blurb']}</p>
        <div class="card-foot"><span class="price-note">Live prices at partner</span>
        <a class="btn btn-forest btn-sm" data-partner="tours" data-dest="Paris" href="https://www.viator.com/">Check availability</a></div>
        </div></article>""" for a in ACTIVITIES[:3])
    sectors = "".join(f"""<article class="card">
        <img class="card-img" src="{IMG[s['img']]}" alt="{html.escape(s['alt'])}" loading="lazy">
        <div class="card-body"><span class="tag">{s['tag']}</span><h3>{s['name']}</h3><p>{s['intro']}</p>
        <div class="card-foot"><a class="btn btn-forest btn-sm" href="sector-{s['slug']}.html">Explore the sector</a></div>
        </div></article>""" for s in SECTORS[:3])
    ld = [ORG_LD, {
        "@context": "https://schema.org", "@type": "WebSite", "name": "EverWard Tours",
        "url": BASE + "/",
        "potentialAction": {"@type": "SearchAction",
                            "target": BASE + "/results.html?dest={search_term_string}",
                            "query-input": "required name=search_term_string"}}]
    body = f"""<main>
  <section class="hero" style="background-image:url('{IMG['hero']}')">
    <div class="wrap">
      <p class="eyebrow">EverWard Tours — Curated Travel, Protected</p>
      <h1>Travel Well. <em>Travel Protected.</em></h1>
      <p class="lede">Explore a world of curated journeys, stay connected, and let us handle the details. Every trip is hand-built around a protected budget, verified partners, and human support that stays with you from first click to final boarding.</p>
      {search_panel()}
      <div class="trust-row">
        <span><b>Verified partners</b> on every booking</span>
        <span><b>24/7 human concierge</b> while you travel</span>
        <span><b>Protected budgets</b> — no surprise totals</span>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Popular Destinations</p>
      <h2>Where EverWard travellers are going</h2></div>
      <div class="grid grid-3">{popular}</div>
    </div>
  </section>

  <section style="background:#efe7d3">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Featured Stays &amp; Journeys</p>
      <h2>This season at the desk</h2>
      <p class="lede">Hand-checked stays and journeys the concierge team is booking right now.</p></div>
      <div class="grid grid-3">{featured}</div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Sectors</p><h2>Travel, by intention</h2></div>
      <div class="grid grid-3">{sectors}</div>
      <p style="margin-top:26px"><a class="btn btn-forest" href="sectors.html">All six sectors</a></p>
    </div>
  </section>

  <section class="band-forest">
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Why EverWard</p>
      <h2>The ward is the promise</h2>
      <p class="lede">"Ward" means to guard. It is in the name because it is the job: guarding your budget, your time and your people, on every mile of the trip.</p></div>
      <div class="grid grid-3">
        <div><h3>Protected budgets</h3><p>Totals are built before you book — taxes, transfers and the costs other sites reveal at the last step are surfaced up front, and the desk flags any partner price that moves.</p></div>
        <div><h3>Verified partners only</h3><p>Every stay, operator and driver EverWard routes you to is a verified partner with a real support channel — never an anonymous listing.</p></div>
        <div><h3>Humans, 24/7</h3><p>Missed connection, closed border, sick child — the concierge desk answers around the clock and stays on the problem until you are moving again.</p></div>
      </div>
      <div class="stat-row" style="margin-top:44px">
        <div class="stat"><b>8</b><span>Travel services, one desk</span></div>
        <div class="stat"><b>24/7</b><span>Concierge coverage</span></div>
        <div class="stat"><b>100+</b><span>Partner programmes connected</span></div>
        <div class="stat"><b>1</b><span>Point of contact — EverWard</span></div>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head"><p class="eyebrow">Activities Travellers Love</p>
      <h2>Book the day, not just the bed</h2></div>
      <div class="grid grid-3">{acts}</div>
    </div>
  </section>

  <section class="band-deep">
    <div class="wrap" style="display:grid;grid-template-columns:1.2fr 1fr;gap:34px;align-items:center" >
      <div>
        <p class="eyebrow">From Our Family</p>
        <h2>Great journeys run on great coffee</h2>
        <p class="lede">Our sister brand <b>Global Citizen Joe</b> roasts the coffee the EverWard desk travels with — small-batch, story-driven, and shipped before you fly. Plan the trip here; pack the coffee from there.</p>
        <p><a class="btn btn-gold" href="https://gcjcoffee.com/">Visit Global Citizen Joe</a></p>
      </div>
      <img src="{IMG['culinary']}" alt="A beautifully plated dinner — the kind of table the EverWard concierge books" style="border-radius:14px" loading="lazy">
    </div>
  </section>

  <section>
    <div class="wrap">
      <div class="section-head center"><p class="eyebrow">EverWard Circle</p>
      <h2>Join the Circle</h2>
      <p class="lede">Member fares through our partners, EverWard Rewards points on every booking, and first word of new journeys. Join free — the newsletter is the front door.</p></div>
      <form class="form-card" data-newsletter style="max-width:560px;margin:0 auto">
        <div class="form-msg" role="status" aria-live="polite"></div>
        <div class="field"><label for="nl-email">Email address</label>
          <input id="nl-email" type="email" required placeholder="you@example.com"></div>
        <button class="btn btn-gold" type="submit" style="width:100%">Join the Circle list</button>
        <p class="price-note" style="margin-top:12px;text-align:center">One thoughtful email a week. No noise, no selling your data — see our <a href="privacy.html">privacy policy</a>.</p>
      </form>
    </div>
  </section>
</main>
"""
    page("index.html", "EverWard Tours — Travel Well. Travel Protected.",
         "Curated travel marketplace and concierge: stays, flights, cars, tours, cruises, events, eSIMs and travel insurance — hand-built around a protected budget, verified partners and 24/7 human support.",
         "index.html", body, ld)

# ---------------- page: results ----------------

def stay_result_card(s):
    chips = "".join(f'<span class="chip">{p}</span>' for p in s["points"])
    return f"""<article class="result-card" data-tags="{s['tags']}" data-score="{s['score']}" data-name="{s['name_key']}">
      <img src="{IMG[s['img']]}" alt="{html.escape(s['name'])} — {html.escape(s['area'])}" loading="lazy">
      <div class="card-body">
        <div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap">
          <h3>{s['name']}</h3>
          <span class="score"><span class="pill">{s['score']}</span> EverWard score</span>
        </div>
        <p class="meta">{s['area']}</p>
        <p>{s['blurb']}</p>
        <div class="chips">{chips}</div>
        <div class="card-foot">
          <span class="price-note">Live price &amp; availability at our booking partner</span>
          <span style="display:flex;gap:8px;flex-wrap:wrap">
            <a class="btn btn-ghost btn-sm" style="border-color:var(--forest);color:var(--forest)" href="asset.html">Details</a>
            <a class="btn btn-gold btn-sm" data-partner-cta="stays" href="https://www.booking.com/">Book at Booking.com</a>
          </span>
        </div>
      </div>
    </article>"""

def activity_result_card(a):
    chips = "".join(f'<span class="chip">{p}</span>' for p in a["points"])
    return f"""<article class="result-card" data-tags="{a['tags']}" data-score="{a['score']}" data-name="{a['name_key']}">
      <img src="{IMG[a['img']]}" alt="{html.escape(a['name'])}" loading="lazy">
      <div class="card-body">
        <div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap">
          <h3>{a['name']}</h3>
          <span class="score"><span class="pill">{a['score']}</span> EverWard score</span>
        </div>
        <p class="meta">{a['area']}</p>
        <p>{a['blurb']}</p>
        <div class="chips">{chips}</div>
        <div class="card-foot">
          <span class="price-note">Live price &amp; availability at our activities partner</span>
          <span style="display:flex;gap:8px;flex-wrap:wrap">
            <a class="btn btn-gold btn-sm" data-partner-cta="tours" href="https://www.viator.com/">Book at Viator</a>
            <a class="btn btn-ghost btn-sm" style="border-color:var(--forest);color:var(--forest)" data-partner-cta="toursAlt" href="https://www.getyourguide.com/">GetYourGuide</a>
          </span>
        </div>
      </div>
    </article>"""

def build_results():
    stays = "".join(stay_result_card(s) for s in STAYS)
    acts = "".join(activity_result_card(a) for a in ACTIVITIES)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "EverWard curated results",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"]}
                              for i, s in enumerate(STAYS)]}
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['paris']}')">
    <div class="wrap">
      <p class="eyebrow">Search Results</p>
      <h1 id="results-title">Stays in Paris</h1>
      <p class="lede" id="results-sub">Curated by the EverWard desk — live availability and final pricing are confirmed with our booking partner.</p>
    </div>
  </section>
  <section>
    <div class="wrap">
      <div class="notice" style="margin-bottom:26px"><b>How EverWard booking works:</b> we curate, compare and protect; your booking is completed with the verified partner named on each button, at the partner's live price. Your EverWard concierge covers the trip either way. <a href="about.html">How we work</a>.</div>
      <div class="results-layout">
        <aside class="filters" aria-label="Filters">
          <h3>Refine</h3>
          <fieldset><legend>Stay style</legend>
            <label><input type="checkbox" value="luxury"> Luxury</label>
            <label><input type="checkbox" value="boutique"> Boutique</label>
            <label><input type="checkbox" value="family"> Family-ready</label>
            <label><input type="checkbox" value="spa"> Spa on site</label>
            <label><input type="checkbox" value="pool"> Pool</label>
            <label><input type="checkbox" value="value"> Smart value</label>
          </fieldset>
          <fieldset><legend>Good to know</legend>
            <p class="price-note">Filters apply to the curated preview set below. For the full live inventory of any destination, continue to the booking partner — your filters and dates travel with the search where the partner supports them.</p>
          </fieldset>
          <div class="map-panel" style="margin-top:16px;background-image:url('{IMG['paris']}')">
            <div class="map-pin">📍 Map view opens with live partner results — centred on your destination, pins on every curated stay.</div>
          </div>
        </aside>
        <div>
          <div class="sortbar">
            <b id="results-count">{len(STAYS)} curated stays</b>
            <span style="flex:1"></span>
            <label for="sort-by">Sort</label>
            <select id="sort-by">
              <option value="score">EverWard score</option>
              <option value="name">Name A–Z</option>
              <option value="recommended">Recommended</option>
            </select>
          </div>
          <div id="block-stays"><div id="results-list">{stays}</div></div>
          <div id="block-tours" hidden>
            <h2 style="margin-bottom:16px">Tours &amp; activities</h2>
            {acts}
          </div>
          <div id="block-partner" hidden>
            <div class="form-card">
              <span class="tag">Partner Booking</span>
              <h2 id="partner-title" style="margin-top:12px">Continue with our partner</h2>
              <p id="partner-copy">This service is booked live with our verified partner — live inventory, live pricing, secure payment on the partner's own platform, with your EverWard concierge attached to the trip.</p>
              <p style="display:flex;gap:10px;flex-wrap:wrap">
                <a class="btn btn-gold" id="partner-go" href="results.html">Continue to partner</a>
                <a class="btn btn-forest" href="concierge.html">Ask the concierge instead</a>
              </p>
              <p class="price-note">Prefer a human to arrange it? The 24/7 concierge desk books flights, cars, cruises, eSIMs and insurance for Circle members every day.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
(function(){{
  var q = new URLSearchParams(window.location.search);
  var type = q.get("type") || "stays";
  var stays = document.getElementById("block-stays");
  var tours = document.getElementById("block-tours");
  var partner = document.getElementById("block-partner");
  var filters = document.querySelector(".filters");
  var count = document.getElementById("results-count");
  function show(el, on){{ if (el) el.hidden = !on; }}
  if (type === "tours" || type === "events") {{
    show(stays, false); show(tours, true); show(partner, false);
    if (count) count.textContent = "{len(ACTIVITIES)} curated experiences";
    if (filters) filters.style.display = "none";
  }} else if (type !== "stays") {{
    show(stays, false); show(tours, false); show(partner, true);
    if (filters) filters.style.display = "none";
    if (count) count.textContent = "Partner booking";
    var names = {{flights: "Flights", cars: "Car rentals", cruises: "Cruises", esims: "Travel eSIMs", insurance: "Travel insurance"}};
    var title = document.getElementById("partner-title");
    if (title) title.textContent = (names[type] || "Partner booking") + " — continue with our partner";
    var go = document.getElementById("partner-go");
    var dest = q.get("dest") || "";
    if (go && window.EW_BUILD) {{
      var builders = {{flights: "flights", cars: "cars", cruises: "tours", esims: "esim", insurance: "insurance"}};
      var key = builders[type] || "stays";
      go.href = window.EW_BUILD[key]({{dest: dest, from: q.get("from") || "", inDate: q.get("in") || "", outDate: q.get("out") || "", adults: "2", rooms: "1"}});
      go.setAttribute("target", "_blank"); go.setAttribute("rel", "sponsored noopener");
      go.textContent = "Continue to partner";
    }}
  }}
}})();
</script>
"""
    page("results.html", "Search Results — EverWard Tours",
         "Curated stays, tours and partner booking results from the EverWard desk — live availability and pricing confirmed with verified travel partners.",
         "results.html", body, ld, 'data-page="results"')

# ---------------- page: asset detail ----------------

def build_asset():
    ld = {"@context": "https://schema.org", "@type": "Hotel",
          "name": "Caldera Crown Suites", "address": {"@type": "PostalAddress",
          "addressLocality": "Oia, Santorini", "addressCountry": "GR"},
          "starRating": {"@type": "Rating", "ratingValue": "5"},
          "aggregateRating": {"@type": "AggregateRating", "ratingValue": "9.7", "reviewCount": "3"}}
    reviews = [
        ("Amelia R. — United States", "★★★★★", "The plunge pool at sunset is exactly the photograph — and the EverWard desk had a bottle waiting because they knew it was our anniversary. The partner booking was seamless."),
        ("Kenji T. — Japan", "★★★★★", "Breakfast delivered to the terrace each morning, cave suite cool even in August. Airport transfer was waiting with our name spelled right — a small thing that says everything."),
        ("Sofia M. — Spain", "★★★★☆", "Steps everywhere (it is a caldera cliff), but the staff carried everything and the concierge re-timed our catamaran around the wind. Book the caldera view — nothing else compares."),
    ]
    rev_html = "".join(f"""<div class="review"><p class="who">{who}</p>
      <p class="stars" aria-label="Guest rating">{stars}</p><p>{text}</p></div>""" for who, stars, text in reviews)
    gallery = f"""<div class="gallery">
      <img class="g-main" src="{IMG['santorini']}" alt="Caldera Crown Suites — whitewashed cave suites above the Santorini caldera" loading="lazy">
      <img src="{IMG['villa']}" alt="Private terrace and plunge pool at the showcase suite" loading="lazy">
      <img src="{IMG['hotel_pool']}" alt="Infinity pool looking over the Aegean" loading="lazy">
      <img src="{IMG['hotel_room']}" alt="Cave suite bedroom with caldera-view window" loading="lazy">
      <img src="{IMG['spa']}" alt="In-suite spa treatment room" loading="lazy">
    </div>"""
    body = f"""<main>
  <section style="padding-top:34px">
    <div class="wrap">
      <p class="eyebrow">Santorini, Greece · Showcase Stay</p>
      <h1>Caldera Crown Suites</h1>
      <p class="lede">Cave suites carved into the Oia cliff, each with a private plunge pool facing the caldera. <span class="score"><span class="pill">9.7</span> EverWard score</span> · Oia, Santorini</p>
      {gallery}
      <div class="notice" style="margin:20px 0"><b>Showcase listing:</b> this page demonstrates the EverWard stay profile. Live availability, room inventory and final pricing are confirmed with our booking partner when you book — the desk verifies every showcase property in person or through a trusted local partner.</div>
      <div class="detail-layout">
        <div>
          <h2>About this stay</h2>
          <p>Twelve suites, no two alike, cut into the caldera cliff below Oia's marble lane. Mornings begin with breakfast delivered to your terrace; days end with the Aegean turning gold below your plunge pool. The property is adults-focused, steps-only (the cliff is the point), and run by a family team the EverWard desk has worked with for years.</p>
          <h3>Amenities</h3>
          <ul class="feature-list">
            <li>Private plunge pool in every suite</li>
            <li>Terrace breakfast, delivered daily</li>
            <li>In-suite spa treatments</li>
            <li>Caldera-view infinity pool</li>
            <li>Airport &amp; port transfers arranged</li>
            <li>Concierge-booked catamaran &amp; wine tours</li>
            <li>High-speed Wi-Fi &amp; workspace nook</li>
            <li>Laundry &amp; pressing, same day</li>
          </ul>
          <h3 style="margin-top:30px">Good to know</h3>
          <p>Oia's lanes are stepped and cobbled — pack light or let the porters (included) do the carrying. Sunset crowds gather in the village; your terrace watches the same sky in private. Children 12+ are welcomed by the property.</p>
          <h3 style="margin-top:30px">Guest reviews</h3>
          {rev_html}
        </div>
        <aside class="booking-widget" aria-label="Booking widget">
          <span class="tag">Book with Partner</span>
          <h3 style="margin-top:10px">Check your dates</h3>
          <p class="price-note">Live price and availability are shown by our booking partner — no payment is taken on this page.</p>
          <form id="booking-widget-form" data-stay="Caldera Crown Suites, Santorini">
            <div class="field"><label for="bw-in">Check-in</label><input id="bw-in" type="date" required></div>
            <div class="field"><label for="bw-out">Check-out</label><input id="bw-out" type="date" required></div>
            <div class="field"><label for="bw-guests">Guests</label>
              <select id="bw-guests"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></div>
            <div class="field"><label for="bw-room">Suite type</label>
              <select id="bw-room"><option>Caldera Cave Suite</option><option>Grand Plunge Pool Suite</option><option>Crown Two-Bedroom Residence</option></select></div>
            <button class="btn btn-gold" type="submit" style="width:100%">Continue — EverWard checkout</button>
          </form>
          <p class="price-note" style="margin-top:12px">Free cancellation on most partner rates · EverWard concierge attached to every booking · EverWard Rewards points earned.</p>
        </aside>
      </div>
    </div>
  </section>
</main>
"""
    page("asset.html", "Caldera Crown Suites, Santorini — EverWard Tours",
         "Showcase stay: cave suites with private plunge pools on the Oia caldera, Santorini — amenities, reviews and partner booking through EverWard Tours.",
         "results.html", body, ld)

# ---------------- pages: checkout / itinerary / success ----------------

def build_checkout():
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">EverWard Checkout</p>
      <h1>Review &amp; protect your booking</h1>
      <p class="lede">One last EverWard pass before the partner takes payment — check the details, choose your protection, then complete the booking securely with our partner.</p>
      <div class="detail-layout">
        <div>
          <div class="form-card">
            <h3>Lead traveller</h3>
            <div class="form-grid">
              <div class="field"><label for="co-name">Full name</label><input id="co-name" type="text" autocomplete="name" placeholder="As on passport"></div>
              <div class="field"><label for="co-email">Email</label><input id="co-email" type="email" autocomplete="email" placeholder="you@example.com"></div>
              <div class="field"><label for="co-phone">Phone (for day-of-travel updates)</label><input id="co-phone" type="tel" autocomplete="tel"></div>
              <div class="field"><label for="co-req">Requests for the property</label><input id="co-req" type="text" placeholder="High floor, anniversary, early arrival…"></div>
            </div>
            <p class="price-note">Traveller details are passed to the booking partner to hold your reservation — EverWard never stores card details.</p>
          </div>
          <div class="form-card" style="margin-top:22px">
            <h3>Choose your protection</h3>
            <label style="display:flex;gap:10px;padding:10px 0"><input type="radio" name="prot" checked>
              <span><b>Partner standard cover</b> — the cancellation terms of the rate you selected at the partner.</span></label>
            <label style="display:flex;gap:10px;padding:10px 0"><input type="radio" name="prot">
              <span><b>Add travel insurance</b> — medical, interruption and baggage cover quoted by our insurance partner before you pay. <a data-partner="insurance" href="https://safetywing.com/nomad-insurance/">See cover</a></span></label>
            <label style="display:flex;gap:10px;padding:10px 0"><input type="radio" name="prot">
              <span><b>EverWard Concierge Cover</b> — a human on call for the whole trip: rebooking help, disruption handling and 24/7 support. Included free for Circle Gold &amp; Crown members.</span></label>
          </div>
        </div>
        <aside class="booking-widget" aria-label="Booking summary">
          <span class="tag">Summary</span>
          <h3 id="co-stay" style="margin-top:10px">Your stay</h3>
          <p class="price-note" id="co-meta">Dates and party size carried from your search.</p>
          <table class="data" style="margin:14px 0">
            <tr><th>Price &amp; taxes</th><td>Shown live by the partner at the next step — the total you see there is the total you pay.</td></tr>
            <tr><th>EverWard fee</th><td>$0 — partners pay us; you never pay more for the concierge.</td></tr>
            <tr><th>Rewards</th><td>EverWard Rewards points earned on completion.</td></tr>
          </table>
          <a class="btn btn-gold" id="co-handoff" href="https://www.booking.com/" style="width:100%;justify-content:center">Complete booking at Booking.com</a>
          <p class="price-note" style="margin-top:12px">Payment is taken securely by the partner under their terms. Your EverWard itinerary and concierge cover activate the moment the partner confirms.</p>
        </aside>
      </div>
      <div class="notice" style="margin-top:26px"><b>What happens next:</b> 1) The partner confirms and takes payment. 2) Your confirmation lands in your inbox and your <a href="itinerary.html">EverWard itinerary</a>. 3) The concierge desk checks the booking by hand and flags anything that needs attention — before you ever pack.</div>
    </div>
  </section>
</main>
"""
    page("checkout.html", "Checkout — EverWard Tours",
         "Review your booking, choose your protection, and complete payment securely with EverWard's verified booking partner.",
         "results.html", body, None, 'data-page="checkout"')

def build_itinerary():
    days = [
        ("Day 1 — Arrive", "Athens → Santorini", "Morning flight to Santorini; private transfer to Oia. Sunset from your terrace; dinner in the village — the desk has booked the corner table."),
        ("Day 2 — The Caldera", "Catamaran day", "Late breakfast, then a catamaran circuit of the caldera: Red Beach, White Beach, hot springs, and dinner aboard as the sky turns."),
        ("Day 3 — The Island", "Akrotiri &amp; Santo Wines", "The buried city of Akrotiri with a private guide, then Assyrtiko tasting above the cliffs. Afternoon at leisure by your plunge pool."),
        ("Day 4 — Slow Morning", "Oia on foot", "The cliff path to Fira with a café stop in Imerovigli. Spa treatments in-suite at 4 p.m.; farewell dinner in a cave restaurant."),
        ("Day 5 — Onward", "Santorini → Athens", "Breakfast on the terrace, transfer to the airport, and the concierge stays on the thread until you land home."),
    ]
    items = "".join(f"""<li><p class="day">{day}</p><h3>{title}</h3><p>{text}</p></li>""" for day, title, text in days)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['santorini']}')">
    <div class="wrap"><p class="eyebrow">Sample Itinerary</p>
    <h1>Santorini, the EverWard way — 5 days</h1>
    <p class="lede">Every EverWard booking becomes a living itinerary like this one: timed, transferred, and watched over by the desk. This sample shows the format.</p></div>
  </section>
  <section>
    <div class="wrap" style="max-width:820px">
      <ul class="timeline">{items}</ul>
      <div class="notice"><b>Your version is live:</b> once a partner booking confirms, this page fills with your real flights, transfers, vouchers and the concierge thread — and updates itself when anything moves.</div>
      <p style="margin-top:22px"><a class="btn btn-gold" href="concierge.html">Have the desk build mine</a>
      <a class="btn btn-forest" href="destination-santorini.html">Read the Santorini guide</a></p>
    </div>
  </section>
</main>
"""
    page("itinerary.html", "Sample Itinerary: Santorini in 5 Days — EverWard Tours",
         "See how an EverWard itinerary reads: a five-day Santorini journey with transfers, tours and concierge cover, timed day by day.",
         "discover.html", body)

def build_success():
    body = f"""<main>
  <section>
    <div class="wrap" style="max-width:760px;text-align:center">
      <img src="assets/logo-mark.svg" alt="EverWard Tours emblem" style="height:96px;margin:0 auto 18px">
      <p class="eyebrow">Booking Confirmed</p>
      <h1>You're going. We have the ward from here.</h1>
      <p class="lede" style="margin-left:auto;margin-right:auto">This sample confirmation shows what lands in your inbox and your EverWard profile the moment a partner booking completes.</p>
      <div class="form-card" style="text-align:left;margin-top:26px">
        <table class="data">
          <tr><th>EverWard reference</th><td>EW-SAMPLE-0001 <span class="tag">Sample</span></td></tr>
          <tr><th>Stay</th><td>Caldera Crown Suites, Oia, Santorini — Grand Plunge Pool Suite</td></tr>
          <tr><th>Partner</th><td>Booking.com — partner confirmation follows in their email</td></tr>
          <tr><th>Concierge</th><td>Active — the desk has your trip on the board</td></tr>
          <tr><th>Rewards</th><td>Points post to EverWard Rewards after travel completes</td></tr>
        </table>
      </div>
      <p style="margin-top:24px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
        <a class="btn btn-gold" href="itinerary.html">View your itinerary</a>
        <a class="btn btn-forest" href="profile.html">Go to My EverWard</a>
      </p>
    </div>
  </section>
</main>
"""
    page("success.html", "Booking Confirmed — EverWard Tours",
         "Your EverWard booking is confirmed: reference, partner details, concierge cover and next steps.",
         "", body)

# ---------------- pages: accounts ----------------

AUTH_SCRIPTS = """
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
<script src="assets/ew-config.js"></script>
<script src="assets/ew-auth.js"></script>
"""

def build_register():
    body = f"""<main>
  <section>
    <div class="wrap" style="max-width:560px">
      <p class="eyebrow">EverWard Circle</p>
      <h1>Create your account</h1>
      <p class="lede">One account for bookings, itineraries, EverWard Rewards and the concierge thread. Your confirmation email arrives branded from EverWard Tours — confirm from your inbox to activate.</p>
      <div class="form-card">
        <div class="form-msg" id="reg-msg" role="status" aria-live="polite"></div>
        <form id="register-form" novalidate>
          <div class="field"><label for="reg-name">Full name</label>
            <input id="reg-name" name="full_name" type="text" autocomplete="name" required></div>
          <div class="field"><label for="reg-email">Email</label>
            <input id="reg-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="reg-pass">Password</label>
            <input id="reg-pass" name="password" type="password" autocomplete="new-password" required minlength="8"></div>
          <button class="btn btn-gold" id="reg-btn" type="submit" style="width:100%">Create Account</button>
        </form>
        <p class="price-note" style="text-align:center;margin-top:14px">Already a member? <a href="login.html">Sign in</a> · Membership tiers on the <a href="circle.html">Circle page</a>.</p>
      </div>
      <p class="price-note" style="margin-top:14px">Accounts are provided on the unified Solomon Kin platform. By registering you agree to the EverWard <a href="terms.html">terms</a> and <a href="privacy.html">privacy policy</a>.</p>
    </div>
  </section>
</main>
{AUTH_SCRIPTS}
<script>
(function () {{
  var form = document.getElementById("register-form");
  var msg = document.getElementById("reg-msg");
  var btn = document.getElementById("reg-btn");
  form.addEventListener("submit", function (e) {{
    e.preventDefault();
    var name = document.getElementById("reg-name").value.trim();
    var email = document.getElementById("reg-email").value.trim();
    var pass = document.getElementById("reg-pass").value;
    if (!window.EW_AUTH || !window.EW_AUTH.ready()) {{
      window.EW_AUTH && window.EW_AUTH.showMsg(msg, "err", "Registration is not connected yet — please try again shortly.");
      return;
    }}
    btn.disabled = true; btn.textContent = "Creating account…";
    window.EW_AUTH.signUp(name, email, pass).then(function (res) {{
      if (res.error) throw res.error;
      window.EW_AUTH.showMsg(msg, "ok", "Welcome to EverWard Circle, " + name.split(" ")[0] + ". Your confirmation email is on its way from EverWard Tours — confirm from your inbox to activate your account, then sign in.");
      form.reset();
    }}).catch(function (err) {{
      window.EW_AUTH.showMsg(msg, "err", "We could not create the account: " + (err.message || "please try again."));
    }}).finally(function () {{ btn.disabled = false; btn.textContent = "Create Account"; }});
  }});
}})();
</script>
"""
    page("register.html", "Join EverWard Circle — Create Your Account",
         "Create a free EverWard Tours account: bookings, itineraries, EverWard Rewards points and 24/7 concierge access in one place.",
         "register.html", body)

def build_login():
    body = f"""<main>
  <section>
    <div class="wrap" style="max-width:560px">
      <p class="eyebrow">Welcome Back</p>
      <h1>Sign in to EverWard</h1>
      <p class="lede">Your trips, points and concierge thread are waiting.</p>
      <div class="form-card">
        <div class="form-msg" id="login-msg" role="status" aria-live="polite"></div>
        <form id="login-form" novalidate>
          <div class="field"><label for="login-email">Email</label>
            <input id="login-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="login-pass">Password</label>
            <input id="login-pass" name="password" type="password" autocomplete="current-password" required></div>
          <button class="btn btn-gold" id="login-btn" type="submit" style="width:100%">Sign In</button>
        </form>
        <p class="price-note" style="text-align:center;margin-top:14px">New to EverWard? <a href="register.html">Create a free account</a>.</p>
      </div>
    </div>
  </section>
</main>
{AUTH_SCRIPTS}
<script>
(function () {{
  var form = document.getElementById("login-form");
  var msg = document.getElementById("login-msg");
  var btn = document.getElementById("login-btn");
  form.addEventListener("submit", function (e) {{
    e.preventDefault();
    var email = document.getElementById("login-email").value.trim();
    var pass = document.getElementById("login-pass").value;
    if (!window.EW_AUTH || !window.EW_AUTH.ready()) {{
      window.EW_AUTH && window.EW_AUTH.showMsg(msg, "err", "Sign-in is not connected yet — please try again shortly.");
      return;
    }}
    btn.disabled = true; btn.textContent = "Signing in…";
    window.EW_AUTH.signIn(email, pass).then(function (res) {{
      if (res.error) throw res.error;
      window.location.href = "profile.html";
    }}).catch(function (err) {{
      window.EW_AUTH.showMsg(msg, "err", "Sign-in failed: " + (err.message || "check your email and password."));
      btn.disabled = false; btn.textContent = "Sign In";
    }});
  }});
}})();
</script>
"""
    page("login.html", "Sign In — EverWard Tours",
         "Sign in to your EverWard Tours account for bookings, itineraries, rewards and concierge support.",
         "login.html", body)

def build_email_confirmed():
    body = f"""<main>
  <section>
    <div class="wrap" style="max-width:680px;text-align:center">
      <img src="assets/logo-mark.svg" alt="EverWard Tours emblem" style="height:92px;margin:0 auto 16px">
      <p class="eyebrow">Email Confirmed</p>
      <h1>Welcome to the Circle</h1>
      <p class="lede" style="margin-left:auto;margin-right:auto">Your EverWard account is confirmed and active. Sign in to see your trips, track EverWard Rewards, and open your concierge thread.</p>
      <p style="margin-top:22px"><a class="btn btn-gold" href="login.html">Sign in to EverWard</a>
      <a class="btn btn-forest" href="index.html">Start planning</a></p>
    </div>
  </section>
</main>
"""
    page("email-confirmed.html", "Email Confirmed — EverWard Tours",
         "Your EverWard Tours account email is confirmed. Sign in to manage bookings, rewards and concierge support.",
         "", body)

def build_profile():
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">My EverWard</p>
      <h1>Your travel dashboard</h1>
      <p class="lede">Bookings, rewards and settings in one place. <span class="tag">Preview data</span> — sample figures below show the member experience; your real trips appear here as partner bookings confirm.</p>
      <div class="grid grid-3" style="margin-bottom:26px">
        <div class="card"><div class="card-body"><span class="tag">Circle Tier</span><h3>Circle Gold</h3>
          <p class="meta">Member since 2027 · Renewal handled by the desk</p>
          <div class="card-foot"><a class="btn btn-forest btn-sm" href="circle.html">Compare tiers</a></div></div></div>
        <div class="card"><div class="card-body"><span class="tag">EverWard Rewards</span><h3>2,450 points</h3>
          <p class="meta">≈ $24.50 in travel credit at standard redemption</p>
          <div class="card-foot"><a class="btn btn-forest btn-sm" href="circle.html">How Rewards work</a></div></div></div>
        <div class="card"><div class="card-body"><span class="tag">Concierge</span><h3>Desk is open</h3>
          <p class="meta">24/7 · average first reply under 15 minutes</p>
          <div class="card-foot"><a class="btn btn-forest btn-sm" href="concierge.html">Message the desk</a></div></div></div>
      </div>
      <h2>Upcoming trips</h2>
      <div class="result-card" style="margin-top:14px">
        <img src="{IMG['santorini']}" alt="Santorini caldera — your upcoming trip" loading="lazy">
        <div class="card-body">
          <h3>Santorini, Greece — Caldera Crown Suites</h3>
          <p class="meta">Sample booking · Partner: Booking.com · Reference EW-SAMPLE-0001</p>
          <p>Five days on the caldera with catamaran and wine days built in. Transfers confirmed; the desk is watching your flight.</p>
          <div class="card-foot"><a class="btn btn-gold btn-sm" href="itinerary.html">Open itinerary</a>
          <a class="btn btn-forest btn-sm" href="success.html">View confirmation</a></div>
        </div>
      </div>
      <div class="grid grid-2" style="margin-top:26px">
        <div class="form-card">
          <h3>Profile settings</h3>
          <div class="field"><label for="pf-name">Full name</label><input id="pf-name" type="text" value="EverWard Traveller"></div>
          <div class="field"><label for="pf-home">Home airport</label><input id="pf-home" type="text" value="PHL — Philadelphia"></div>
          <div class="field"><label for="pf-pref">Travel style</label>
            <select id="pf-pref"><option>Luxury &amp; calm</option><option>Adventure-forward</option><option>Family first</option><option>Food-led</option></select></div>
          <p class="price-note">Settings save to your platform account when signed in.</p>
        </div>
        <div class="form-card">
          <h3>Account</h3>
          <p>Signed-in members manage bookings and rewards here. Your account lives on the unified Solomon Kin platform — one login across the family of brands.</p>
          <p style="display:flex;gap:10px;flex-wrap:wrap">
            <button class="btn btn-forest" id="signout-btn" type="button">Sign out</button>
            <a class="btn btn-gold" href="support.html">Account support</a>
          </p>
          <div class="form-msg" id="profile-msg" role="status" aria-live="polite"></div>
        </div>
      </div>
    </div>
  </section>
</main>
{AUTH_SCRIPTS}
<script>
(function () {{
  var btn = document.getElementById("signout-btn");
  var msg = document.getElementById("profile-msg");
  if (btn) btn.addEventListener("click", function () {{
    if (window.EW_AUTH && window.EW_AUTH.ready()) {{
      window.EW_AUTH.signOut().then(function () {{ window.location.href = "index.html"; }});
    }} else if (msg) {{
      msg.className = "form-msg show ok"; msg.textContent = "You are viewing the preview dashboard — sign in to connect your real account.";
    }}
  }});
}})();
</script>
"""
    page("profile.html", "My EverWard — Dashboard, Bookings & Rewards",
         "Your EverWard member dashboard: upcoming trips, EverWard Rewards points, Circle tier and account settings.",
         "profile.html", body)

def build_circle():
    tiers = [
        ("Circle", "Free", "forever", ["The weekly Circle letter — journeys worth your inbox",
          "Member partner pricing on stays, tours &amp; cars", "Itinerary builder &amp; trip board",
          "Earn 1 Rewards point per $1 of partner bookings"], False),
        ("Circle Gold", "$12", "per month · $120/yr", ["Everything in Circle",
          "Priority concierge, 7 a.m.–11 p.m. daily", "Earn 2 points per $1",
          "One free travel eSIM per trip (partner-provided)", "Late-checkout &amp; room requests handled by the desk"], True),
        ("Circle Crown", "$39", "per month · $390/yr", ["Everything in Gold",
          "24/7 dedicated concierge line &amp; named travel designer", "Earn 3 points per $1",
          "Private aviation desk access (EverWard Aviation)", "Annual travel-protection credit toward partner insurance",
          "VIP access &amp; events list — first refusal, always"], False),
    ]
    cards = ""
    for name, price, per, feats, hot in tiers:
        lis = "".join(f"<li>{f}</li>" for f in feats)
        style = ' style="border-color:var(--gold);border-width:2px"' if hot else ""
        badge = '<span class="tag">Most Chosen</span>' if hot else ""
        cards += f"""<article class="card"{style}><div class="card-body">
          {badge}<h3>{name}</h3>
          <p><span style="font-family:var(--serif);font-size:2rem;color:var(--forest)">{price}</span> <span class="meta">{per}</span></p>
          <ul class="feature-list" style="grid-template-columns:1fr">{lis}</ul>
          <div class="card-foot"><a class="btn {"btn-gold" if hot else "btn-forest"}" href="register.html">Join {name}</a></div>
          </div></article>"""
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['hotel']}')">
    <div class="wrap"><p class="eyebrow">EverWard Circle</p>
    <h1>Membership that travels with you</h1>
    <p class="lede">Circle is the membership; Rewards is the thank-you. Points on every partner booking, a concierge who knows your name, and tiers that scale from curious to Crown.</p></div>
  </section>
  <section>
    <div class="wrap">
      <div class="notice" style="margin-bottom:26px"><b>Founding rates:</b> Circle launches with the founding tiers below. Paid tiers are billed securely when membership billing opens — joining today starts with the free Circle account, and founding members keep these rates.</div>
      <div class="grid grid-3">{cards}</div>
      <h2 style="margin-top:48px">EverWard Rewards</h2>
      <div class="grid grid-3">
        <div class="card"><div class="card-body"><h3>Earn</h3><p>Points land automatically when a partner booking completes — stays, tours, cars and more, at your tier's rate.</p></div></div>
        <div class="card"><div class="card-body"><h3>Hold</h3><p>Points live on your platform account across the Solomon Kin family — one balance, visible in <a href="profile.html">My EverWard</a>.</p></div></div>
        <div class="card"><div class="card-body"><h3>Spend</h3><p>Redeem against future partner bookings, concierge services and Circle upgrades. Points never expire while your account is active.</p></div></div>
      </div>
    </div>
  </section>
</main>
"""
    page("circle.html", "EverWard Circle — Membership & Rewards",
         "EverWard Circle membership tiers and EverWard Rewards: points on every partner booking, priority concierge and Crown-level travel design.",
         "circle.html", body)

# ---------------- pages: sectors ----------------

def build_sectors():
    pop = {d["slug"]: d for d in DESTINATIONS}
    cards = "".join(f"""<article class="card">
      <img class="card-img" src="{IMG[s['img']]}" alt="{html.escape(s['alt'])}" loading="lazy">
      <div class="card-body"><span class="tag">{s['tag']}</span><h3>{s['name']}</h3><p>{s['intro']}</p>
      <div class="card-foot"><a class="btn btn-forest btn-sm" href="sector-{s['slug']}.html">Enter the sector</a></div>
      </div></article>""" for s in SECTORS)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['traveler']}')">
    <div class="wrap"><p class="eyebrow">Sectors</p><h1>Travel, by intention</h1>
    <p class="lede">Six sectors, one standard: every journey hand-built, partner-verified and concierge-covered. Choose the intention — the desk builds the trip.</p></div>
  </section>
  <section><div class="wrap"><div class="grid grid-3">{cards}</div></div></section>
</main>
"""
    page("sectors.html", "Sectors — Luxury, Family, Adventure, Cultural, Wellness, Culinary | EverWard Tours",
         "EverWard's six travel sectors: Luxury Escapes, Family Getaways, Adventure Tours, Cultural Tours, Wellness Retreats and Culinary Tours.",
         "sectors.html", body)
    for s in SECTORS:
        dest_cards = "".join(dest_card(pop[slug]) for slug in s["dests"])
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG[s['img']]}')">
    <div class="wrap"><p class="eyebrow">Sector · {s['tag']}</p><h1>{s['name']}</h1>
    <p class="lede">{s['intro']}</p></div>
  </section>
  <section><div class="wrap">
    <h2>The EverWard standard for {s['name'].lower()}</h2>
    <ul class="feature-list">{pts}</ul>
    <h2 style="margin-top:44px">Where this sector shines</h2>
    <div class="grid grid-3">{dest_cards}</div>
    <div class="notice" style="margin-top:30px"><b>Start with a conversation:</b> tell the desk the occasion, the dates and the budget shape — {s['name'].lower()} are designed, not searched. <a href="concierge.html">Talk to the concierge</a> or <a href="results.html?type=tours">browse tours &amp; activities</a>.</div>
  </div></section>
</main>
"""
        page(f"sector-{s['slug']}.html", f"{s['name']} — EverWard Tours",
             f"{s['name']} with EverWard Tours: {s['intro'][:140]}",
             "sectors.html", body)

# ---------------- pages: destinations / discover / guide ----------------

def destination_body(d):
    exps = "".join(f"<li>{e}</li>" for e in d["experiences"])
    others = [x for x in DESTINATIONS if x["slug"] != d["slug"]][:3]
    cross = "".join(dest_card(o) for o in others)
    return f"""<main>
  <section class="hero hero-compact" style="background-image:url('{U(d['img'], 2000)}')">
    <div class="wrap"><p class="eyebrow">Destination Guide · {d['country']}</p>
    <h1>{d['name']}</h1>
    <p class="lede">{d['blurb']}</p>
    <p style="display:flex;gap:10px;flex-wrap:wrap">
      <a class="btn btn-gold" data-partner="stays" data-dest="{d['name']}" href="https://www.booking.com/">Find stays in {d['name']}</a>
      <a class="btn btn-ghost" data-partner="tours" data-dest="{d['name']}" href="https://www.viator.com/">Tours &amp; activities</a>
    </p></div>
  </section>
  <section><div class="wrap">
    <div class="detail-layout">
      <div>
        <h2>The EverWard read on {d['name']}</h2>
        <p>{d['intro']}</p>
        <h3 style="margin-top:26px">Signature experiences</h3>
        <ul class="feature-list" style="grid-template-columns:1fr">{exps}</ul>
        <h3 style="margin-top:26px">Where you'll stay</h3>
        <p>{d['stays_note']}</p>
        <p><a class="btn btn-forest" href="results.html?type=stays&amp;dest={d['name']}">See curated stays</a>
        <a class="btn btn-forest" href="concierge.html">Plan with the concierge</a></p>
      </div>
      <aside class="booking-widget" aria-label="Destination facts">
        <span class="tag">Field Facts</span>
        <table class="data" style="margin-top:14px">
          <tr><th>Best season</th><td>{d['season']}</td></tr>
          <tr><th>Language</th><td>{d['language']}</td></tr>
          <tr><th>Currency</th><td>{d['currency']}</td></tr>
          <tr><th>Getting there</th><td>{d['getting']}</td></tr>
          <tr><th>EverWard score</th><td>{d['score']} / 10 — desk-curated</td></tr>
        </table>
        <p class="price-note" style="margin-top:12px">Stay connected from landing: <a data-partner="esim" href="https://www.airalo.com/">travel eSIMs</a> · Protected: <a data-partner="insurance" href="https://safetywing.com/nomad-insurance/">travel insurance</a></p>
      </aside>
    </div>
    <h2 style="margin-top:48px">Keep exploring</h2>
    <div class="grid grid-3">{cross}</div>
  </div></section>
</main>
"""

def build_destinations():
    for d in DESTINATIONS:
        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList",
              "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Destination Guides", "item": BASE + "/guide.html"},
                  {"@type": "ListItem", "position": 3, "name": d["name"], "item": BASE + f"/destination-{d['slug']}.html"}]}
        page(f"destination-{d['slug']}.html",
             f"{d['name']} Travel Guide — Stays, Tours & Concierge | EverWard Tours",
             f"EverWard's {d['name']} guide: when to go, where to stay, signature experiences and concierge-planned journeys. {d['blurb'][:110]}",
             "guide.html", destination_body(d), ld)
    discover_six = [d for d in DESTINATIONS if d["slug"] in
                    ("santorini", "kyoto", "machu-picchu", "cape-town", "reykjavik", "bali")]
    cards = "".join(dest_card(d) for d in discover_six)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['northern']}')">
    <div class="wrap"><p class="eyebrow">Discover</p><h1>Six journeys the desk can't stop talking about</h1>
    <p class="lede">Santorini's caldera, Kyoto's temples, Machu Picchu's citadel, Cape Town's mountain, Reykjavík's auroras and Bali's green heart — the EverWard Discover collection.</p></div>
  </section>
  <section><div class="wrap"><div class="grid grid-3">{cards}</div>
    <div class="notice" style="margin-top:30px"><b>Discover is a starting point, not a fence.</b> The desk plans 100+ destinations through our partner network — <a href="guide.html">browse all destination guides</a> or <a href="concierge.html">ask for yours</a>.</div>
  </div></section>
</main>
"""
    page("discover.html", "Discover — Santorini, Kyoto, Machu Picchu, Cape Town, Reykjavík, Bali | EverWard Tours",
         "The EverWard Discover collection: six signature destinations with guides, curated stays and concierge-planned journeys.",
         "discover.html", body)
    all_cards = "".join(dest_card(d) for d in DESTINATIONS)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['airport']}')">
    <div class="wrap"><p class="eyebrow">Destination Guides</p><h1>Read before you roam</h1>
    <p class="lede">Field guides written the EverWard way: the honest season, the right neighbourhood, the experiences that earn their day — and a concierge who has sequenced it all before.</p></div>
  </section>
  <section><div class="wrap"><div class="grid grid-3">{all_cards}</div></div></section>
</main>
"""
    page("guide.html", "Destination Guides — EverWard Tours",
         "EverWard destination guides: Paris, Maldives, Tokyo, Santorini, Kyoto, Machu Picchu, Cape Town, Reykjavík and Bali — seasons, stays and signature experiences.",
         "guide.html", body)

# ---------------- pages: concierge / partners / extranet ----------------

def build_concierge():
    services = [
        ("Flights", "flight", "Routings chosen like a traveller, not an algorithm — sane layovers, protected connections, and rebooking help when the day moves."),
        ("Hotels", "hotel_lobby", "The right room in the right neighbourhood, with requests (quiet floor, early arrival, the view) made by a human who is known to the property."),
        ("Ground Transport", "car", "Airport transfers, private drivers and day charters through verified partners — met on time, with your name spelled right."),
        ("eSIM & Connectivity", "phone", "Land connected. The desk sets up partner eSIMs before you fly, so maps, messages and the concierge thread work from the gate."),
        ("Protection & Insurance", "desk", "Cover matched to the trip — medical, interruption, baggage — quoted by our insurance partners and explained in plain language."),
        ("VIP Access & Events", "yacht", "Sold-out tables, after-hours entries, box seats and the lists that don't take public bookings — asked for properly, through the desk's relationships."),
        ("Dining & Experiences", "culinary", "Chef's counters, market walks, private tastings: the reservations that make a trip, secured before you land."),
    ]
    cards = "".join(f"""<article class="card"><img class="card-img" src="{IMG[img]}" alt="{name} — EverWard concierge service" loading="lazy">
      <div class="card-body"><h3>{name}</h3><p>{text}</p></div></article>""" for name, img, text in services[:6])
    cards += f"""<article class="card"><img class="card-img" src="{IMG[services[6][1]]}" alt="Dining and experiences — EverWard concierge service" loading="lazy">
      <div class="card-body"><h3>{services[6][0]}</h3><p>{services[6][2]}</p></div></article>
      <article class="card"><div class="card-body"><span class="tag">24/7</span><h3>While You Travel</h3>
      <p>Disruption is when the ward matters. Missed connections, closed roads, a passport problem at midnight — one message reaches a human who owns the problem until you're moving.</p>
      <div class="card-foot"><a class="btn btn-gold btn-sm" href="#request">Open a request</a></div></div></article>"""
    faqs = [
        ("How fast does the concierge reply?", "During planning, within one business day — usually much faster. While you are travelling, the desk is staffed 24/7 and urgent messages are answered in minutes."),
        ("What does the concierge cost?", "Concierge help is included with partner bookings made through EverWard. Standalone planning for trips booked elsewhere is a Circle Gold and Crown benefit."),
        ("Can the desk book things partners don't list?", "Often, yes — restaurants, local operators and venues the desk knows directly. If we can't book it, we'll tell you plainly and point you to who can."),
        ("Do you handle changes and cancellations?", "We coordinate them with the partner who holds your booking and stay on the thread until it's resolved. Partner terms govern refunds; we make sure they're applied fairly."),
    ]
    faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['hotel']}')">
    <div class="wrap"><p class="eyebrow">Concierge — 24/7</p><h1>A human, on call, for the whole journey</h1>
    <p class="lede">The EverWard concierge desk plans, books and troubleshoots across every service we offer. One thread, one team, from first click to final boarding — and beyond, until you're home.</p></div>
  </section>
  <section><div class="wrap">
    <div class="grid grid-3">{cards}</div>
    <div class="detail-layout" style="margin-top:48px">
      <div>
        <h2>How it works</h2>
        <ul class="timeline">
          <li><p class="day">Step 1</p><h3>Tell us the shape of the trip</h3><p>Dates, party, budget shape and the feeling you're after — two minutes on the form, or start from any search on the site.</p></li>
          <li><p class="day">Step 2</p><h3>The desk builds &amp; books</h3><p>You receive a single itinerary with partner bookings, transfers and experiences sequenced — reviewed by a human before it reaches you.</p></li>
          <li><p class="day">Step 3</p><h3>Travel with the ward up</h3><p>The desk watches the trip, flags disruptions early, and answers around the clock while you're away.</p></li>
        </ul>
        <h2 style="margin-top:34px">Concierge questions</h2>
        {faq_html}
      </div>
      <aside class="booking-widget" id="request">
        <span class="tag">Request Form</span>
        <h3 style="margin-top:10px">Ask the desk</h3>
        <p class="price-note">Composes an email to the concierge desk — nothing is booked until a human confirms it with you.</p>
        <form data-mailto="infobus@solomonkinllc.com" data-subject="EverWard Concierge Request">
          <div class="form-msg" role="status" aria-live="polite"></div>
          <div class="field"><label>Your name</label><input name="Name" type="text" required></div>
          <div class="field"><label>Reply email</label><input name="Email" type="email" required></div>
          <div class="field"><label>Service</label>
            <select name="Service"><option>Full trip planning</option><option>Flights</option><option>Hotels</option>
            <option>Ground transport</option><option>eSIM &amp; connectivity</option><option>Protection &amp; insurance</option>
            <option>VIP access &amp; events</option><option>Dining &amp; experiences</option><option>Private aviation</option></select></div>
          <div class="field"><label>Destination &amp; dates</label><input name="Destination and dates" type="text" placeholder="Kyoto — Oct 12–19"></div>
          <div class="field"><label>What do you need?</label><textarea name="Request" rows="4" required></textarea></div>
          <button class="btn btn-gold" type="submit" style="width:100%">Send to the desk</button>
        </form>
      </aside>
    </div>
  </div></section>
</main>
"""
    page("concierge.html", "Concierge — 24/7 Travel Desk | EverWard Tours",
         "EverWard's 24/7 concierge: flights, hotels, ground transport, eSIMs, insurance, VIP access and dining — one human desk for the whole journey.",
         "concierge.html", body, ld)

def build_partners():
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['hotel_lobby']}')">
    <div class="wrap"><p class="eyebrow">Partners</p><h1>Put your property on the ward</h1>
    <p class="lede">EverWard travellers arrive pre-sold on quality: fewer, better guests, briefed by a concierge who knows your property. Join the verified partner network.</p></div>
  </section>
  <section><div class="wrap">
    <div class="grid grid-3">
      <div class="card"><div class="card-body"><h3>Who joins</h3><p>Hotels and villas, tour and activity operators, transfer and charter providers, venues and experience hosts — independent gems and groups alike.</p></div></div>
      <div class="card"><div class="card-body"><h3>What you get</h3><p>Curated placement in destination guides and sectors, concierge referrals, and travellers whose expectations were set honestly — by us, before they arrive.</p></div></div>
      <div class="card"><div class="card-body"><h3>How it works</h3><p>Apply below. The partner desk verifies your business, agrees commercial terms in a written partner agreement, and provisions your <a href="extranet.html">Partner Extranet</a> account.</p></div></div>
    </div>
    <div class="detail-layout" style="margin-top:44px">
      <div>
        <h2>The verification standard</h2>
        <ul class="feature-list" style="grid-template-columns:1fr">
          <li>Registered business, licensed where your category requires it</li>
          <li>Real support channel with published response standards</li>
          <li>Honest inventory — photography and descriptions that match reality</li>
          <li>Guest-first resolution when something goes wrong</li>
        </ul>
        <p>Distribution partners (Booking.com, Expedia, Viator, GetYourGuide and others) list through their own programmes; direct EverWard partners contract with the desk. Either way, the standard is the same.</p>
      </div>
      <aside class="booking-widget">
        <span class="tag">Application</span>
        <h3 style="margin-top:10px">Become a partner</h3>
        <p class="price-note">Composes an email to the partner desk. No fees to apply; commercial terms are agreed in writing before any listing goes live.</p>
        <form data-mailto="infobus@solomonkinllc.com" data-subject="EverWard Partner Application">
          <div class="form-msg" role="status" aria-live="polite"></div>
          <div class="field"><label>Business name</label><input name="Business" type="text" required></div>
          <div class="field"><label>Contact name &amp; email</label><input name="Contact" type="text" required></div>
          <div class="field"><label>Category</label>
            <select name="Category"><option>Hotel / villa / stay</option><option>Tour / activity operator</option>
            <option>Transfers / ground transport</option><option>Venue / experience</option><option>Charter / aviation</option><option>Other travel service</option></select></div>
          <div class="field"><label>Location &amp; website</label><input name="Location and website" type="text"></div>
          <div class="field"><label>Tell us about the experience</label><textarea name="About" rows="4"></textarea></div>
          <button class="btn btn-gold" type="submit" style="width:100%">Apply to the partner desk</button>
        </form>
      </aside>
    </div>
  </div></section>
</main>
"""
    page("partners.html", "Become a Partner — EverWard Tours",
         "Join EverWard's verified partner network: hotels, tour operators, transport and experience providers — curated placement and concierge referrals.",
         "partners.html", body)

def build_extranet():
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">Partner Extranet</p>
      <h1>The partner desk, online</h1>
      <p class="lede">Extranet accounts are provisioned by the EverWard partner desk when a partner agreement is signed — inventory, rates, availability and EverWard referral bookings live here.</p>
      <div class="grid grid-2">
        <div class="form-card">
          <h3>Partner sign in</h3>
          <div class="form-msg" id="ex-msg" role="status" aria-live="polite"></div>
          <form id="extranet-form" novalidate>
            <div class="field"><label for="ex-email">Partner email</label><input id="ex-email" type="email" autocomplete="username"></div>
            <div class="field"><label for="ex-pass">Password</label><input id="ex-pass" type="password" autocomplete="current-password"></div>
            <button class="btn btn-gold" type="submit" style="width:100%">Sign in to the Extranet</button>
          </form>
          <p class="price-note" style="margin-top:12px">No account yet? Extranet access is issued with your partner agreement — <a href="partners.html">apply to become a partner</a>.</p>
        </div>
        <div class="form-card">
          <h3>Inside the Extranet</h3>
          <ul class="feature-list" style="grid-template-columns:1fr">
            <li>Inventory, rates &amp; availability management</li>
            <li>EverWard referral bookings &amp; guest notes</li>
            <li>Concierge messages on your bookings</li>
            <li>Statements &amp; commission reporting</li>
            <li>Content desk — photography &amp; listing review</li>
          </ul>
        </div>
      </div>
    </div>
  </section>
</main>
<script>
document.getElementById("extranet-form").addEventListener("submit", function (e) {{
  e.preventDefault();
  var m = document.getElementById("ex-msg");
  m.className = "form-msg show err";
  m.textContent = "Extranet accounts are provisioned individually by the partner desk. If your agreement is signed and you need access restored, contact the partner desk via the Partners page.";
}});
</script>
"""
    page("extranet.html", "Partner Extranet — EverWard Tours",
         "EverWard Partner Extranet: inventory, rates, referral bookings and statements for verified EverWard partners.",
         "extranet.html", body)

# ---------------- pages: aviation / fleet ----------------

def build_aviation():
    jets = [
        ("EverWard One", "Light Jet", "6–8 passengers", "Regional &amp; continental hops — city pairs, island runs and same-day returns, with the desk handling ground transfers at both ends.", "jet"),
        ("EverWard Sovereign", "Midsize Jet", "8–10 passengers", "Coast-to-coast range and a stand-up cabin — the working jet for family offices, artists on tour and teams that travel together.", "flight"),
        ("EverWard Crown", "Heavy Jet", "12–16 passengers", "Intercontinental legs with a full cabin crew, lie-flat seating and dining service — the flagship of the EverWard fleet programme.", "yacht"),
    ]
    cards = "".join(f"""<article class="card"><img class="card-img" src="{IMG[img]}" alt="{name} — {cls} charter aircraft" loading="lazy">
      <div class="card-body"><span class="tag">{cls}</span><h3>{name}</h3>
      <p class="meta">{pax}</p><p>{text}</p>
      <div class="card-foot"><a class="btn btn-forest btn-sm" href="#charter">Request this class</a></div></div></article>"""
                    for name, cls, pax, text, img in jets)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['jet']}')">
    <div class="wrap"><p class="eyebrow">EverWard Aviation</p><h1>Private aviation, on the ward</h1>
    <p class="lede">Charter arranged through licensed, verified operators and wrapped in the EverWard standard: one itinerary, protected pricing, and ground handling at both ends.</p></div>
  </section>
  <section><div class="wrap">
    <div class="grid grid-3">{cards}</div>
    <div class="notice" style="margin-top:28px"><b>How EverWard Aviation works:</b> EverWard is a charter desk, not an air carrier. Flights are operated by licensed charter operators under their own certificates; the desk sources the aircraft, verifies the operator, and manages the journey around the flight. Quotes are all-in and confirmed in writing before you commit.</div>
    <div class="detail-layout" style="margin-top:40px">
      <div>
        <h2>Why charter with the desk</h2>
        <ul class="feature-list" style="grid-template-columns:1fr">
          <li>Operator &amp; aircraft verification on every quote</li>
          <li>All-in written pricing — no post-flight surprises</li>
          <li>Ground transfers, catering &amp; concierge stitched in</li>
          <li>Empty-leg alerts for Circle Crown members</li>
        </ul>
      </div>
      <aside class="booking-widget" id="charter">
        <span class="tag">Charter Request</span>
        <h3 style="margin-top:10px">Request a quote</h3>
        <p class="price-note">Composes an email to the aviation desk — quotes are confirmed by a human, in writing.</p>
        <form data-mailto="infobus@solomonkinllc.com" data-subject="EverWard Aviation Charter Request">
          <div class="form-msg" role="status" aria-live="polite"></div>
          <div class="field"><label>Your name &amp; email</label><input name="Contact" type="text" required></div>
          <div class="field"><label>Aircraft class</label>
            <select name="Aircraft class"><option>EverWard One — Light Jet (6–8)</option>
            <option>EverWard Sovereign — Midsize (8–10)</option><option>EverWard Crown — Heavy (12–16)</option>
            <option>Advise me</option></select></div>
          <div class="field"><label>Route &amp; dates</label><input name="Route and dates" type="text" placeholder="Philadelphia → Miami — Mar 4, return Mar 7"></div>
          <div class="field"><label>Passengers &amp; notes</label><textarea name="Passengers and notes" rows="3"></textarea></div>
          <button class="btn btn-gold" type="submit" style="width:100%">Request charter quote</button>
        </form>
      </aside>
    </div>
  </div></section>
</main>
"""
    page("aviation.html", "Private Aviation — EverWard One, Sovereign & Crown | EverWard Tours",
         "EverWard Aviation: private jet charter in three classes — One (light, 6–8), Sovereign (midsize, 8–10) and Crown (heavy, 12–16) — arranged through licensed operators.",
         "aviation.html", body)

def build_fleet():
    classes = [
        ("Executive Sedan", "1–3 guests", "Airport transfers and city days — the quiet default of the EverWard ground programme."),
        ("Luxury SUV", "1–6 guests", "Space for family and luggage; car seats fitted on request, confirmed in writing."),
        ("Group Van &amp; Sprinter", "7–14 guests", "Weddings, crews and multi-generational groups — one vehicle, one driver, no splitting the party."),
        ("Chauffeur by the Day", "Your schedule", "A driver and car at your disposal — roadshows, wine country, and days with five stops and no parking problems."),
    ]
    cards = "".join(f"""<article class="card"><div class="card-body"><span class="tag">{pax}</span>
      <h3>{name}</h3><p>{text}</p>
      <div class="card-foot"><a class="btn btn-forest btn-sm" href="concierge.html">Book via concierge</a></div></div></article>"""
                    for name, pax, text in classes)
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['car']}')">
    <div class="wrap"><p class="eyebrow">Ground Fleet</p><h1>The EverWard ground fleet</h1>
    <p class="lede">Transfers and chauffeur services through verified local partners in every EverWard destination — met on time, priced in advance, and watched by the desk.</p></div>
  </section>
  <section><div class="wrap">
    <div class="grid grid-2">{cards}</div>
    <div class="notice" style="margin-top:28px"><b>The fleet standard:</b> licensed and insured local operators, professional drivers, flight-tracked pickups (we adjust when your plane doesn't), and a name board spelled the way you spell it. Self-drive instead? <a data-partner="cars" href="https://www.discovercars.com/">Compare rental cars with our partner</a>.</div>
  </div></section>
</main>
"""
    page("fleet.html", "Ground Fleet — Transfers & Chauffeurs | EverWard Tours",
         "EverWard's ground fleet programme: executive sedans, luxury SUVs, group vans and by-the-day chauffeurs through verified local partners.",
         "fleet.html", body)

# ---------------- pages: about / media / glossary / banner / support ----------------

def build_about():
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": "About EverWard Tours",
          "url": BASE + "/about.html", "about": ORG_LD}
    body = f"""<main>
  <section class="hero hero-compact" style="background-image:url('{IMG['traveler']}')">
    <div class="wrap"><p class="eyebrow">About EverWard</p><h1>A ward for the world's travellers</h1>
    <p class="lede">"Every trip is hand-built around a protected budget, verified partners, and human support that stays with you from first click to final boarding." That sentence is the whole company.</p></div>
  </section>
  <section><div class="wrap">
    <div class="grid grid-2" style="align-items:start">
      <div>
        <h2>Why we exist</h2>
        <p>Travel booking got very good at selling and very bad at standing behind what it sold. Prices moved at the last step, listings didn't match the photographs, and when a flight cancelled at midnight, the traveller was alone with a chatbot. EverWard Tours was built to put a ward — a guard — back around the journey.</p>
        <p>We curate stays, flights, cars, tours, cruises, events, connectivity and protection through verified partners, then attach a human concierge to every trip. The partners handle inventory and payment on their own battle-tested platforms; EverWard handles judgement, sequencing and support. You get the scale of the world's largest travel networks with a desk that knows your name.</p>
        <h3 style="margin-top:24px">How we make money — plainly</h3>
        <p>Partners pay EverWard a commission on completed bookings. You pay the partner's price — never a markup for the concierge. Membership (EverWard Circle) funds the deeper services: dedicated designers, aviation desk access and priority support.</p>
      </div>
      <div>
        <h2>The EverWard standard</h2>
        <ul class="feature-list" style="grid-template-columns:1fr">
          <li><b>Protected budgets</b> — totals surfaced early; moving prices flagged, never buried</li>
          <li><b>Verified partners</b> — every route to booking runs through a partner with a real support channel</li>
          <li><b>Human support</b> — a 24/7 concierge desk while you travel</li>
          <li><b>Honest curation</b> — scores are ours, listings are checked, showcase content is labelled as showcase</li>
          <li><b>One itinerary</b> — every element in a single, living trip file</li>
        </ul>
        <div class="form-card" style="margin-top:22px">
          <span class="tag">Our Family</span>
          <h3 style="margin-top:10px">Part of the Solomon Kin family</h3>
          <p>EverWard Tours is a member of the Solomon Kin family of brands and is listed in the <a href="https://kinyellow.com/">Kin Yellow</a> directory. Our sister brand <a href="https://gcjcoffee.com/">Global Citizen Joe</a> — coffee for the road — shares our belief that journeys are stories. You'll find the family in the band at the foot of every page.</p>
        </div>
      </div>
    </div>
  </div></section>
</main>
"""
    page("about.html", "About EverWard Tours — Travel Well. Travel Protected.",
         "About EverWard Tours: a curated travel marketplace and 24/7 concierge built around protected budgets, verified partners and human support.",
         "about.html", body, ld)

def build_media():
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">Media &amp; Press</p>
      <h1>EverWard in the world</h1>
      <p class="lede">Brand assets, the boilerplate, and a direct line to the desk for journalists and producers.</p>
      <div class="grid grid-2" style="align-items:start">
        <div class="form-card">
          <h3>Brand assets</h3>
          <p>The EverWard emblem — a gold crown above a warded shield, compass star at its heart — expresses the brand in one mark: luxury, protection, direction.</p>
          <ul class="feature-list" style="grid-template-columns:1fr">
            <li><a href="assets/logo.svg">Primary logo (SVG, for light backgrounds)</a></li>
            <li><a href="assets/logo-light.svg">Reversed logo (SVG, for dark backgrounds)</a></li>
            <li><a href="assets/logo-mark.svg">Emblem only (SVG)</a></li>
            <li><a href="assets/logo-mark-512.png">Emblem (PNG, 512px)</a></li>
            <li><a href="assets/og-image.jpg">Social card (JPG, 1200×630)</a></li>
          </ul>
          <p class="price-note">Brand colours — Forest #0B3D2E · Deep Green #082e22 · Gold #C6A664 · Cream #F6F1E7 · Charcoal #16211c. Type: Playfair Display &amp; Inter.</p>
        </div>
        <div class="form-card">
          <h3>Boilerplate</h3>
          <p><i>EverWard Tours (everwardtours.com) is a curated travel marketplace and concierge. Travellers plan and book stays, flights, cars, tours, cruises, events, eSIMs and travel protection through verified partners, while EverWard's 24/7 concierge desk hand-builds each trip around a protected budget and stays with the traveller from first click to final boarding. Its membership programme, EverWard Circle, and points programme, EverWard Rewards, reward travellers across the Solomon Kin family of brands. Tagline: "Travel Well. Travel Protected."</i></p>
          <h3 style="margin-top:20px">Press contact</h3>
          <p>Media enquiries compose directly to the EverWard desk:</p>
          <p><a class="btn btn-gold" href="mailto:infobus@solomonkinllc.com?subject=EverWard%20Press%20Enquiry">Email the press desk</a></p>
        </div>
      </div>
    </div>
  </section>
</main>
"""
    page("media.html", "Media & Press — EverWard Tours",
         "EverWard Tours press room: brand assets, logo downloads, brand colours and boilerplate, plus the press contact.",
         "media.html", body)

def build_glossary():
    terms = [
        ("Affiliate partner", "A travel company (hotel platform, tour marketplace, airline network) that fulfils bookings EverWard routes to it, and pays EverWard a commission. The traveller pays the partner's normal price."),
        ("All-in / protected price", "A trip total built with taxes, fees, transfers and known extras surfaced up front — the EverWard standard for every quote."),
        ("Blackout dates", "Dates on which a fare, rate or reward cannot be used — common around holidays and major events."),
        ("Circle", "EverWard's membership programme: Circle (free), Circle Gold and Circle Crown tiers."),
        ("Concierge desk", "EverWard's human support team — planning help before travel and 24/7 assistance during it."),
        ("Curated score", "EverWard's own editorial rating of a stay or experience (of 10), based on desk checks and traveller reports. It is our opinion, labelled as such."),
        ("eSIM", "A digital SIM that gives your phone local data abroad without swapping a physical card — set up before you fly."),
        ("Half board / full board", "Hotel meal plans: half board is breakfast plus one main meal; full board adds the third."),
        ("Hub & spoke itinerary", "A trip built around one base with day trips radiating out — fewer hotel changes, deeper local knowledge."),
        ("Layover protection", "Itinerary design (and, where chosen, insurance) that keeps a missed connection from unravelling the whole trip."),
        ("Net rate", "The wholesale price a property gives a partner before the partner's margin — the basis of many partner commissions."),
        ("Open-jaw ticket", "A flight booking that arrives in one city and departs from another — the traveller covers the middle overland, by design."),
        ("Rack rate", "A hotel's published full price before any discount — rarely the price anyone should pay."),
        ("Rewards point", "EverWard Rewards currency: earned on completed partner bookings, redeemed against future travel and services."),
        ("Sector", "An EverWard travel category organised by intention: Luxury, Family, Adventure, Cultural, Wellness, Culinary."),
        ("Shoulder season", "The weeks just outside peak season — often the best balance of weather, price and breathing room."),
        ("Showcase listing", "A demonstration property page on EverWard, clearly labelled, showing the full stay profile format. Live inventory is confirmed with the booking partner."),
        ("Voucher", "The partner-issued confirmation document for a booked service — carried in your EverWard itinerary."),
    ]
    rows = "".join(f"<tr><th style=\"width:26%\">{t}</th><td>{d}</td></tr>" for t, d in terms)
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">Travel Glossary</p>
      <h1>The EverWard codex</h1>
      <p class="lede">The words of travel, defined the way the desk uses them — including the EverWard terms you'll meet across the site.</p>
      <table class="data">{rows}</table>
    </div>
  </section>
</main>
"""
    page("glossary.html", "Travel Glossary — EverWard Tours",
         "EverWard's travel glossary: industry and EverWard terms defined plainly — from affiliate partners and protected prices to sectors and shoulder seasons.",
         "glossary.html", body)

def build_banner():
    body = f"""<main>
  <section class="hero" style="background-image:url('{IMG['hero_beach']}')">
    <div class="wrap" style="text-align:center">
      <img src="assets/logo-mark.svg" alt="EverWard Tours emblem" style="height:110px;margin:0 auto 14px">
      <p class="eyebrow">The Crown Standard — Now Boarding</p>
      <h1 style="margin-left:auto;margin-right:auto">One desk for the whole journey</h1>
      <p class="lede" style="margin-left:auto;margin-right:auto">Stays, flights, cars, tours, cruises, events, eSIMs and protection — curated, compared and concierge-covered. Founding Circle members lock the founding rates.</p>
      <p style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
        <a class="btn btn-gold" href="register.html">Join EverWard Circle</a>
        <a class="btn btn-ghost" href="circle.html">See membership</a>
      </p>
    </div>
  </section>
  <section class="band-forest"><div class="wrap">
    <div class="stat-row">
      <div class="stat"><b>8</b><span>Services, one desk</span></div>
      <div class="stat"><b>24/7</b><span>Concierge cover</span></div>
      <div class="stat"><b>3</b><span>Circle tiers</span></div>
      <div class="stat"><b>$0</b><span>EverWard booking fee</span></div>
    </div>
  </div></section>
  <section><div class="wrap">
    <div class="section-head center"><p class="eyebrow">Coming Soon</p>
    <h2>The EverWard app</h2>
    <p class="lede">Your itinerary, vouchers and the concierge thread in your pocket — with live trip awareness that adapts as your journey moves. Circle members board first.</p>
    <p><a class="btn btn-forest" href="register.html">Get on the boarding list</a></p></div>
  </div></section>
</main>
"""
    page("banner.html", "The Crown Standard — EverWard Tours",
         "EverWard Tours launch campaign: one desk for the whole journey — founding Circle membership, the Crown Standard, and the coming EverWard app.",
         "banner.html", body)

def build_support():
    faqs = [
        ("Where is my booking held?", "With the partner named on your confirmation (for example Booking.com or Viator). Your EverWard itinerary mirrors it, and the concierge can act on it with you — but the partner's system is the record of the booking."),
        ("How do I change or cancel?", "Start with the concierge desk or the partner's own manage-booking page — whichever you reach first, tell the other. Partner terms govern refunds and fees; the desk makes sure they're applied correctly."),
        ("Why did the price change at the partner?", "Partner prices are live. If a total moved between our page and the partner's, send the desk a screenshot — protected-budget travellers deserve an explanation, and we chase it."),
        ("Is my payment taken by EverWard?", "No. Payment is taken securely by the booking partner. EverWard never sees or stores your card details."),
        ("How do Rewards points post?", "Automatically after the partner confirms travel completed, at your Circle tier's earn rate. Points appear in My EverWard."),
        ("I need help right now, mid-trip.", "Message the concierge desk any hour — while you travel, urgent messages jump the queue. If it's a safety emergency, contact local emergency services first, then us."),
    ]
    faq_html = "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faqs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    body = f"""<main>
  <section>
    <div class="wrap">
      <p class="eyebrow">Support</p>
      <h1>Help, from humans</h1>
      <p class="lede">The fastest route is the <a href="concierge.html">concierge desk</a> — 24/7 while you travel. The answers below cover the questions the desk hears most.</p>
      <div class="grid grid-2" style="align-items:start">
        <div>{faq_html}</div>
        <div class="form-card">
          <h3>Contact the desk</h3>
          <p>Planning questions, booking help, partner issues — one inbox reaches the whole desk.</p>
          <p><a class="btn btn-gold" href="mailto:infobus@solomonkinllc.com?subject=EverWard%20Support">Email EverWard support</a></p>
          <p class="price-note">Travelling now and it's urgent? Put <b>URGENT + your destination</b> in the subject line — the desk triages by it around the clock.</p>
          <h3 style="margin-top:20px">Accounts</h3>
          <p>EverWard accounts live on the unified Solomon Kin platform. Password resets and confirmation emails come from the platform — check spam for your EverWard-branded message, or <a href="login.html">sign in</a> and resend.</p>
        </div>
      </div>
    </div>
  </section>
</main>
"""
    page("support.html", "Support — EverWard Tours",
         "EverWard support: booking changes, payments, Rewards points and urgent mid-trip help — from the human concierge desk.",
         "support.html", body, ld)

# ---------------- pages: legal ----------------

LEGAL_INTRO = """<main><section><div class="wrap" style="max-width:840px">"""

def build_legal():
    body = f"""{LEGAL_INTRO}
      <p class="eyebrow">Legal</p>
      <h1>The fine print, written plainly</h1>
      <p class="lede">EverWard's legal house: how bookings work, what we do with data, and the terms that govern the platform.</p>
      <div class="grid grid-3" style="grid-template-columns:1fr;gap:16px">
        <div class="card"><div class="card-body"><h3><a href="terms.html">Terms of Service</a></h3>
        <p>The EverWard model, affiliate disclosure, booking terms, membership and liability — the rules of the road.</p></div></div>
        <div class="card"><div class="card-body"><h3><a href="privacy.html">Privacy Policy</a></h3>
        <p>What the platform collects, why, who processes it, and your rights over it.</p></div></div>
        <div class="card"><div class="card-body"><h3><a href="cookies.html">Cookie Policy</a></h3>
        <p>The cookies this site and our partners use — including the affiliate tracking that pays for the concierge.</p></div></div>
      </div>
    </div></section></main>
"""
    page("legal.html", "Legal — EverWard Tours",
         "EverWard Tours legal centre: terms of service, privacy policy and cookie policy.",
         "legal.html", body)

    terms = f"""{LEGAL_INTRO}
      <p class="eyebrow">Legal</p><h1>Terms of Service</h1>
      <p class="meta">Effective at launch · EverWard Tours (everwardtours.com)</p>
      <h3>1. What EverWard is</h3>
      <p>EverWard Tours is a travel curation, referral and concierge platform. We research, compare and sequence travel; bookings are contracted between you and the travel partner who fulfils them (including Booking.com, Expedia Group brands, Viator, GetYourGuide, Discover Cars and others). EverWard is not the supplier of the travel services and does not operate aircraft, hotels or vehicles. Private aviation is arranged through licensed charter operators under their own certificates.</p>
      <h3>2. Affiliate disclosure</h3>
      <p>Many links on this site are affiliate links. When you book through them, the partner may pay EverWard a commission. This never increases the price you pay, and it funds the concierge service. Links that earn commission are marked with rel="sponsored" in the page code, in line with FTC guidance.</p>
      <h3>3. Prices &amp; availability</h3>
      <p>Prices and availability shown by partners are live and can change until a booking is confirmed by the partner. EverWard's own scores, guides and showcase listings are editorial content; showcase listings are labelled and do not themselves constitute an offer to sell.</p>
      <h3>4. Bookings, changes &amp; refunds</h3>
      <p>Your contract for each booking is with the fulfilling partner under their terms, including cancellation and refund terms. EverWard's concierge will assist with changes and disputes in good faith but cannot override a partner's terms.</p>
      <h3>5. Membership &amp; Rewards</h3>
      <p>EverWard Circle tiers and EverWard Rewards points are as described on the Circle page. Points have no cash value outside the programme, are not transferable for cash, and may be adjusted for cancelled bookings. Founding rates are honoured for founding members while their membership remains active.</p>
      <h3>6. Acceptable use</h3>
      <p>Accounts are personal. You agree not to misuse the platform, scrape it at scale, or misrepresent identity in partner bookings. Partner accounts (Extranet) are governed by the partner agreement.</p>
      <h3>7. Liability</h3>
      <p>To the fullest extent permitted by law, EverWard's liability is limited to the commission earned on the booking in question. Nothing in these terms limits liability that cannot lawfully be limited. Travel involves inherent risk; insurance is strongly recommended for every trip.</p>
      <h3>8. Changes</h3>
      <p>We may update these terms; material changes will be announced on this page with a new effective date.</p>
    </div></section></main>
"""
    page("terms.html", "Terms of Service — EverWard Tours",
         "EverWard Tours terms of service: the curation and concierge model, affiliate disclosure, partner booking terms, Circle membership and Rewards.",
         "legal.html", terms)

    privacy = f"""{LEGAL_INTRO}
      <p class="eyebrow">Legal</p><h1>Privacy Policy</h1>
      <p class="meta">Effective at launch · EverWard Tours (everwardtours.com)</p>
      <h3>What we collect</h3>
      <p><b>Account data</b> — name and email when you register, held on the unified Solomon Kin platform (Supabase) under its security controls. <b>Trip data</b> — the searches, requests and itineraries you create or send the concierge. <b>Technical data</b> — standard server and analytics logs. We do <b>not</b> collect or store payment card details: payments happen on partner platforms.</p>
      <h3>Why</h3>
      <p>To operate accounts, build itineraries, provide concierge support, credit Rewards points, and measure and improve the service. We do not sell personal data.</p>
      <h3>Who processes it</h3>
      <p>The platform provider (Supabase) for accounts; the travel partners you book with, for your bookings (under their own privacy policies); and email infrastructure for confirmations and the Circle letter. Affiliate partners may set tracking cookies when you click through — see the Cookie Policy.</p>
      <h3>Your rights</h3>
      <p>You may request access, correction or deletion of your account data at any time via the Support page. Deleting your platform account removes it across the Solomon Kin family of brands that share the platform.</p>
      <h3>Children</h3>
      <p>EverWard accounts are for travellers 18+. Children travel on bookings made by their accompanying adults.</p>
      <h3>Contact</h3>
      <p>Privacy questions: via the <a href="support.html">Support page</a>.</p>
    </div></section></main>
"""
    page("privacy.html", "Privacy Policy — EverWard Tours",
         "EverWard Tours privacy policy: account, trip and technical data — what is collected, why, who processes it, and your rights.",
         "legal.html", privacy)

    cookies = f"""{LEGAL_INTRO}
      <p class="eyebrow">Legal</p><h1>Cookie Policy</h1>
      <p class="meta">Effective at launch · EverWard Tours (everwardtours.com)</p>
      <h3>On this site</h3>
      <p>EverWard uses a small set of functional cookies and local storage: keeping you signed in (platform session), remembering search details between pages, and basic privacy-respecting measurement of which pages help travellers most.</p>
      <h3>Partner &amp; affiliate cookies</h3>
      <p>When you click through to a booking partner, that partner (and its affiliate network, such as CJ or Travelpayouts) may set cookies that attribute your booking to EverWard — typically for the window stated in the partner's programme (a single session for Booking.com; up to 30 days or more for many others). These cookies are how the concierge gets paid without charging you. They are governed by the partner's own cookie and privacy policies.</p>
      <h3>Your control</h3>
      <p>Browser settings can block or clear cookies at any time; blocking affiliate cookies simply means a booking won't be attributed to us. Core sign-in requires the platform session cookie.</p>
    </div></section></main>
"""
    page("cookies.html", "Cookie Policy — EverWard Tours",
         "EverWard Tours cookie policy: functional and session cookies on this site, and affiliate tracking cookies set by booking partners.",
         "legal.html", cookies)

def build_404():
    doc = head("Page Not Found — EverWard Tours",
               "That page has wandered off the itinerary. Return to EverWard Tours to keep planning.",
               "404.html")
    doc += header("")
    doc += f"""<main><section><div class="wrap" style="max-width:680px;text-align:center">
      <img src="assets/logo-mark.svg" alt="EverWard Tours emblem" style="height:92px;margin:0 auto 16px">
      <p class="eyebrow">404 — Off the Itinerary</p>
      <h1>This page took a wrong turn</h1>
      <p class="lede" style="margin-left:auto;margin-right:auto">Even the best itineraries have a missed connection. The concierge suggests returning to base camp.</p>
      <p style="margin-top:20px"><a class="btn btn-gold" href="index.html">Back to EverWard home</a>
      <a class="btn btn-forest" href="concierge.html">Ask the concierge</a></p>
    </div></section></main>
"""
    doc += footer()
    with open(os.path.join(OUT, "404.html"), "w") as f:
        f.write(doc)
    print("wrote 404.html")

# ---------------- sitemap / robots / runner ----------------

def build_meta_files():
    pages = ["index.html", "results.html", "asset.html", "checkout.html", "itinerary.html",
             "success.html", "register.html", "login.html", "profile.html", "circle.html",
             "sectors.html", "discover.html", "guide.html", "concierge.html", "partners.html",
             "extranet.html", "aviation.html", "fleet.html", "about.html", "media.html",
             "glossary.html", "banner.html", "support.html", "legal.html", "terms.html",
             "privacy.html", "cookies.html"]
    pages += [f"sector-{s['slug']}.html" for s in SECTORS]
    pages += [f"destination-{d['slug']}.html" for d in DESTINATIONS]
    urls = "".join(f"  <url><loc>{BASE}/{' ' if False else ''}{'' if p == 'index.html' else p}</loc></url>\n"
                   for p in pages)
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(sm)
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: " + BASE + "/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")

if __name__ == "__main__":
    build_home()
    build_results()
    build_asset()
    build_checkout()
    build_itinerary()
    build_success()
    build_register()
    build_login()
    build_email_confirmed()
    build_profile()
    build_circle()
    build_sectors()
    build_destinations()
    build_concierge()
    build_partners()
    build_extranet()
    build_aviation()
    build_fleet()
    build_about()
    build_media()
    build_glossary()
    build_banner()
    build_support()
    build_legal()
    build_404()
    build_meta_files()
    print("DONE")
