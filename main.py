import os
from dotenv import load_dotenv
from agent.agent_core import ResearchAgent

load_dotenv()

serp_api_key = os.getenv("SERPAPI_KEY")
twitter_bearer = os.getenv("TWITTER_BEARER")

agent = ResearchAgent(serp_api_key, twitter_bearer)

# Test
print(agent.enrich_person("narendra modi"))
# print(agent.enrich_company("OpenAI", website="https://openai.com"))
