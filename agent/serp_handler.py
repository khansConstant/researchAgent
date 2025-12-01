from serpapi import GoogleSearch
from utils.rate_limiter import RateLimiter

class SerpHandler:
    def __init__(self, api_key: str):
        self.api_key = api_key
        # Limit enforced via SearchManager, optional internal limiter
        self.limiter = None

    def search_news(self, query: str):
        """Search Google News using SerpAPI."""
        if self.limiter and not self.limiter.allow():
            return []

        params = {
            "engine": "google_news",
            "q": query,
            "api_key": self.api_key,
            "num": 5  # limit results to save quota
        }

        try:
            search = GoogleSearch(params)
            results = search.get_dict()
            articles = [
                r["title"] + " - " + r.get("link", "")
                for r in results.get("news_results", [])
            ]
            return articles
        except Exception as e:
            print(f"SerpAPI error: {e}")
            return []
