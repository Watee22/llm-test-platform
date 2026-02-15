from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseAnalyzer(ABC):
    """基类分析器"""
    
    @abstractmethod
    def analyze(self, results: Dict[str, Any]) -> Dict[str, Any]:
        pass
