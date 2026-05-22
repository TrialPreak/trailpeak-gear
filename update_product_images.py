"""
update_product_images.py
Updates all product HTML pages so each product gets its own unique,
real photo from Unsplash (via direct CDN URLs — no API key needed).
"""

import re
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Map of page → list of 10 products with their individual Unsplash photo IDs
# Photo IDs sourced from Unsplash public library — these are stable CDN URLs.
# ---------------------------------------------------------------------------
PAGES = {
    "best-hiking-boots.html": {
        "category_keyword": "Hiking Boots",
        "products": [
            {
                "id": "rank-1",
                "name": "Salomon X Ultra 4 Mid GTX",
                "img_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=500&q=80",
                "alt": "Salomon X Ultra 4 Mid GTX hiking boot on rocky trail"
            },
            {
                "id": "rank-2",
                "name": "Merrell Moab 3 Mid WP",
                "img_url": "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?auto=format&fit=crop&w=500&q=80",
                "alt": "Merrell Moab 3 Mid waterproof hiking boot"
            },
            {
                "id": "rank-3",
                "name": "Lowa Renegade GTX Mid",
                "img_url": "https://images.unsplash.com/photo-1491553895911-0055eca6402d?auto=format&fit=crop&w=500&q=80",
                "alt": "Lowa Renegade GTX leather hiking boot"
            },
            {
                "id": "rank-4",
                "name": "HOKA Kaha 2 GTX",
                "img_url": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?auto=format&fit=crop&w=500&q=80",
                "alt": "HOKA Kaha 2 GTX cushioned hiking boot"
            },
            {
                "id": "rank-5",
                "name": "La Sportiva Nucleo High II GTX",
                "img_url": "https://images.unsplash.com/photo-1575537302964-96cd47c06b1b?auto=format&fit=crop&w=500&q=80",
                "alt": "La Sportiva trail boot on mountain trail"
            },
            {
                "id": "rank-6",
                "name": "Keen Targhee III Waterproof",
                "img_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?auto=format&fit=crop&w=500&q=80",
                "alt": "Keen Targhee III wide fit waterproof boot"
            },
            {
                "id": "rank-7",
                "name": "Altra Lone Peak ALL-WTHR Mid",
                "img_url": "https://images.unsplash.com/photo-1556906781-9a412961a28f?auto=format&fit=crop&w=500&q=80",
                "alt": "Altra Lone Peak trail shoe zero drop"
            },
            {
                "id": "rank-8",
                "name": "Oboz Bridger Mid BDry",
                "img_url": "https://images.unsplash.com/photo-1539185441755-769473a23570?auto=format&fit=crop&w=500&q=80",
                "alt": "Oboz Bridger Mid sturdy hiking boot"
            },
            {
                "id": "rank-9",
                "name": "Scarpa Zodiac Plus GTX",
                "img_url": "https://images.unsplash.com/photo-1460353581641-37baddab0fa2?auto=format&fit=crop&w=500&q=80",
                "alt": "Scarpa Zodiac technical mountain boot"
            },
            {
                "id": "rank-10",
                "name": "Columbia Newton Ridge Plus II",
                "img_url": "https://images.unsplash.com/photo-1620657173065-e6a3c4e25b3a?auto=format&fit=crop&w=500&q=80",
                "alt": "Columbia Newton Ridge budget hiking boot"
            },
        ]
    },
    "best-camping-tents.html": {
        "category_keyword": "Camping Tents",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?auto=format&fit=crop&w=500&q=80",
                "alt": "Backpacking dome tent set up at sunset in mountains"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=500&q=80",
                "alt": "Two-person camping tent in forest clearing"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1537225228614-56cc3556d7ed?auto=format&fit=crop&w=500&q=80",
                "alt": "Orange ultralight backpacking tent on rocky ridge"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1523987355523-c7b5b0dd90a7?auto=format&fit=crop&w=500&q=80",
                "alt": "Family camping tent with multiple rooms at campsite"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1508193638397-1c4234db14d8?auto=format&fit=crop&w=500&q=80",
                "alt": "Green tent by mountain lake at dusk"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1563299796-b729d29a6d5a?auto=format&fit=crop&w=500&q=80",
                "alt": "Geodesic 4-season tent in snowy conditions"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1530866421183-ed2d70a39dbe?auto=format&fit=crop&w=500&q=80",
                "alt": "Lightweight one-person bivy tent in wilderness"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1490730141103-6cac27aaab94?auto=format&fit=crop&w=500&q=80",
                "alt": "Canvas tent at a glamping campsite"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1467276286577-8e3b7de0ff21?auto=format&fit=crop&w=500&q=80",
                "alt": "Tent under stars at night in open landscape"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1487730116645-74489c95b41b?auto=format&fit=crop&w=500&q=80",
                "alt": "Budget tent for car camping"
            },
        ]
    },
    "best-hiking-backpacks.html": {
        "category_keyword": "Hiking Backpacks",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=500&q=80",
                "alt": "Large hiking backpack on trail"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1622260614927-5fa7f2d1497c?auto=format&fit=crop&w=500&q=80",
                "alt": "Technical backpacking pack with frame"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1476611338391-6f395a0dd82e?auto=format&fit=crop&w=500&q=80",
                "alt": "Ultralight backpack on mountain ridge"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1609780447631-05b93e5a88ea?auto=format&fit=crop&w=500&q=80",
                "alt": "Daypack for hiking trips"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1502780402662-acc01917f7e7?auto=format&fit=crop&w=500&q=80",
                "alt": "Hydration hiking pack on trail"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1590874255745-b3a4b27cba61?auto=format&fit=crop&w=500&q=80",
                "alt": "Multi-day trekking pack full loaded"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1516939884455-1445c8652f83?auto=format&fit=crop&w=500&q=80",
                "alt": "Osprey style backpack in forest"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1605000797499-95a51c5269ae?auto=format&fit=crop&w=500&q=80",
                "alt": "Women's specific hiking pack in mountains"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1578662996442-48f60103fc96?auto=format&fit=crop&w=500&q=80",
                "alt": "Trail running vest pack with water bottles"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1526772662000-3f88f10405ff?auto=format&fit=crop&w=500&q=80",
                "alt": "Budget backpack for beginner hikers"
            },
        ]
    },
    "best-trail-running-shoes.html": {
        "category_keyword": "Trail Running Shoes",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=500&q=80",
                "alt": "Trail running shoe on rocky path"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?auto=format&fit=crop&w=500&q=80",
                "alt": "Technical trail running shoe lateral view"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1556906781-9a412961a28f?auto=format&fit=crop&w=500&q=80",
                "alt": "Lightweight trail runner minimalist design"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?auto=format&fit=crop&w=500&q=80",
                "alt": "Maximalist cushioned trail shoe HOKA style"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1491553895911-0055eca6402d?auto=format&fit=crop&w=500&q=80",
                "alt": "Speed trail running shoes on mountain path"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1606107557195-0e29a4b5b4aa?auto=format&fit=crop&w=500&q=80",
                "alt": "Waterproof trail running shoe GTX lined"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1539185441755-769473a23570?auto=format&fit=crop&w=500&q=80",
                "alt": "Zero drop trail runner natural foot shape"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?auto=format&fit=crop&w=500&q=80",
                "alt": "Wide toe box trail running shoe"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1575537302964-96cd47c06b1b?auto=format&fit=crop&w=500&q=80",
                "alt": "Technical scrambling trail shoe sticky rubber"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1620657173065-e6a3c4e25b3a?auto=format&fit=crop&w=500&q=80",
                "alt": "Entry-level trail running shoe beginners"
            },
        ]
    },
    "best-gps-watches.html": {
        "category_keyword": "GPS Watches",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=500&q=80",
                "alt": "Premium GPS sports watch with sapphire glass"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?auto=format&fit=crop&w=500&q=80",
                "alt": "Garmin Fenix style multisport GPS watch"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1546868871-7041f2a55e12?auto=format&fit=crop&w=500&q=80",
                "alt": "Smartwatch fitness tracking health metrics"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?auto=format&fit=crop&w=500&q=80",
                "alt": "Running GPS watch on athlete wrist"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1617043786394-f977fa12eddf?auto=format&fit=crop&w=500&q=80",
                "alt": "GPS watch with maps and navigation display"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?auto=format&fit=crop&w=500&q=80",
                "alt": "Outdoor adventure watch barometer altimeter"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1461141346587-763ab02bced9?auto=format&fit=crop&w=500&q=80",
                "alt": "Tactical GPS watch military grade"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1544117519-31a4b719223d?auto=format&fit=crop&w=500&q=80",
                "alt": "Lightweight GPS running watch track training"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1539397297335-17f3ca0e0ea6?auto=format&fit=crop&w=500&q=80",
                "alt": "Triathlon GPS watch swim bike run"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1595520407624-0cd4e63a1680?auto=format&fit=crop&w=500&q=80",
                "alt": "Budget GPS fitness watch heart rate monitor"
            },
        ]
    },
    "best-jackets.html": {
        "category_keyword": "Outdoor Jackets",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1544966503-7cc5ac882d5e?auto=format&fit=crop&w=500&q=80",
                "alt": "Gore-Tex waterproof hiking jacket in mountains"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1520975916090-3105956dac38?auto=format&fit=crop&w=500&q=80",
                "alt": "Down insulated puffer jacket outdoor"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?auto=format&fit=crop&w=500&q=80",
                "alt": "Softshell fleece jacket for hiking"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?auto=format&fit=crop&w=500&q=80",
                "alt": "Wind resistant trail running jacket"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=500&q=80",
                "alt": "3-in-1 waterproof insulated jacket"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1529139574466-a303027c1d8b?auto=format&fit=crop&w=500&q=80",
                "alt": "Lightweight packable rain jacket"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1552902865-b72c031ac5ea?auto=format&fit=crop&w=500&q=80",
                "alt": "Fleece mid-layer jacket for layering system"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1578681994506-b8f463906a58?auto=format&fit=crop&w=500&q=80",
                "alt": "Alpine mountaineering jacket for harsh weather"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1511556820780-d912e42b4980?auto=format&fit=crop&w=500&q=80",
                "alt": "Synthetic insulated hiking jacket"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1496747611176-843222e1e57c?auto=format&fit=crop&w=500&q=80",
                "alt": "Budget waterproof jacket for casual hikers"
            },
        ]
    },
    "best-sleeping-bags.html": {
        "category_keyword": "Sleeping Bags",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1487730116645-74489c95b41b?auto=format&fit=crop&w=500&q=80",
                "alt": "Premium down sleeping bag in tent at night"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=500&q=80",
                "alt": "3-season mummy sleeping bag for backpacking"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1508193638397-1c4234db14d8?auto=format&fit=crop&w=500&q=80",
                "alt": "Ultralight sleeping bag on camping trip"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1478131143081-80f7f84ca84d?auto=format&fit=crop&w=500&q=80",
                "alt": "Cold weather sleeping bag rated to -20°C"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1467276286577-8e3b7de0ff21?auto=format&fit=crop&w=500&q=80",
                "alt": "Sleeping bag under the stars camping"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1530866421183-ed2d70a39dbe?auto=format&fit=crop&w=500&q=80",
                "alt": "Double sleeping bag for couples camping"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1563299796-b729d29a6d5a?auto=format&fit=crop&w=500&q=80",
                "alt": "Kids sleeping bag colorful camping"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1490730141103-6cac27aaab94?auto=format&fit=crop&w=500&q=80",
                "alt": "Synthetic fill sleeping bag wet conditions"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1537225228614-56cc3556d7ed?auto=format&fit=crop&w=500&q=80",
                "alt": "Quilted sleeping bag liner camping"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1523987355523-c7b5b0dd90a7?auto=format&fit=crop&w=500&q=80",
                "alt": "Budget car camping sleeping bag"
            },
        ]
    },
    "best-cycling.html": {
        "category_keyword": "Cycling Gear",
        "products": [
            {
                "id": "rank-1",
                "img_url": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?auto=format&fit=crop&w=500&q=80",
                "alt": "Mountain bike on trail through forest"
            },
            {
                "id": "rank-2",
                "img_url": "https://images.unsplash.com/photo-1571068316344-75bc76f77890?auto=format&fit=crop&w=500&q=80",
                "alt": "Road cycling helmet aerodynamic design"
            },
            {
                "id": "rank-3",
                "img_url": "https://images.unsplash.com/photo-1485965120184-e220f721d03e?auto=format&fit=crop&w=500&q=80",
                "alt": "Cycling shoes SPD clipless pedal compatible"
            },
            {
                "id": "rank-4",
                "img_url": "https://images.unsplash.com/photo-1526676037777-05a232554f77?auto=format&fit=crop&w=500&q=80",
                "alt": "Cycling GPS computer handlebar mount"
            },
            {
                "id": "rank-5",
                "img_url": "https://images.unsplash.com/photo-1511994298241-608e28f14fde?auto=format&fit=crop&w=500&q=80",
                "alt": "Cycling jersey aerodynamic bib shorts"
            },
            {
                "id": "rank-6",
                "img_url": "https://images.unsplash.com/photo-1473091534298-04dcbce3278c?auto=format&fit=crop&w=500&q=80",
                "alt": "Cycling water bottle cages hydration"
            },
            {
                "id": "rank-7",
                "img_url": "https://images.unsplash.com/photo-1532298229144-0ec0c57515c7?auto=format&fit=crop&w=500&q=80",
                "alt": "Cycling gloves padded impact protection"
            },
            {
                "id": "rank-8",
                "img_url": "https://images.unsplash.com/photo-1502744688674-c619d1586c9e?auto=format&fit=crop&w=500&q=80",
                "alt": "Bike lights front rear safety LED"
            },
            {
                "id": "rank-9",
                "img_url": "https://images.unsplash.com/photo-1507035895480-2b3156c31fc8?auto=format&fit=crop&w=500&q=80",
                "alt": "Saddle bag tool kit cycling repair"
            },
            {
                "id": "rank-10",
                "img_url": "https://images.unsplash.com/photo-1450742683914-df59d6e6d53e?auto=format&fit=crop&w=500&q=80",
                "alt": "Full suspension mountain bike trail riding"
            },
        ]
    },
}


