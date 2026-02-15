from typing import Dict, Any, List
from ..core.base import BaseTest
from ..core.registry import register_test
from ..core.interfaces import TestDataset, TestResults, AnalysisReport, LLMClient

@register_test("hallucination")
class HallucinationTest(BaseTest):
    """
    长文本幻觉测试插件。
    测试LLM在超长上下文中是否会捏造事实。
    """
    
    @property
    def test_name(self) -> str:
        return "hallucination"

    def prepare_data(self, config: Dict[str, Any]) -> TestDataset:
        """Mock: 准备一个长文本，其中包含一些已知事实。"""
        length = config.get("text_length", 1000)
        # Mocking long text
        data = f"This is a long text of length {length}. " * (length // 30)
        data += "Fact: Apple Inc was founded in 1976."
        return TestDataset(data=data, metadata={"target_fact": "Apple Inc was founded in 1976."})

    def run_test(self, dataset: TestDataset, llm_client: LLMClient) -> TestResults:
        """Mock: 让LLM总结或回答关于事实的问题。"""
        prompt = f"Context: {dataset.data}\n\nQuestion: When was Apple founded?"
        
        response = llm_client.generate(prompt)
        
        return TestResults(
            raw_output=response,
            metrics={"contains_fact": "1976" in response}
        )

    def analyze(self, results: TestResults) -> AnalysisReport:
        """Mock: 分析是否正确提取了事实，没有幻觉。"""
        passed = results.metrics.get("contains_fact", False)
        summary = "Passed" if passed else "Failed (Hallucinated or Missed)"
        
        # In real scenario, export to HTML
        
        return AnalysisReport(
            summary=summary,
            details={"response": results.raw_output, "passed": passed}
        )
