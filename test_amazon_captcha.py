import urllib.request
import gzip
from io import BytesIO

def check_amazon():
    url = f'https://www.amazon.com/dp/B08LKC6PP1'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        response = urllib.request.urlopen(req)
        html = response.read().decode('utf-8', errors='ignore')
        if "captcha" in html.lower():
            print("Captcha detected")
        else:
            print("No captcha, length:", len(html))
    except Exception as e:
        print(f"Error: {e}")

check_amazon()
