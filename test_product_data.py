import urllib.request
import urllib.parse
import re
import json

def get_product_data(product_name):
    result = {'asin': None, 'image': None}
    
    # 1. Get ASIN
    try:
        query = urllib.parse.quote(f'site:amazon.com/dp/ {product_name}')
        url = f'https://html.duckduckgo.com/html/?q={query}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', html)
        if match:
            result['asin'] = match.group(1)
    except Exception as e:
        pass

    # 2. Get Image
    try:
        # We can search DuckDuckGo images. But DDG image search requires a vqd token.
        # Let's try duckduckgo html image search if possible, or just a generic image placeholder
        # Since I can't easily scrape images without a library, I'll use a simpler approach.
        pass
    except Exception:
        pass
        
    return result

print(get_product_data('Salomon X Ultra 4 Mid GTX'))
