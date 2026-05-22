import json
import os

categories = [
    {
        "id": "best-hiking-boots",
        "title": "The 10 Best Hiking Boots of 2025",
        "sub": "From lightweight scramblers to heavy-duty backpackers, we test the top boots.",
        "cat": "Footwear",
        "img": "hiking_boots",
        "products": [
            {"name": "Salomon X Ultra 4 Mid GTX", "price": "$165.00", "desc": "The best overall hiking boot, offering trail-runner agility with backpacking support.", "pro": ["Lightweight", "Excellent traction"], "con": ["Narrow toe box", "Not for heavy loads"]},
            {"name": "Merrell Moab 3 Mid WP", "price": "$145.00", "desc": "The king of comfort out of the box. Unbeatable value for day hikers.", "pro": ["Instant comfort", "Great price"], "con": ["Heavy", "Waterproofing can fade"]},
            {"name": "Lowa Renegade GTX Mid", "price": "$245.00", "desc": "A classic leather boot that offers incredible support and durability for rugged terrain.", "pro": ["Extremely durable", "Great support"], "con": ["Requires break-in", "Expensive"]},
            {"name": "HOKA Kaha 2 GTX", "price": "$240.00", "desc": "Maximum cushioning meets hiking boot stability. Perfect for bad knees.", "pro": ["Plush cushioning", "Vibram sole"], "con": ["Bulky aesthetic", "Pricey"]},
            {"name": "La Sportiva Nucleo High II GTX", "price": "$239.00", "desc": "Fantastic breathability and precision fit for narrow to medium feet.", "pro": ["Gore-Tex Surround", "Nimble"], "con": ["Runs narrow", "Thin laces"]},
            {"name": "Keen Targhee III Waterproof", "price": "$165.00", "desc": "Wide toe box and robust toe bumper make this a favorite for wider feet.", "pro": ["Wide fit", "Toe protection"], "con": ["Clunky design", "Sole durability"]},
            {"name": "Altra Lone Peak ALL-WTHR Mid", "price": "$180.00", "desc": "Zero-drop comfort with a roomy footshape toe box for natural movement.", "pro": ["Zero drop", "Very roomy"], "con": ["Less ankle support", "Durability issues"]},
            {"name": "Oboz Bridger Mid BDry", "price": "$190.00", "desc": "Stiff, supportive, and comes with the best aftermarket-quality insole included.", "pro": ["Great insole", "Very supportive"], "con": ["Stiff", "Heavy"]},
            {"name": "Scarpa Zodiac Plus GTX", "price": "$299.00", "desc": "A mountain goat of a boot. Incredible edging and stiffness for scrambling.", "pro": ["Excellent scrambling", "Stiff sole"], "con": ["Overkill for flat trails", "Very expensive"]},
            {"name": "Columbia Newton Ridge Plus II", "price": "$100.00", "desc": "The best budget hiking boot. Classic leather look with decent comfort.", "pro": ["Very affordable", "Classic look"], "con": ["Basic traction", "Less breathable"]}
        ]
    },
    {
        "id": "best-camping-tents",
        "title": "Top 10 Camping Tents for 2025",
        "sub": "Spacious family domes to ultralight backpacking shelters—ranked and reviewed.",
        "cat": "Shelter",
        "img": "camping_tent",
        "products": [
            {"name": "NEMO Aurora Highrise 4P", "price": "$400.00", "desc": "Steep walls and massive interior space make this the best overall camping tent.", "pro": ["Standing room", "Durable fabrics"], "con": ["Heavy", "Expensive for occasional use"]},
            {"name": "Coleman Sundome 4-Person", "price": "$70.00", "desc": "The classic, budget-friendly dome tent that gets the job done for summer camping.", "pro": ["Incredible value", "Easy setup"], "con": ["Poor wind resistance", "Fiberglass poles"]},
            {"name": "REI Co-op Base Camp 4", "price": "$450.00", "desc": "A geodesic dome design that handles nasty weather better than any other family tent.", "pro": ["Bombproof in wind", "Great ventilation"], "con": ["Complex setup", "Very heavy"]},
            {"name": "Marmot Limestone 4P", "price": "$380.00", "desc": "A perfect balance of weather protection and livability with pre-bent poles.", "pro": ["Vertical walls", "Easy to pitch"], "con": ["Fly sags when wet", "Small vestibules"]},
            {"name": "Big Agnes Bunk House 4", "price": "$500.00", "desc": "Features a massive front vestibule that can act as a porch. Ultimate luxury.", "pro": ["Huge vestibule", "Can pitch as sun shade"], "con": ["Very expensive", "Bulky packed size"]},
            {"name": "Gazelle T4 Hub Tent", "price": "$350.00", "desc": "Pop-up design means this massive tent sets up in under 90 seconds.", "pro": ["Instant setup", "Standing height"], "con": ["Massive packed length (68\")", "Heavy"]},
            {"name": "Kelty Wireless 4", "price": "$170.00", "desc": "A solid, mid-tier option that offers two doors and easy setup.", "pro": ["Good value", "Two doors"], "con": ["Fiberglass poles", "Basic weatherproofing"]},
            {"name": "Eureka Copper Canyon LX 4", "price": "$250.00", "desc": "Cabin-style tent with near-vertical walls. Perfect for cots.", "pro": ["Huge interior volume", "Great for cots"], "con": ["Catches wind like a sail", "Heavy"]},
            {"name": "The North Face Wawona 6", "price": "$400.00", "desc": "The ultimate 6-person family tent with a garage-sized vestibule.", "pro": ["Massive garage vestibule", "Great ventilation"], "con": ["Hard to pitch solo", "Single-wall hybrid design"]},
            {"name": "MSR Habitude 4", "price": "$550.00", "desc": "Expedition-quality materials brought to a family camping tent.", "pro": ["Extremely durable", "Smooth zippers"], "con": ["Very expensive", "Only one door"]}
        ]
    },
    {
        "id": "best-hiking-backpacks",
        "title": "10 Best Hiking Backpacks of 2025",
        "sub": "Find the perfect blend of comfort, volume, and durability for the trail.",
        "cat": "Packs",
        "img": "backpack",
        "products": [
            {"name": "Osprey Atmos AG 65", "price": "$300.00", "desc": "The Anti-Gravity suspension system makes heavy loads feel weightless.", "pro": ["Incredible ventilation", "Comfortable heavy load carry"], "con": ["Heavy pack weight", "Bulky padding"]},
            {"name": "Gregory Baltoro 65", "price": "$320.00", "desc": "The ultimate load hauler. Perfect for 50lb+ expedition loads.", "pro": ["Supreme comfort", "Great organization"], "con": ["Heavy empty weight", "Overkill for weekends"]},
            {"name": "Hyperlite Mountain Gear Southwest 3400", "price": "$380.00", "desc": "The standard for ultralight thru-hiking. Waterproof and bombproof Dyneema.", "pro": ["Ultralight (2 lbs)", "Waterproof fabric"], "con": ["Expensive", "Minimal padding"]},
            {"name": "REI Co-op Flash 55", "price": "$199.00", "desc": "A fantastic, affordable lightweight pack with modular pockets.", "pro": ["Great value", "Modular components"], "con": ["Not for heavy loads (>35 lbs)", "Thin fabrics"]},
            {"name": "Deuter Aircontact Core 60+10", "price": "$240.00", "desc": "German engineering. Extremely durable and supportive for trekking.", "pro": ["Very durable", "Great padding"], "con": ["Heavy", "Stiff frame initially"]},
            {"name": "Granite Gear Crown3 60", "price": "$220.00", "desc": "A highly versatile, affordable ultralight-ish pack with adjustable frame.", "pro": ["Very versatile", "Good price"], "con": ["Lacks premium feel", "Thin straps"]},
            {"name": "Gossamer Gear Mariposa 60", "price": "$285.00", "desc": "A cult favorite in the ultralight community. Incredible pocket layout.", "pro": ["Amazing organization", "Very light"], "con": ["Durability of mesh pockets", "Not waterproof"]},
            {"name": "Osprey Exos 58", "price": "$240.00", "desc": "The gateway to ultralight. Features a ventilated trampoline backpanel.", "pro": ["Great ventilation", "Lightweight"], "con": ["No hipbelt pockets", "Squeaky frame sometimes"]},
            {"name": "Mystery Ranch Glacier 71L", "price": "$350.00", "desc": "Built for guides and heavy loads. Unmatched durability.", "pro": ["Bombproof construction", "Carries 60lbs+ easily"], "con": ["Very heavy (6 lbs)", "Expensive"]},
            {"name": "ULA Equipment Circuit", "price": "$280.00", "desc": "The most popular pack on the Pacific Crest Trail. A perfect balance.", "pro": ["Great durability/weight ratio", "Customizable fit"], "con": ["Boutique look", "Requires careful packing"]}
        ]
    },
    {
        "id": "best-trail-running-shoes",
        "title": "Top 10 Trail Running Shoes",
        "sub": "Grip, speed, and protection for off-road runners.",
        "cat": "Running",
        "img": "running_shoes",
        "products": [
            {"name": "HOKA Speedgoat 5", "price": "$155.00", "desc": "The undisputed king of trail running. Incredible cushion and Vibram Megagrip.", "pro": ["Amazing cushioning", "Insane traction"], "con": ["Narrow fit", "High stack height"]},
            {"name": "Salomon Speedcross 6", "price": "$140.00", "desc": "Built for mud and soft terrain. Aggressive lugs bite into the trail.", "pro": ["Best mud grip", "Quicklace system"], "con": ["Terrible on pavement", "Wear down fast on rock"]},
            {"name": "Altra Lone Peak 8", "price": "$140.00", "desc": "Zero-drop and a wide toe box let your foot splay naturally.", "pro": ["Roomy toe box", "Natural feel"], "con": ["Requires zero-drop transition", "Less underfoot protection"]},
            {"name": "Brooks Cascadia 17", "price": "$140.00", "desc": "The reliable workhorse. Stable, protective, and durable.", "pro": ["Very protective", "Stable ride"], "con": ["Heavy", "Not very responsive/fast"]},
            {"name": "Saucony Peregrine 14", "price": "$140.00", "desc": "A nimble, lightweight all-rounder that excels on technical terrain.", "pro": ["Agile feel", "Deep lugs"], "con": ["Firm ride", "Less cushion for ultras"]},
            {"name": "Nike Pegasus Trail 4", "price": "$140.00", "desc": "The best road-to-trail shoe. Smooth on pavement, capable on dirt.", "pro": ["Great on roads", "Comfortable upper"], "con": ["Poor grip on wet rock", "Not for technical trails"]},
            {"name": "La Sportiva Bushido II", "price": "$145.00", "desc": "A precise, technical shoe for mountain running and scrambling.", "pro": ["Incredible stability", "Sticky rubber"], "con": ["Very firm", "Narrow fit"]},
            {"name": "Topo Athletic Ultraventure 3", "price": "$150.00", "desc": "Max cushion with a wide toe box, but with a 5mm drop instead of zero.", "pro": ["Wide toe box", "Plush ride"], "con": ["Slightly clunky", "Muted ground feel"]},
            {"name": "NNormal Kjerag", "price": "$195.00", "desc": "Kilian Jornet's shoe. Incredibly light, responsive, and shockingly durable.", "pro": ["Ultra lightweight", "Matryx upper durability"], "con": ["Very expensive", "Hard to find"]},
            {"name": "ASICS Trabuco Max 3", "price": "$160.00", "desc": "A heavily rockered, max-cushion cruiser for ultra distances.", "pro": ["Smooth rocker geometry", "Huge cushion"], "con": ["High center of gravity", "Heavy"]}
        ]
    },
    {
        "id": "best-gps-watches",
        "title": "Top 10 GPS Watches for Outdoors",
        "sub": "Track your route, monitor fitness, and navigate the backcountry.",
        "cat": "Tech",
        "img": "gps_watch_placeholder",
        "products": [
            {"name": "Garmin Fenix 7 Pro", "price": "$799.00", "desc": "The ultimate outdoor multisport watch. Unmatched mapping and battery life.", "pro": ["Built-in flashlight", "Incredible maps"], "con": ["Very expensive", "Heavy"]},
            {"name": "Coros Apex 2 Pro", "price": "$499.00", "desc": "The best battery life for the price. The choice of ultra-runners.", "pro": ["Insane battery life", "Great value"], "con": ["App ecosystem isn't Garmin", "Dim screen"]},
            {"name": "Garmin Instinct 2", "price": "$349.00", "desc": "A rugged, Casio-style GPS watch with practically infinite battery (Solar edition).", "pro": ["Extremely rugged", "Infinite solar battery"], "con": ["Monochrome screen", "No full topo maps"]},
            {"name": "Apple Watch Ultra 2", "price": "$799.00", "desc": "The best smartwatch that can also do serious outdoor tracking.", "pro": ["Beautiful screen", "Cellular integration"], "con": ["Battery life (2-3 days)", "No native topo routing"]},
            {"name": "Suunto Vertical", "price": "$649.00", "desc": "Suunto's comeback. Great offline maps and massive solar battery life.", "pro": ["Free offline maps", "Sleek design"], "con": ["UI can be sluggish", "Expensive"]},
            {"name": "Garmin Forerunner 965", "price": "$599.00", "desc": "AMOLED screen with full mapping. Perfect for runners who occasionally hike.", "pro": ["Stunning AMOLED screen", "Lightweight"], "con": ["Less rugged than Fenix", "Screen drains battery faster"]},
            {"name": "Coros Pace 3", "price": "$229.00", "desc": "The best budget GPS watch on the market. Incredibly light.", "pro": ["Amazing price", "Very lightweight"], "con": ["Plastic build", "Basic navigation only"]},
            {"name": "Polar Grit X Pro", "price": "$529.00", "desc": "Tough sapphire glass and excellent recovery tracking metrics.", "pro": ["Great sleep/recovery data", "Rugged build"], "con": ["Outdated screen", "No full maps"]},
            {"name": "Garmin Epix Pro", "price": "$899.00", "desc": "Basically a Fenix 7 with a beautiful, bright AMOLED screen.", "pro": ["Best screen", "Flashlight"], "con": ["Extremely expensive", "Battery life drop vs Fenix"]},
            {"name": "Casio G-Shock Move", "price": "$299.00", "desc": "Classic G-Shock toughness with added GPS and heart rate tracking.", "pro": ["Indestructible", "Classic styling"], "con": ["Clunky app", "Basic fitness features"]}
        ]
    },
    {
        "id": "best-jackets",
        "title": "Top 10 Outdoor Jackets",
        "sub": "Stay dry and warm with the best waterproof and insulated shells.",
        "cat": "Apparel",
        "img": "jacket_placeholder",
        "products": [
            {"name": "Arc'teryx Beta AR", "price": "$600.00", "desc": "The gold standard of Gore-Tex Pro hardshells. Bombproof weather protection.", "pro": ["Incredible durability", "Perfect hood"], "con": ["Astronomical price", "Noisy fabric"]},
            {"name": "Patagonia Torrentshell 3L", "price": "$179.00", "desc": "The best value rain jacket. 3-layer protection for under $200.", "pro": ["Great value", "Doesn't wet out easily"], "con": ["Stiff fabric", "Basic feature set"]},
            {"name": "Outdoor Research Helium", "price": "$170.00", "desc": "An ultralight emergency shell that packs down to the size of an apple.", "pro": ["Ultralight (6 oz)", "Tiny packed size"], "con": ["Not for extended rain", "No hand pockets"]},
            {"name": "Black Diamond Stormline", "price": "$180.00", "desc": "Super stretchy rain jacket that moves with you while climbing or hiking.", "pro": ["Very stretchy", "Comfortable against skin"], "con": ["Fits large", "Hood is massive"]},
            {"name": "Marmot Minimalist", "price": "$220.00", "desc": "Classic Gore-Tex Paclite jacket. A great balance of weight and durability.", "pro": ["Gore-Tex reliability", "Clean styling"], "con": ["Paclite can feel clammy", "Heavy for backpacking"]},
            {"name": "REI Co-op Rainier", "price": "$100.00", "desc": "The best budget rain jacket. Has pit-zips, which is rare at this price.", "pro": ["Very affordable", "Has pit zips"], "con": ["Wets out quickly", "Boxy fit"]},
            {"name": "Patagonia Nano Puff", "price": "$239.00", "desc": "The iconic synthetic insulated mid-layer. Windproof and water-resistant.", "pro": ["Classic style", "Retains heat when wet"], "con": ["Not very breathable", "Boxy fit"]},
            {"name": "Arc'teryx Atom LT", "price": "$300.00", "desc": "The most comfortable active insulation jacket ever made.", "pro": ["Extremely comfortable", "Great breathability"], "con": ["Expensive", "Fleece panels let wind in"]},
            {"name": "Mountain Hardwear Ghost Whisperer/2", "price": "$360.00", "desc": "The ultimate ultralight down jacket. Weighs almost nothing.", "pro": ["Insane warmth-to-weight", "Ultralight"], "con": ["Very fragile fabric", "Expensive"]},
            {"name": "Cotopaxi Fuego Down", "price": "$295.00", "desc": "Fun, retro styling with high-quality 800-fill down.", "pro": ["Great colors", "Warm 800-fill down"], "con": ["Fit is a bit short", "Zippers can snag"]}
        ]
    },
    {
        "id": "best-sleeping-bags",
        "title": "Top 10 Sleeping Bags for 2025",
        "sub": "Mummy bags, quilts, and double bags to keep you warm in the backcountry.",
        "cat": "Sleep Systems",
        "img": "sleeping_bag_placeholder",
        "products": [
            {"name": "Western Mountaineering UltraLite", "price": "$560.00", "desc": "The pinnacle of sleeping bags. True 20-degree rating at incredibly low weight.", "pro": ["True temperature rating", "Premium 850+ down"], "con": ["Very expensive", "Narrow fit"]},
            {"name": "REI Co-op Magma 15", "price": "$429.00", "desc": "Incredible warmth-to-weight ratio for a mainstream brand.", "pro": ["Great value for specs", "Very warm"], "con": ["Zipper snags easily", "Draft collar could be better"]},
            {"name": "Enlightened Equipment Revelation", "price": "$330.00", "desc": "The most popular backpacking quilt. Versatile and lightweight.", "pro": ["Very versatile", "Customizable options"], "con": ["Takes time to learn draft control", "No hood"]},
            {"name": "Kelty Cosmic Down 20", "price": "$170.00", "desc": "The best budget down sleeping bag on the market. Great for beginners.", "pro": ["Affordable down", "Durable shell"], "con": ["Heavy for down", "Bulky packed size"]},
            {"name": "Marmot Trestles Elite Eco 20", "price": "$160.00", "desc": "An excellent synthetic bag made from recycled materials.", "pro": ["Warm when wet", "Eco-friendly"], "con": ["Heavy and bulky", "Narrow footbox"]},
            {"name": "NEMO Disco 15", "price": "$330.00", "desc": "The \"Spoon\" shape provides extra room for side sleepers.", "pro": ["Great for side sleepers", "Thermo gills for venting"], "con": ["Heavier than traditional mummies", "Drafty for back sleepers"]},
            {"name": "Sea to Summit Spark SpIII", "price": "$499.00", "desc": "An ultralight minimalist bag that packs down to the size of a grapefruit.", "pro": ["Incredibly packable", "Ultralight"], "con": ["Very narrow", "1/3 length zipper"]},
            {"name": "Feathered Friends Swallow YF", "price": "$539.00", "desc": "Boutique, handmade quality with ethically sourced down.", "pro": ["Handmade quality", "Extremely lofty"], "con": ["High price", "Long wait times"]},
            {"name": "Big Agnes Torchlight 20", "price": "$300.00", "desc": "Features expandable side panels to add up to 10 inches of girth.", "pro": ["Customizable width", "Comfortable"], "con": ["Extra zippers add weight", "Complex design"]},
            {"name": "Coleman North Rim", "price": "$60.00", "desc": "A massive, heavy, but incredibly cheap 0-degree bag for car camping.", "pro": ["Very cheap", "Durable"], "con": ["Massive packed size", "Too heavy for backpacking"]}
        ]
    },
    {
        "id": "best-cycling",
        "title": "Top 10 Cycling Gear Essentials",
        "sub": "Must-have tools, apparel, and tech for hitting the road or trail.",
        "cat": "Cycling",
        "img": "cycling_placeholder",
        "products": [
            {"name": "Garmin Edge 540", "price": "$350.00", "desc": "The gold standard for bike computers with excellent routing.", "pro": ["Great battery", "ClimbPro feature"], "con": ["Button navigation only", "Expensive"]},
            {"name": "Giro Register MIPS", "price": "$65.00", "desc": "An affordable, versatile helmet with premium MIPS safety tech.", "pro": ["MIPS included", "Universal fit"], "con": ["Basic styling", "A bit heavy"]},
            {"name": "Park Tool PCS-10.3", "price": "$300.00", "desc": "The home mechanic's dream repair stand. Sturdy and reliable.", "pro": ["Extremely stable", "Micro-adjust clamp"], "con": ["Heavy to transport", "Expensive for casuals"]},
            {"name": "Pearl Izumi Quest Shorts", "price": "$50.00", "desc": "The best entry-level padded cycling shorts for comfort.", "pro": ["Good chamois", "Affordable"], "con": ["Basic fabric", "Waistband rolls sometimes"]},
            {"name": "Crankbrothers M19 Multi-Tool", "price": "$35.00", "desc": "Every tool you need to fix your bike on the trail, plus a chain tool.", "pro": ["Includes chain breaker", "Very durable"], "con": ["Heavy", "Can rust if put away wet"]},
            {"name": "Bontrager Flare RT Rear Light", "price": "$65.00", "desc": "Incredibly bright daytime running light visible from 2km away.", "pro": ["Very bright", "ANT+ connectivity"], "con": ["Proprietary mount", "Battery life on max brightness"]},
            {"name": "Topeak JoeBlow Sport III", "price": "$60.00", "desc": "The standard floor pump for home mechanics. Easy to read gauge.", "pro": ["Durable steel barrel", "TwinHead connector"], "con": ["Gauge is low down", "Bulky"]},
            {"name": "Kryptonite Evolution Mini-7", "price": "$85.00", "desc": "High security U-lock bundled with a cable for your wheels.", "pro": ["Very secure", "Includes cable"], "con": ["Heavy", "Mount can be rattly"]},
            {"name": "Five Ten Freerider Pro", "price": "$150.00", "desc": "The absolute best flat pedal mountain bike shoe. Unmatched grip.", "pro": ["Stealth rubber grip", "Stiff sole"], "con": ["Runs hot", "Stiff for walking"]},
            {"name": "Osprey Raptor 14", "price": "$175.00", "desc": "A premium hydration pack with a built-in tool roll.", "pro": ["Included tool roll", "Great bite valve"], "con": ["Expensive", "A bit over-engineered"]}
        ]
    }
]

