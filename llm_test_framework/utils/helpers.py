import random
import string
import time

def generate_random_string(length: int) -> str:
    """Generate a random string of fixed length."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def mock_llm_response(prompt: str, delay_ms: int = 100) -> str:
    """Mock LLM response with simulated latency."""
    time.sleep(delay_ms / 1000.0)
    return "This is a mock response from the LLM."