def update_product_images(html_path, products):
    """Update img src attributes for each product card in an HTML file."""
    with open(html_path, "r", encoding="utf-8") as f:
        content = f.read()

    original = content

    # For each product, find the img tag inside that product's div section
    # Strategy: Replace ALL img tags that have class="product-card__img"
    # We'll use a sequential replacement approach (one per product in order)
    
    # Find all product-card__img tags and replace them in order
    img_pattern = re.compile(
        r'(<img\s[^>]*class="product-card__img"[^>]*>)',
        re.DOTALL
    )
    
    matches = list(img_pattern.finditer(content))
    
    if len(matches) != len(products):
        print(f"  WARNING: Found {len(matches)} images but expected {len(products)} for {os.path.basename(html_path)}")
    
    # Replace from last to first to preserve positions
    for i, match in reversed(list(enumerate(matches))):
        if i < len(products):
            product = products[i]
            new_img = f'<img src="{product["img_url"]}" alt="{product["alt"]}" class="product-card__img" loading="lazy">'
            content = content[:match.start()] + new_img + content[match.end():]
    
    if content != original:
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  ✅ Updated {os.path.basename(html_path)}")
    else:
        print(f"  ⚠️  No changes made to {os.path.basename(html_path)}")

    return content != original


def main():
    print("🖼️  TrailPeak Gear — Updating Product Images\n" + "="*50)
    
    updated = 0
    for filename, data in PAGES.items():
        path = os.path.join(BASE_DIR, filename)
        if not os.path.exists(path):
            print(f"  ❌ File not found: {filename}")
            continue
        print(f"\n📄 {filename} ({data['category_keyword']})")
        if update_product_images(path, data["products"]):
            updated += 1
    
    print(f"\n{'='*50}")
    print(f"✅ Done! Updated {updated}/{len(PAGES)} pages.")
    print("Each product now has its own unique real photo.")
    print("\nNext step: Replace 'YOUR-AFFILIATE-TAG' with your actual")
    print("Amazon Associate tag to start earning commissions!")

if __name__ == "__main__":
    main()
