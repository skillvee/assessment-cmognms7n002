import functools
from typing import Callable, Dict, Any

class ToolRegistry:
    _tools: Dict[str, Callable] = {}

    @classmethod
    def register_tool(cls, name: str):
        def decorator(func: Callable):
            cls._tools[name] = func
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                return func(*args, **kwargs)
            return wrapper
        return decorator

    @classmethod
    def get_tool(cls, name: str) -> Callable:
        if name not in cls._tools:
            raise ValueError(f"Tool '{name}' not found in registry")
        return cls._tools[name]

# The Supervisor Agent uses this registry to invoke tools dynamically
def list_available_tools():
    return list(ToolRegistry._tools.keys())