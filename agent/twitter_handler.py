import tweepy

class TwitterHandler:
    def __init__(self, bearer_token=None):
        if not bearer_token:
            print("⚠️  Twitter Bearer Token not provided. Twitter search will be skipped.")
            self.client = None
        else:
            self.client = tweepy.Client(bearer_token=bearer_token)

    def search_tweets(self, query, max_results=10):
        if not self.client:
            return []  # Skip if no token
        try:
            # Twitter API requires min 10 tweets
            max_results = max(10, max_results)
            response = self.client.search_recent_tweets(query=query, max_results=max_results)
            tweets = [t.text for t in response.data] if response.data else []
            return tweets
        except Exception as e:
            print(f"Twitter search error: {e}")
            return []
