import os
import re
import time
from googlesearch import search

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PAGES = [
    "best-hiking-boots.html",
    "best-camping-tents.html",
    "best-hiking-backpacks.html",
    "best-trail-running-shoes.html",
    "best-gps-watches.html",
    "best-jackets.html",
    "best-sleeping-bags.html",
    "best-cycling.html"
]

def get_asin_with_google(product_name):
    query = f'site:amazon.com/dp/ "{product_name}"'
    try:
        # Get top 2 results
        for url in search(query, num_results=2, lang="en", timeout=10):
            # Look for ASIN in URL
            match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', url)
            if match:
                return match.group(1)
    except Exception as e:
        print(f"Error fetching Google for {product_name}: {e}")
    return None

def update_amazon_links_google(content, page_name):
    chunks = content.split('<h3 class="product-card__name">')
    if len(chunks) <= 1: return content
        
    new_content = chunks[0]
    updated_count = 0
    
    for chunk in chunks[1:]:
        name_match = re.match(r'([^<]+)</h3>', chunk)
        if not name_match:
            new_content += '<h3 class="product-card__name">' + chunk
            continue
            
        product_name = name_match.group(1).strip()
        link_pattern = r'href="https://www.amazon.com/s\?k=[^"]+&tag=[^"]+"'
        
        if re.search(link_pattern, chunk):
            print(f"  [{page_name}] Fetching ASIN for: {product_name}...")
            asin = get_asin_with_google(product_name)
            time.sleep(2) # rate limit prevention
            
            if asin:
                print(f"  -> Found ASIN: {asin}")
                new_url = f'href="https://www.amazon.com/dp/{asin}/?tag=YOUR-AFFILIATE-TAG"'
                chunk = re.sub(link_pattern, new_url, chunk)
                updated_count += 1
            else:
                print(f"  -> No ASIN found for {product_name}.")
                
        new_content += '<h3 class="product-card__name">' + chunk
        
    return new_content

def main():
    print("Updating remaining Amazon links with Google Search...")
    for page in PAGES:
        path = os.path.join(BASE_DIR, page)
        if not os.path.exists(path): continue
            
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        original = content
        content = update_amazon_links_google(content, page)
            
        if content != original:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Saved updates for {page}\n")
        else:
            print(f"⚠️ No changes needed for {page}\n")

if __name__ == "__main__":
    main()
