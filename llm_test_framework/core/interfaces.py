from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field

@dataclass
class TestDataset:
    """数据集模型"""
    data: Any
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class TestResults:
    """测试结果模型"""
    raw_output: Any
    metrics: Dict[str, Any] = field(default_factory=dict)
    
@dataclass
class AnalysisReport:
    """分析报告模型"""
    summary: str
    details: Dict[str, Any] = field(default_factory=dict)
    artifacts: List[str] = field(default_factory=list)

class LLMClient(ABC):
    """LLM客户端抽象接口"""
    
    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """生成回复"""
        pass
        
    @abstractmethod
    def get_model_name(self) -> str:
        """获取模型名称"""
        pass

class DataGenerator(ABC):
    """数据生成器接口"""
    
    @abstractmethod
    def generate(self, config: Dict[str, Any]) -> Any:
        """生成数据"""
        pass
