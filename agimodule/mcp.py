"""MCP: answers JSON-RPC 2.0 messages (initialize, ping, tools/list, tools/call).

It knows nothing of HTTP, and knows tools only through ToolSource, so any
registry with find() and definitions() will do.
"""

from typing import Any, Dict, List, Optional, Protocol

from .tool import Tool

PROTOCOL_VERSION = "2025-06-18"

PARSE_ERROR = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "not JSON"}}


class ToolSource(Protocol):
    def find(self, name: str) -> Optional[Tool]: ...
    def definitions(self) -> List[Dict[str, Any]]: ...


def _error(mid: Any, code: int, message: str) -> Dict[str, Any]:
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


class McpServer:
    def __init__(self, tools: ToolSource, name: str, version: str):
        self._tools = tools
        self._name = name
        self._version = version

    def handle(self, payload: Any) -> Any:
        if isinstance(payload, list):
            answers = [a for a in (self.handle_one(m) for m in payload) if a is not None]
            return answers or None
        return self.handle_one(payload)

    def handle_one(self, msg: Any) -> Optional[Dict[str, Any]]:
        if not isinstance(msg, dict):
            return _error(None, -32600, "not a JSON-RPC message")
        method, mid, params = msg.get("method"), msg.get("id"), msg.get("params") or {}
        if mid is None:
            return None
        if method == "initialize":
            result = {
                "protocolVersion": params.get("protocolVersion", PROTOCOL_VERSION),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": self._name, "version": self._version},
            }
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": self._tools.definitions()}
        elif method == "tools/call":
            name = params.get("name")
            tool = self._tools.find(name)
            if tool is None:
                return _error(mid, -32602, f"no tool {name}")
            result = self._call(tool, params.get("arguments") or {})
        else:
            return _error(mid, -32601, f"no method {method}")
        return {"jsonrpc": "2.0", "id": mid, "result": result}

    @staticmethod
    def _call(tool: Tool, args: Dict[str, Any]) -> Dict[str, Any]:
        try:
            text = tool.call(args)
            return {"content": [{"type": "text", "text": str(text)}]}
        except Exception as e:
            return {"content": [{"type": "text", "text": str(e)}], "isError": True}
