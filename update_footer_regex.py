import os
import re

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

NEW_COMPANY = """<h4 class="footer__col-title">Company</h4>
          <div class="footer__links">
            <a href="about.html">About Us</a>
            <a href="about.html">How We Test</a>
            <a href="mailto:contact@trailpeak.com">Contact</a>
            <a href="privacy.html">Privacy Policy</a>
          </div>"""

def main():
    for page in PAGES:
        path = os.path.join(BASE_DIR, page)
        if not os.path.exists(path): continue
            
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Regex to match the Company footer section
        pattern = r'<h4 class="footer__col-title">Company</h4>\s*<div class="footer__links">.*?</div>'
        
        new_content = re.sub(pattern, NEW_COMPANY, content, flags=re.DOTALL)
            
        if new_content != content:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated footer in {page}")

if __name__ == "__main__":
    main()
