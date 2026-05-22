import urllib.request
import urllib.parse
import re
import time

def find_asin(product_name):
    query = urllib.parse.quote(f'site:amazon.com/dp/ {product_name}')
    url = f'https://html.duckduckgo.com/html/?q={query}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        html = urllib.request.urlopen(req).read().decode('utf-8')
        # Look for amazon.com/dp/ASIN or amazon.com/gp/product/ASIN
        match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', html)
        if match:
            return match.group(1)
    except Exception as e:
        print(f"Error: {e}")
    return None

print(find_asin('Salomon X Ultra 4 Mid GTX'))
