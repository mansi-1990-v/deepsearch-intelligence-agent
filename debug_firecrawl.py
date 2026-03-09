import os
from firecrawl import FirecrawlApp
from dotenv import load_dotenv

load_dotenv()

def debug():
    api_key = os.getenv("FIRECRAWL_API_KEY")
    app = FirecrawlApp(api_key=api_key)
    print(f"Object type: {type(app)}")
    print(f"Attributes: {dir(app)}")
    
    try:
        res = app.scrape_url("https://example.com")
        print("scrape_url exists")
    except AttributeError:
        print("scrape_url missing")
        
    try:
        res = app.scrape("https://example.com")
        print("scrape exists")
    except AttributeError:
        print("scrape missing")

if __name__ == "__main__":
    debug()
