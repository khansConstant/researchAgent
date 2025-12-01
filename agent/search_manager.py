# agent/search_manager.py
from agent.serp_handler import SerpHandler
from agent.twitter_handler import TwitterHandler
from utils.rate_limiter import RateLimiter

class SearchManager:
    def __init__(self, serp_api_key=None, twitter_bearer=None):
        # Initialize SerpAPI handler
        self.serp = SerpHandler(serp_api_key) if serp_api_key else None
        self.serp_limiter = RateLimiter(max_calls=250, period=30*24*60*60)  # 250 per month

        # Initialize Twitter handler
        self.twitter = TwitterHandler(twitter_bearer) if twitter_bearer else None
        self.twitter_limiter = RateLimiter(max_calls=100, period=30*24*60*60)  # 100 per month

    def enrich_person(self, name: str):
        """Enrich a person profile using news and tweets."""
        result = {}

        # SerpAPI news
        if self.serp and self.serp_limiter.allow():
            result['news'] = self.serp.search_news(name)
        else:
            result['news'] = []
            if self.serp:
                print("⚠️ SerpAPI monthly limit reached.")

        # Twitter
        if self.twitter and self.twitter_limiter.allow():
            result['tweets'] = self.twitter.search_tweets(name)
        else:
            result['tweets'] = []
            if self.twitter:
                print("⚠️ Twitter search limit reached or token not provided.")

        return result

    def enrich_company(self, company_name: str):
        """Enrich a company profile using news and web scraping."""
        result = {}

        # SerpAPI news
        if self.serp and self.serp_limiter.allow():
            result['news'] = self.serp.search_news(company_name)
        else:
            result['news'] = []
            if self.serp:
                print("⚠️ SerpAPI monthly limit reached.")

        # Optional: add scraping handler later
        result['web'] = []  # You can populate with scrape_handler if needed

        return result