html_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | TrailPeak Gear</title>
  <meta name="description" content="{sub}" />
  <link rel="stylesheet" href="style.css" />
</head>
<body>

  <!-- HEADER -->
  <header class="header" id="site-header">
    <div class="container header__inner">
      <a href="index.html" class="header__logo">
        <div class="header__logo-icon">⛰️</div>
        TrailPeak<span>.</span>
      </a>
      
      <nav class="header__nav">
        <a href="index.html">Home</a>
        <a href="index.html#categories">Categories</a>
        <a href="index.html#reviews">Latest Reviews</a>
        <a href="index.html#about">Our Process</a>
      </nav>

      <div class="header__actions">
        <button class="header__search-btn magnetic-btn" aria-label="Search">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        </button>
        <button class="header__menu-btn magnetic-btn" id="menu-btn" aria-label="Menu" aria-expanded="false">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
        </button>
      </div>
    </div>
  </header>

  <!-- MOBILE NAV -->
  <nav class="mobile-nav" id="mobile-nav">
    <a href="index.html">Home</a>
    <a href="index.html#categories">Categories</a>
    <a href="index.html#reviews">Latest Reviews</a>
    <a href="index.html#about">Our Process</a>
  </nav>

  <main>
    <!-- ARTICLE HERO -->
    <section class="article-hero">
      <div class="container container--narrow">
        <div class="breadcrumb reveal">
          <a href="index.html">Home</a>
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
          <a href="index.html#categories">Categories</a>
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="9 18 15 12 9 6"/></svg>
          <span>{cat}</span>
        </div>
        
        <h1 class="article-hero__title reveal reveal-delay-1">{title}</h1>
        <p class="article-hero__sub reveal reveal-delay-2">{sub}</p>
        
        <div class="article-hero__info reveal reveal-delay-3">
          <div class="badge badge--orange">Updated for 2025</div>
          <div style="display: flex; align-items: center; gap: 6px;">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
            By The TrailPeak Team
          </div>
          <div style="display: flex; align-items: center; gap: 6px;">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            Last Updated: October 2025
          </div>
        </div>
      </div>
    </section>

    <!-- CONTENT -->
    <section class="article-content">
      <div class="container container--narrow">
        
        <!-- QUICK PICKS -->
        <div class="quick-picks glow-card tilt-card reveal" style="border-radius: var(--radius-lg); background: var(--bg-surface); padding: var(--space-xl); margin-bottom: var(--space-3xl);">
          <div class="quick-picks__title">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--accent-orange)" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
            Quick Picks
          </div>
          <div class="quick-picks__grid">
            <a href="#rank-1" class="quick-pick-item">
              <div class="quick-pick-item__label">Best Overall</div>
              <div class="quick-pick-item__name">{item1_name}</div>
            </a>
            <a href="#rank-2" class="quick-pick-item">
              <div class="quick-pick-item__label">Best Value</div>
              <div class="quick-pick-item__name">{item2_name}</div>
            </a>
            <a href="#rank-3" class="quick-pick-item">
              <div class="quick-pick-item__label">Premium Choice</div>
              <div class="quick-pick-item__name">{item3_name}</div>
            </a>
          </div>
        </div>

        <p class="reveal" style="font-size: 1.1rem; line-height: 1.8; color: var(--text-secondary); margin-bottom: var(--space-3xl);">
          We spent over 100 hours researching, field-testing, and abusing these products to bring you the definitive guide. Below are our top 10 rankings, carefully graded on durability, performance, and value.
        </p>

        <!-- FULL PRODUCT LIST -->
        <div class="product-list">
{products_html}
        </div>

      </div>
    </section>

    <!-- NEWSLETTER -->
    <section class="newsletter reveal" style="margin-top: var(--space-4xl);">
      <div class="container container--narrow">
        <div class="glow-card newsletter__box">
          <h2 class="newsletter__title">Get the Gear Guide</h2>
          <p class="section-sub" style="margin-bottom: var(--space-xl);">Join 40,000+ adventurers who get our weekly emails with exclusive gear discounts, deep-dive reviews, and packing lists.</p>
          <form class="newsletter__form" onsubmit="handleNewsletter(event)">
            <input type="email" id="newsletter-email" class="newsletter__input" placeholder="Enter your email address" required>
            <button type="submit" id="newsletter-submit" class="btn btn--primary magnetic-btn">Subscribe</button>
          </form>
        </div>
      </div>
    </section>

  </main>

  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer__bottom">
        <div class="footer__copy">© 2025 TrailPeak Gear. All rights reserved.</div>
        <div class="footer__disclaimer">
          TrailPeak Gear is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.
        </div>
      </div>
    </div>
  </footer>

  <script src="script.js"></script>
