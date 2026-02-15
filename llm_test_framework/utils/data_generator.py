import random
from typing import List, Tuple
from ..core.interfaces import DataGenerator

class MockDataGenerator(DataGenerator):
    """Simple mock data generator for testing purposes."""
    
    def generate(self, config: dict) -> List[str]:
        count = config.get('count', 10)
        return [f"Test Data Item {i}" for i in range(count)]

def generate_haystack(context_length: int, needle: str, insertions: int) -> Tuple[str, List[Tuple[str, int]]]:
    """
    Generates a haystack (long text) with a needle inserted at random positions.
    Returns: (text, list of (needle, position))
    """
    base_text = "This is a long context text repeating itself to fill space. " * (context_length // 50)
    actual_text = base_text[:context_length]
    
    positions = sorted(random.sample(range(len(actual_text)), insertions))
    
    # Simple insertion simulation (just append for mock simplicity or replace)
    # Ideally, we split and insert.
    parts = []
    last_pos = 0
    insertion_log = []
    
    for pos in positions:
        parts.append(actual_text[last_pos:pos])
        parts.append(f" {needle} ")
        insertion_log.append((needle, pos))
        last_pos = pos
        
    parts.append(actual_text[last_pos:])
    
    final_text = "".join(parts)
    return final_text, insertion_log
