import urllib.request

def check_amazon_widget(asin):
    url = f"https://ws-na.amazon-adsystem.com/widgets/q?_encoding=UTF8&ASIN={asin}&Format=_SL500_&ID=AsinImage&MarketPlace=US&ServiceVersion=20070822&WS=1&tag=mytag-20"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        print("Status:", response.status)
        print("Content-Type:", response.getheader('Content-Type'))
        content = response.read()
        print("Length:", len(content))
        # Check if it returns a 1x1 pixel or real image
        if len(content) < 1000:
            print("Warning: Might be a tiny/missing image")
        else:
            print("Success! Got image data.")
    except Exception as e:
        print("Error:", e)

check_amazon_widget('B08LKC6PP1')
