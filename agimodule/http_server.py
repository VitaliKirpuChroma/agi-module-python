"""HTTP: GET /health and POST /mcp on 127.0.0.1.

It only moves bytes: the key check is the Authenticator's, the answers
are the McpHandler's.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable, Dict, Optional, Protocol

from .mcp import PARSE_ERROR


class Authenticator(Protocol):
    def allows(self, authorization: str) -> bool: ...


class McpHandler(Protocol):
    def handle(self, payload: Any) -> Any: ...


class ModuleServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, mcp: McpHandler, auth: Authenticator, health: Dict[str, Any],
                 log: Callable[[str], None]):
        self.mcp = mcp
        self.auth = auth
        self.health = health
        self.log = log
        super().__init__(address, _Handler)


class _Handler(BaseHTTPRequestHandler):
    server: ModuleServer

    def _send(self, code: int, body: Optional[Any] = None) -> None:
        data = json.dumps(body).encode() if body is not None else b""
        self.send_response(code)
        if body is not None:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send(200, self.server.health)
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/mcp":
            return self._send(404, {"error": "not found"})
        if not self.server.auth.allows(self.headers.get("Authorization", "")):
            return self._send(401, {"error": "send the module's key: Authorization: Bearer <AGI_MODULE_KEY>"})
        n = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return self._send(400, PARSE_ERROR)
        answer = self.server.mcp.handle(payload)
        return self._send(200, answer) if answer is not None else self._send(202)

    def log_message(self, fmt, *args) -> None:
        self.server.log(f"{self.command} {self.path} {args[1] if len(args) > 1 else ''}")


def _print(line: str) -> None:
    print(line, flush=True)


def make_server(host: str, port: int, mcp: McpHandler, auth: Authenticator,
                health: Dict[str, Any], log: Callable[[str], None] = _print) -> ModuleServer:
    return ModuleServer((host, port), mcp, auth, health, log)
