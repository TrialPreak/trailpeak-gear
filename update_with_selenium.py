import os
import re
import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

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

def setup_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def get_asin_selenium(driver, product_name):
    query = urllib.parse.quote(f'site:amazon.com/dp/ "{product_name}"')
    url = f'https://html.duckduckgo.com/html/?q={query}'
    
    try:
        driver.get(url)
        time.sleep(2) # Prevent bot detection
        
        # Check if we hit DDG captcha/block
        if "rate limit" in driver.page_source.lower() or "captcha" in driver.page_source.lower():
            print("  [!] Hit bot protection. Pausing for 5 seconds...")
            time.sleep(5)
            driver.get(url)
            time.sleep(2)
            
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        # Extract links
        for a in soup.find_all('a', href=True):
            href = a['href']
            # Look for ASIN in the actual href or the duckduckgo redirect url
            match = re.search(r'(?:dp|gp%2Fproduct)%2F([A-Z0-9]{10})', href)
            if match:
                return match.group(1)
            match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', href)
            if match:
                return match.group(1)
                
    except Exception as e:
        print(f"Error fetching ASIN for {product_name}: {e}")
        
    return None

def update_amazon_links(driver, content, page_name):
    chunks = content.split('<h3 class="product-card__name">')
    if len(chunks) <= 1: return content
        
    new_content = chunks[0]
    
    for chunk in chunks[1:]:
        name_match = re.match(r'([^<]+)</h3>', chunk)
        if not name_match:
            new_content += '<h3 class="product-card__name">' + chunk
            continue
            
        product_name = name_match.group(1).strip()
        link_pattern = r'href="https://www.amazon.com/s\?k=[^"]+&tag=[^"]+"'
        
        if re.search(link_pattern, chunk):
            print(f"  Fetching ASIN for: {product_name}...")
            asin = get_asin_selenium(driver, product_name)
            
            if asin:
                print(f"  -> Found ASIN: {asin}")
                new_url = f'href="https://www.amazon.com/dp/{asin}/?tag=YOUR-AFFILIATE-TAG"'
                chunk = re.sub(link_pattern, new_url, chunk)
            else:
                print(f"  -> No ASIN found for {product_name}")
                
        new_content += '<h3 class="product-card__name">' + chunk
        
    return new_content

def main():
    print("Starting Selenium to update remaining Amazon links...")
    driver = setup_driver()
    
    try:
        for page in PAGES:
            path = os.path.join(BASE_DIR, page)
            if not os.path.exists(path): continue
                
            print(f"\nProcessing {page}...")
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original = content
            content = update_amazon_links(driver, content, page)
                
            if content != original:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✅ Saved updates for {page}")
            else:
                print(f"⚠️ No changes needed for {page}")
    finally:
        driver.quit()
        print("Done!")

if __name__ == "__main__":
    main()
