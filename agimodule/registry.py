"""Tool registry: the tools this module has, by name."""

from typing import Any, Dict, List, Optional

from .tool import Tool


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}

    def add(self, tool: Tool) -> "ToolRegistry":
        if tool.name in self._tools:
            raise ValueError(f"two tools named {tool.name}")
        self._tools[tool.name] = tool
        return self

    def find(self, name: str) -> Optional[Tool]:
        return self._tools.get(name)

    def definitions(self) -> List[Dict[str, Any]]:
        return [t.definition() for t in self._tools.values()]