</body>
</html>"""

def generate_product_html(prod, index, img_name):
    rank = index + 1
    # Use real image if one of the first 4 categories, else use placeholder
    if img_name in ['hiking_boots', 'camping_tent', 'backpack', 'running_shoes']:
        img_src = f"images/{img_name}.png"
    else:
        # We'll just generate the img_src as the placeholder name
        img_src = f"images/{img_name}.png"
        
    return f"""
          <!-- PRODUCT {rank} -->
          <div class="product-card glow-card reveal" id="rank-{rank}">
            <div class="product-card__inner">
              <div class="product-card__img-col">
                <div class="badge badge--rank product-card__rank-overlay">#{rank}</div>
                <img src="{img_src}" alt="{prod['name']}" class="product-card__img">
              </div>
              <div class="product-card__body">
                <div class="product-card__header">
                  <div>
                    <h3 class="product-card__name">{prod['name']}</h3>
                    <div class="stars">
                      ★★★★★ <span class="stars__count">(4.8/5)</span>
                    </div>
                  </div>
                  <div>
                    <div class="product-card__price">{prod['price']}</div>
                    <div class="product-card__price-sub">Check on Amazon</div>
                  </div>
                </div>
                
                <p class="product-card__desc">{prod['desc']}</p>
                
                <div class="pros-cons">
                  <div>
                    <div class="pros-cons__title pros-cons__title--pro">The Good</div>
                    <ul class="pros-cons__list">
                      <li class="pros-cons__item"><div class="pros-cons__dot pros-cons__dot--pro"></div> {prod['pro'][0]}</li>
                      <li class="pros-cons__item"><div class="pros-cons__dot pros-cons__dot--pro"></div> {prod['pro'][1]}</li>
                    </ul>
                  </div>
                  <div>
                    <div class="pros-cons__title pros-cons__title--con">The Bad</div>
                    <ul class="pros-cons__list">
                      <li class="pros-cons__item"><div class="pros-cons__dot pros-cons__dot--con"></div> {prod['con'][0]}</li>
                      <li class="pros-cons__item"><div class="pros-cons__dot pros-cons__dot--con"></div> {prod['con'][1]}</li>
                    </ul>
                  </div>
                </div>
                
                <div class="product-card__footer">
                  <a href="https://www.amazon.com/s?k={prod['name'].replace(' ', '+')}&tag=YOUR-AFFILIATE-TAG" target="_blank" rel="sponsored" class="btn btn--amazon btn--full magnetic-btn">
                    View on Amazon
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>
                  </a>
                </div>
              </div>
            </div>
          </div>"""

for category in categories:
    products_html = "\n".join([generate_product_html(p, i, category['img']) for i, p in enumerate(category['products'])])
    
    html = html_template.format(
        title=category['title'],
        sub=category['sub'],
        cat=category['cat'],
        item1_name=category['products'][0]['name'],
        item2_name=category['products'][1]['name'],
        item3_name=category['products'][2]['name'],
        products_html=products_html
    )
    
    file_path = os.path.join(r"C:\Users\mobil\Desktop\Amazon Affiliate", f"{category['id']}.html")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
        print(f"Generated {file_path}")

print("All pages generated successfully.")
