import os
from firecrawl import FirecrawlApp
from dotenv import load_dotenv

load_dotenv()

class DeepSearchCrawler:
    def __init__(self):
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            raise ValueError("FIRECRAWL_API_KEY is not set.")
        print(f"[DEBUG] Initializing DeepSearchCrawler with key: {api_key[:5]}...")
        self.app = FirecrawlApp(api_key=api_key)

    def execute_scrape(self, url: str):
        """Scrape a URL with robust method search and a direct API fallback."""
        print(f"--- DEBUG: Calling FireCrawl for {url} ---")
        methods = ['scrape_url', 'scrape']
        for method_name in methods:
            method = getattr(self.app, method_name, None)
            if method:
                print(f"--- DEBUG: Found method {method_name} ---")
                try:
                    # Older style
                    return method(url, params={'formats': ['markdown']})
                except TypeError as e:
                    print(f"--- DEBUG: TypeError with params dict: {e}. Trying direct kwargs... ---")
                    try:
                        # Newer style
                        return method(url, formats=['markdown'])
                    except Exception as inner_e:
                        print(f"--- DEBUG: Direct kwargs also failed: {inner_e} ---")
                except Exception as e:
                    print(f"--- DEBUG: Method {method_name} failed: {e} ---")
                    continue
        
        # FINAL FALLBACK: Direct API call if SDK is acting up
        print("--- DEBUG: SDK methods failed. Using direct API call fallback. ---")
        import requests
        api_key = os.getenv("FIRECRAWL_API_KEY")
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "url": url,
            "formats": ["markdown"]
        }
        response = requests.post("https://api.firecrawl.dev/v1/scrape", headers=headers, json=payload)
        
        if response.status_code == 200:
            return response.json().get('data', {})
        else:
            raise Exception(f"Direct API call failed: {response.status_code} - {response.text}")
    def execute_crawl(self, url: str, limit: int = 10):
        """Crawl a site starting from a URL."""
        methods = ['crawl_url', 'crawl']
        for method_name in methods:
            method = getattr(self.app, method_name, None)
            if method:
                return method(url, params={'limit': limit, 'scrapeOptions': {'formats': ['markdown']}})
        raise AttributeError("Could not find a valid crawl method.")
