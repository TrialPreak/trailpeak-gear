import urllib.request
import re
import gzip
from io import BytesIO

def get_amazon_image(asin):
    url = f'https://www.amazon.com/dp/{asin}'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate, br'
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        response = urllib.request.urlopen(req)
        if response.info().get('Content-Encoding') == 'gzip':
            buf = BytesIO(response.read())
            f = gzip.GzipFile(fileobj=buf)
            html = f.read().decode('utf-8', errors='ignore')
        else:
            html = response.read().decode('utf-8', errors='ignore')
        
        # Try to find the main image URL
        # Look for "large":"https://m.media-amazon.com/images/I/xxxx.jpg" or similar
        match = re.search(r'"large":"(https://m\.media-amazon\.com/images/I/[^"]+\.jpg)"', html)
        if match:
            return match.group(1)
        
        # Alternative pattern
        match = re.search(r'data-old-hires="(https://m\.media-amazon\.com/images/I/[^"]+\.jpg)"', html)
        if match:
            return match.group(1)
            
    except Exception as e:
        print(f"Error fetching {asin}: {e}")
    return None

print(get_amazon_image('B08LKC6PP1'))
