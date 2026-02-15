from typing import Dict, Type, Optional
from .base import BaseTest

class TestRegistry:
    """测试方法注册中心（Singleton）
    
    使用 register_test 装饰器自动注册测试类。
    """
    _registry: Dict[str, Type[BaseTest]] = {}

    @classmethod
    def register(cls, name: str, test_class: Type[BaseTest]):
        if name in cls._registry:
            raise ValueError(f"Test '{name}' already registered.")
        cls._registry[name] = test_class

    @classmethod
    def get_test(cls, name: str) -> Optional[Type[BaseTest]]:
        return cls._registry.get(name)

    @classmethod
    def get_all_tests(cls) -> Dict[str, Type[BaseTest]]:
        return cls._registry

def register_test(name: str):
    """注册测试方法的装饰器。
    
    Usage:
        @register_test("my_custom_test")
        class MyTest(BaseTest):
            ...
    """
    def decorator(cls):
        TestRegistry.register(name, cls)
        return cls
    return decorator
