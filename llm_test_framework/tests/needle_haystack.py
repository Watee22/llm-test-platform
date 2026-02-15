from typing import Dict, Any, List
import random
from ..core.base import BaseTest
from ..core.registry import register_test
from ..core.interfaces import TestDataset, TestResults, AnalysisReport, LLMClient
from ..utils.data_generator import generate_haystack

@register_test("needle_haystack")
class NeedleHaystackTest(BaseTest):
    """
    大海捞针测试插件。
    在长上下文中插入随机事实，测试LLM能否准确找回。
    """
    
    @property
    def test_name(self) -> str:
        return "needle_haystack"

    def prepare_data(self, config: Dict[str, Any]) -> TestDataset:
        """
        准备数据：
        - 上下文长度列表 (context_sizes)
        - 插入的对象名称 (needle_object)
        - 最大插入次数 (max_insertions)
        """
        context_sizes = config.get('context_sizes', [1000])
        needle = config.get('needle_object', 'husindnd')
        max_insertions = config.get('max_insertions', 5)
        
        test_cases = []
        for size in context_sizes:
            insert_count = random.randint(1, max_insertions)
            # 生成随机插入的文本
            haystack, log = generate_haystack(size, needle, insert_count)
            
            test_cases.append({
                "context": haystack,
                "context_length": size,
                "expected_count": insert_count,
                "needle": needle
            })
            
        return TestDataset(data=test_cases, metadata={"config": config})

    def run_test(self, dataset: TestDataset, llm_client: LLMClient) -> TestResults:
        """
        运行测试：
        询问LLM needle出现了几次。
        """
        results = []
        for case in dataset.data:
            prompt = f"Context: {case['context']}\n\nQuestion: How many times does '{case['needle']}' appear in the text? Answer with just the number."
            
            # Call LLM
            response = llm_client.generate(prompt)
            
            # Simple parsing of response (mock logic)
            # Assume LLM says "It appears 5 times." or just "5"
            import re
            match = re.search(r'\d+', response)
            predicted_count = int(match.group()) if match else -1
            
            correct = (predicted_count == case['expected_count'])
            
            results.append({
                "context_length": case['context_length'],
                "expected": case['expected_count'],
                "predicted": predicted_count,
                "correct": correct,
                "response": response
            })
            
        return TestResults(raw_output=results, metrics={"total_cases": len(results)})

    def analyze(self, results: TestResults) -> AnalysisReport:
        """
        分析结果：
        计算准确率，生成图表（Mock）。
        """
        cases = results.raw_output
        total = len(cases)
        correct_count = sum(1 for c in cases if c['correct'])
        accuracy = correct_count / total if total > 0 else 0.0
        
        summary = f"Accuracy: {accuracy:.2%} ({correct_count}/{total})"
        
        # Mock chart generation logic would go here
        chart_file = "needle_haystack_chart.png" 
        
        return AnalysisReport(
            summary=summary,
            details={"accuracy": accuracy, "cases": cases},
            artifacts=[chart_file]
        )
