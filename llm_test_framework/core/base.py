from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from .interfaces import TestDataset, TestResults, AnalysisReport, LLMClient

class BaseTest(ABC):
    """所有测试方法的基类。
    
    所有新的测试方法必须继承此类并实现以下四个抽象方法：
    1. test_name (property)
    2. prepare_data
    3. run_test
    4. analyze
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化测试类
        :param config: 测试专用配置，通常来自 config/test_config.yaml
        """
        self.config = config or {}

    @property
    @abstractmethod
    def test_name(self) -> str:
        """测试方法名称（唯一标识）"""
        pass

    @abstractmethod
    def prepare_data(self, config: Dict[str, Any]) -> TestDataset:
        """准备测试数据"""
        pass

    @abstractmethod
    def run_test(self, dataset: TestDataset, llm_client: LLMClient) -> TestResults:
        """执行测试"""
        pass

    @abstractmethod
    def analyze(self, results: TestResults) -> AnalysisReport:
        """分析结果"""
        pass

    def setup(self):
        """测试前的钩子方法（可选）"""
        pass

    def teardown(self):
        """测试后的钩子方法（可选）"""
        pass
