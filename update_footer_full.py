import os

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

FULL_FOOTER = """  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div>
          <img src="images/logo.png" alt="TrialPeak Logo" class="footer__brand-img">
          <p style="font-size: 0.85rem; color: var(--text-secondary); max-width: 280px;">Your trusted guide to the outdoors. Expert reviews, honest advice, and the best gear for your next adventure.</p>
        </div>
        <div>
          <h4 class="footer__col-title">Categories</h4>
          <div class="footer__links">
            <a href="best-hiking-boots.html">Footwear</a>
            <a href="best-camping-tents.html">Shelters & Tents</a>
            <a href="best-hiking-backpacks.html">Backpacks</a>
            <a href="best-jackets.html">Apparel</a>
          </div>
        </div>
        <div>
          <h4 class="footer__col-title">Company</h4>
          <div class="footer__links">
            <a href="about.html">About Us</a>
            <a href="about.html">How We Test</a>
            <a href="mailto:contact@trailpeak.com">Contact</a>
            <a href="privacy.html">Privacy Policy</a>
          </div>
        </div>
      </div>
      <div class="footer__bottom">
        <div class="footer__copy">© 2025 TrailPeak Gear. All rights reserved.</div>
        <div class="footer__disclaimer">
          TrailPeak Gear is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.
        </div>
      </div>
    </div>
  </footer>"""

SIMPLE_FOOTER = """  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer__bottom">
        <div class="footer__copy">© 2025 TrailPeak Gear. All rights reserved.</div>
        <div class="footer__disclaimer">
          TrailPeak Gear is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com.
        </div>
      </div>
    </div>
  </footer>"""

def main():
    for page in PAGES:
        path = os.path.join(BASE_DIR, page)
        if not os.path.exists(path): continue
            
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if SIMPLE_FOOTER in content:
            new_content = content.replace(SIMPLE_FOOTER, FULL_FOOTER)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Added full footer to {page}")

if __name__ == "__main__":
    main()
