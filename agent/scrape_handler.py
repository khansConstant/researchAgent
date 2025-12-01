import requests
from bs4 import BeautifulSoup

class ScrapeHandler:
    def scrape_website(self, url: str):
        try:
            r = requests.get(url, timeout=5)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "html.parser")
            # Extract all text for simplicity
            return ' '.join([p.get_text() for p in soup.find_all('p')])
        except Exception as e:
            return f"Error scraping {url}: {str(e)}"
