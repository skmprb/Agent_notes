# Exception Handling and Recovery - Python Example
# Minimal implementation of retry, fallback, and circuit breaker patterns

import time
import random
from typing import Callable, Any

# Example 1: Retry with Exponential Backoff
def retry_with_backoff(func: Callable, max_retries: int = 3, base_delay: float = 1.0) -> Any:
    """Retry function with exponential backoff for transient failures."""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            delay = base_delay * (2 ** attempt)
            print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
            time.sleep(delay)

# Simulated unreliable API
def unreliable_api_call():
    if random.random() < 0.7:  # 70% failure rate
        raise ConnectionError("API temporarily unavailable")
    return {"data": "Success!"}

print("Example 1: Retry with Exponential Backoff")
try:
    result = retry_with_backoff(unreliable_api_call)
    print(f"✓ Success: {result}")
except Exception as e:
    print(f"✗ Failed after retries: {e}")

# Example 2: Fallback Pattern
def call_with_fallback(primary: Callable, fallback: Callable) -> Any:
    """Try primary function, use fallback if it fails."""
    try:
        return primary()
    except Exception as e:
        print(f"Primary failed: {e}. Using fallback...")
        return fallback()

def primary_search(query: str):
    raise TimeoutError("Search API timeout")

def fallback_search(query: str):
    return {"results": ["Cached result 1", "Cached result 2"]}

print("\nExample 2: Fallback Pattern")
result = call_with_fallback(
    lambda: primary_search("AI agents"),
    lambda: fallback_search("AI agents")
)
print(f"✓ Result: {result}")

# Example 3: Circuit Breaker
class CircuitBreaker:
    """Prevents repeated calls to failing service."""
    def __init__(self, failure_threshold: int = 3, timeout: int = 60):
        self.failure_count = 0
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.last_failure_time = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, func: Callable) -> Any:
        if self.state == "OPEN":
            if time.time() - self.last_failure_time > self.timeout:
                self.state = "HALF_OPEN"
                print("Circuit HALF_OPEN, testing service...")
            else:
                raise Exception("Circuit breaker OPEN - service unavailable")
        
        try:
            result = func()
            if self.state == "HALF_OPEN":
                self.state = "CLOSED"
                self.failure_count = 0
                print("Circuit CLOSED - service recovered")
            return result
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = time.time()
            if self.failure_count >= self.failure_threshold:
                self.state = "OPEN"
                print(f"Circuit OPEN after {self.failure_count} failures")
            raise

print("\nExample 3: Circuit Breaker")
breaker = CircuitBreaker(failure_threshold=2)

def failing_service():
    raise ConnectionError("Service down")

for i in range(5):
    try:
        breaker.call(failing_service)
    except Exception as e:
        print(f"Call {i+1}: {e}")
    time.sleep(0.1)
