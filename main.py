import os
import sys

# Add current directory to path so imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from llm_test_framework.core.runner import TestRunner
import llm_test_framework.tests  # This triggers auto-discovery

def main():
    print("Initializing LLM Test Framework...")
    
    settings_path = "llm_test_framework/config/settings.yaml"
    test_config_path = "llm_test_framework/config/test_config.yaml"
    
    runner = TestRunner(settings_path, test_config_path)
    runner.run()
    
    print("\nTest Run Complete. Check 'results/' directory for details.")

if __name__ == "__main__":
    main()
