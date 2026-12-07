"""Tool: what every tool is. The MCP server knows tools only by this.

A subclass sets name, description, input_schema and read_only, and writes
call(). See README.md, "Add a tool".
"""

import abc
from typing import Any, Dict


class Tool(abc.ABC):
    name: str = ""
    description: str = ""
    input_schema: Dict[str, Any] = {"type": "object", "properties": {}}
    read_only: bool = True

    @abc.abstractmethod
    def call(self, args: Dict[str, Any]) -> str:
        ...

    def definition(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "inputSchema": self.input_schema,
            "annotations": {"readOnlyHint": self.read_only},
        }
