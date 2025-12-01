import time

class RateLimiter:
    """
    Simple rate limiter.
    max_calls: maximum calls allowed in the period
    period: time period in seconds
    """
    def __init__(self, max_calls: int, period: int):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
    
    def allow(self) -> bool:
        """Return True if a call is allowed."""
        now = time.time()
        # Remove calls outside the period
        self.calls = [t for t in self.calls if now - t < self.period]

        if len(self.calls) < self.max_calls:
            self.calls.append(now)
            return True
        return False
