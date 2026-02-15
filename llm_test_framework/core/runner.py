import yaml
import time
import os
import random
from typing import Dict, Any, List
from .base import BaseTest
from .registry import TestRegistry
from .interfaces import LLMClient, TestDataset, TestResults, AnalysisReport

# Mock LLM Client
class MockLLMClient(LLMClient):
    """Mock LLM Client for demonstration purposes."""
    
    def __init__(self, provider: str, api_key: str, model: str):
        self.provider = provider
        self.model = model
    
    def generate(self, prompt: str, **kwargs) -> str:
        """Simulate LLM generation based on simple rules."""
        if "husindnd" in prompt:
            # Needle in a haystack logic
            import re
            match = re.search(r"husindnd.*?(\d+)", prompt)
            if match:
                # Provide a random answer for "how many times?"
                return f"husindnd appeared {match.group(1)} times."
            # Random guess for mock
            return f"husindnd appeared {random.randint(1, 10)} times."
        
        elif len(prompt) > 1000:
            # Hallucination test mock
            return "This is a summary of the provided text. It seems coherent but might contain hallucinations about specific entities mentioned in the long context."
            
        return "Generic LLM response."

    def get_model_name(self) -> str:
        return self.model

class TestRunner:
    """测试执行引擎"""
    
    def __init__(self, settings_path: str, test_config_path: str):
        self.settings = self._load_config(settings_path)
        self.test_config = self._load_config(test_config_path)
        
        # Initialize LLM Client
        self.llm_client = MockLLMClient(
            provider=self.settings.get('llm', {}).get('provider', 'mock'),
            api_key=self.settings.get('llm', {}).get('api_key', ''),
            model=self.settings.get('llm', {}).get('model', 'mock-gpt')
        )
        
        self.execution_mode = self.settings.get('execution', {}).get('mode', 'sequential')
        self.output_dir = self.settings.get('execution', {}).get('output_dir', './results')
        os.makedirs(self.output_dir, exist_ok=True)

    def _load_config(self, path: str) -> Dict[str, Any]:
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def run(self):
        """Execute all enabled tests."""
        print(f"Starting test run with mode: {self.execution_mode}")
        
        tests_to_run = [t for t in self.test_config.get('tests', []) if t.get('enabled', False)]
        
        for test_cfg in tests_to_run:
            test_name = test_cfg['name']
            test_params = test_cfg.get('config', {})
            
            test_cls = TestRegistry.get_test(test_name)
            if not test_cls:
                print(f"Warning: Test '{test_name}' not found in registry. Skipping.")
                continue
            
            print(f"\n[Running Test]: {test_name}")
            test_instance = test_cls(config=test_params)
            
            try:
                # 1. Setup
                test_instance.setup()
                
                # 2. Prepare Data
                print("  - Preparing data...")
                dataset = test_instance.prepare_data(test_params)
                
                # 3. Run Test
                print("  - Running test...")
                results = test_instance.run_test(dataset, self.llm_client)
                
                # 4. Analyze
                print("  - Analyzing results...")
                report = test_instance.analyze(results)
                
                # 5. Output Report
                self._save_report(test_name, report)
                
            except Exception as e:
                print(f"Error running test '{test_name}': {e}")
            finally:
                # 6. Teardown
                test_instance.teardown()

    def _save_report(self, test_name: str, report: AnalysisReport):
        report_path = os.path.join(self.output_dir, f"{test_name}_report.txt")
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(f"Test Report: {test_name}\n")
            f.write("="*30 + "\n")
            f.write(f"Summary: {report.summary}\n")
            f.write("Details:\n")
            for k, v in report.details.items():
                f.write(f"  {k}: {v}\n")
        print(f"  - Report saved to {report_path}")
