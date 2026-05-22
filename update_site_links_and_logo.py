import os
import re
import urllib.request
import urllib.parse
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PAGES = [
    "index.html",
    "best-hiking-boots.html",
    "best-camping-tents.html",
    "best-hiking-backpacks.html",
    "best-trail-running-shoes.html",
    "best-gps-watches.html",
    "best-jackets.html",
    "best-sleeping-bags.html",
    "best-cycling.html"
]

def get_asin_for_product(product_name):
    try:
        query = urllib.parse.quote(f'site:amazon.com/dp/ {product_name}')
        url = f'https://html.duckduckgo.com/html/?q={query}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8', errors='ignore')
        
        # Look for ASINs in the search results
        match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', html)
        if match:
            return match.group(1)
            
        # Sometimes it's encoded in the duckduckgo redirect url
        match2 = re.search(r'(?:dp|gp%2Fproduct)%2F([A-Z0-9]{10})', html)
        if match2:
            return match2.group(1)
    except Exception as e:
        print(f"Error fetching ASIN for {product_name}: {e}")
    return None

def update_logo_in_html(content):
    # Header logo
    old_header = r'<a href="index.html" class="header__logo">\s*<div class="header__logo-icon">⛰️</div>\s*TrailPeak<span>\.</span>\s*</a>'
    new_header = '<a href="index.html" class="header__logo">\n        <img src="images/logo.png" alt="TrialPeak Logo" class="header__logo-img">\n      </a>'
    content = re.sub(old_header, new_header, content, flags=re.DOTALL)
    
    # Footer logo
    old_footer = r'<div class="footer__brand-name">TrailPeak<span>\.</span></div>'
    new_footer = '<img src="images/logo.png" alt="TrialPeak Logo" class="footer__brand-img">'
    content = re.sub(old_footer, new_footer, content, flags=re.DOTALL)
    return content

def update_amazon_links(content):
    # Find all product cards with names and amazon links
    # <h3 class="product-card__name">Name</h3>
    # ...
    # href="https://www.amazon.com/s?k=...&tag=..."
    
    # Let's find all amazon search links and the product name above them
    # Because of regex complexity across multiple lines, we can iterate over the file line by line or chunk by chunk
    chunks = content.split('<h3 class="product-card__name">')
    
    if len(chunks) <= 1:
        return content # No products
        
    new_content = chunks[0]
    
    for chunk in chunks[1:]:
        # extract product name
        name_match = re.match(r'([^<]+)</h3>', chunk)
        if not name_match:
            new_content += '<h3 class="product-card__name">' + chunk
            continue
            
        product_name = name_match.group(1).strip()
        
        # Find the amazon link in this chunk
        link_pattern = r'href="https://www.amazon.com/s\?k=[^"]+&tag=[^"]+"'
        
        if re.search(link_pattern, chunk):
            print(f"  Fetching ASIN for: {product_name}...")
            asin = get_asin_for_product(product_name)
            time.sleep(1.5) # respect rate limits
            
            if asin:
                print(f"  -> Found ASIN: {asin}")
                new_url = f'href="https://www.amazon.com/dp/{asin}/?tag=YOUR-AFFILIATE-TAG"'
                chunk = re.sub(link_pattern, new_url, chunk)
            else:
                print(f"  -> No ASIN found for {product_name}, keeping search link.")
                
        new_content += '<h3 class="product-card__name">' + chunk
        
    return new_content

def main():
    print("Updating logos and exact Amazon links...")
    for page in PAGES:
        path = os.path.join(BASE_DIR, page)
        if not os.path.exists(path):
            continue
            
        print(f"\nProcessing {page}...")
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        original = content
        
        # 1. Update Logo
        content = update_logo_in_html(content)
        
        # 2. Update Amazon Links
        if page != "index.html":
            content = update_amazon_links(content)
            
        if content != original:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Saved updates for {page}")
        else:
            print(f"⚠️ No changes needed for {page}")

if __name__ == "__main__":
    main()
