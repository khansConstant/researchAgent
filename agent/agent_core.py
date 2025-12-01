from agent.search_manager import SearchManager

class ResearchAgent:
    def __init__(self, serp_api_key: str, twitter_bearer: str):
        self.manager = SearchManager(serp_api_key, twitter_bearer)

    def enrich_person(self, name: str):
        return self.manager.enrich_person(name)

    def enrich_company(self, name: str, website: str = None):
        return self.manager.enrich_company(name, website)
