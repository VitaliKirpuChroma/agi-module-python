import json
import threading
import unittest
import urllib.error
import urllib.request

from agimodule.auth import KeyAuthenticator
from agimodule.http_server import make_server
from agimodule.mcp import McpServer
from agimodule.registry import ToolRegistry
from agimodule.tools import GetTime
from fakes import FakeClock


class HttpTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        mcp = McpServer(ToolRegistry().add(GetTime(FakeClock())), "test-module", "1.2.3")
        health = {"ok": True, "module": "test-module", "version": "1.2.3"}
        cls.server = make_server("127.0.0.1", 0, mcp, KeyAuthenticator("k3y"), health,
                                 log=lambda line: None)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def request(self, method, path, body=None, key=None):
        headers = {"Content-Type": "application/json"}
        if key is not None:
            headers["Authorization"] = "Bearer " + key
        data = body.encode() if isinstance(body, str) else None
        r = urllib.request.Request(self.base + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(r, timeout=5) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def test_health_needs_no_key(self):
        code, body = self.request("GET", "/health")
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body), {"ok": True, "module": "test-module", "version": "1.2.3"})

    def test_mcp_without_key_is_401(self):
        ping = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "ping"})
        self.assertEqual(self.request("POST", "/mcp", ping)[0], 401)
        self.assertEqual(self.request("POST", "/mcp", ping, key="wrong")[0], 401)

    def test_mcp_with_key(self):
        call = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                           "params": {"name": "get_time"}})
        code, body = self.request("POST", "/mcp", call, key="k3y")
        self.assertEqual(code, 200)
        self.assertEqual(json.loads(body)["result"]["content"][0]["text"],
                         "Saturday 14 March 2026, 09:05 (UTC)")

    def test_notification_is_202_without_body(self):
        note = json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"})
        self.assertEqual(self.request("POST", "/mcp", note, key="k3y"), (202, b""))

    def test_bad_json_is_400(self):
        code, body = self.request("POST", "/mcp", "{not json", key="k3y")
        self.assertEqual(code, 400)
        self.assertEqual(json.loads(body)["error"]["code"], -32700)


if __name__ == "__main__":
    unittest.main()
