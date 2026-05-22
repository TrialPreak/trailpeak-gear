from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import re
import urllib.parse

def get_asin_selenium(product_name):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    query = urllib.parse.quote(f'site:amazon.com/dp/ {product_name}')
    url = f'https://html.duckduckgo.com/html/?q={query}'
    
    try:
        driver.get(url)
        time.sleep(2) # Let page load
        html = driver.page_source
        
        match = re.search(r'amazon\.com/(?:dp|gp/product)/([A-Z0-9]{10})', html)
        if match:
            return match.group(1)
            
        match2 = re.search(r'(?:dp|gp%2Fproduct)%2F([A-Z0-9]{10})', html)
        if match2:
            return match2.group(1)
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()
        
    return None

print(get_asin_selenium('Salomon X Ultra 4 Mid GTX'))
