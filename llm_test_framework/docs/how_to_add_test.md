# How to Add a New Test Plugin

## Step 1: Create a new file in `tests/`
Create a python file (e.g., `tests/keyword_extraction.py`).

## Step 2: Implement the Test Class
Inherit from `BaseTest` and use the `@register_test` decorator.

```python
from ..core.base import BaseTest
from ..core.registry import register_test

@register_test("keyword_extraction")
class KeywordExtractionTest(BaseTest):
    
    @property
    def test_name(self) -> str:
        return "keyword_extraction"

    def prepare_data(self, config):
        # Return a TestDataset
        pass

    def run_test(self, dataset, llm_client):
        # Call llm_client.generate()
        # Return TestResults
        pass

    def analyze(self, results):
        # Return AnalysisReport
        pass
```

## Step 3: Add configuration
Add an entry to `config/test_config.yaml`:

```yaml
- name: "keyword_extraction"
  enabled: true
  config:
    keywords: ["AI", "Machine Learning"]
```

## Step 4: Run
Execute `python3 main.py`. The framework will automatically discover and run your new test!
