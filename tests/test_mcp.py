import unittest

from agimodule.mcp import McpServer
from agimodule.registry import ToolRegistry
from agimodule.tool import Tool


class Echo(Tool):
    name = "echo"
    description = "Says the text back."
    input_schema = {"type": "object", "properties": {"text": {"type": "string"}}}

    def call(self, args):
        return args.get("text", "")


class Broken(Tool):
    name = "broken"
    description = "Always fails."
    read_only = False

    def call(self, args):
        raise RuntimeError("the bulb 'kitchen' is offline")


def server():
    return McpServer(ToolRegistry().add(Echo()).add(Broken()), "test-module", "1.2.3")


def req(mid, method, params=None):
    msg = {"jsonrpc": "2.0", "id": mid, "method": method}
    if params is not None:
        msg["params"] = params
    return msg


class McpServerTest(unittest.TestCase):
    def test_initialize(self):
        a = server().handle(req(1, "initialize", {"protocolVersion": "2025-03-26"}))
        self.assertEqual(a["id"], 1)
        self.assertEqual(a["result"]["protocolVersion"], "2025-03-26")
        self.assertEqual(a["result"]["capabilities"], {"tools": {}})
        self.assertEqual(a["result"]["serverInfo"], {"name": "test-module", "version": "1.2.3"})

    def test_ping(self):
        self.assertEqual(server().handle(req(2, "ping")), {"jsonrpc": "2.0", "id": 2, "result": {}})

    def test_tools_list(self):
        tools = server().handle(req(3, "tools/list"))["result"]["tools"]
        self.assertEqual([t["name"] for t in tools], ["echo", "broken"])
        self.assertEqual(tools[0], {
            "name": "echo", "description": "Says the text back.",
            "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}}},
            "annotations": {"readOnlyHint": True},
        })
        self.assertFalse(tools[1]["annotations"]["readOnlyHint"])

    def test_call(self):
        a = server().handle(req(4, "tools/call", {"name": "echo", "arguments": {"text": "hi"}}))
        self.assertEqual(a["result"], {"content": [{"type": "text", "text": "hi"}]})

    def test_failing_tool_is_an_error_result(self):
        a = server().handle(req(5, "tools/call", {"name": "broken"}))
        self.assertEqual(a["result"], {
            "content": [{"type": "text", "text": "the bulb 'kitchen' is offline"}], "isError": True})

    def test_unknown_tool(self):
        a = server().handle(req(6, "tools/call", {"name": "nope"}))
        self.assertEqual(a["error"]["code"], -32602)
        self.assertEqual(a["id"], 6)

    def test_unknown_method(self):
        a = server().handle(req(7, "resources/list"))
        self.assertEqual(a["error"]["code"], -32601)

    def test_notification_has_no_answer(self):
        self.assertIsNone(server().handle({"jsonrpc": "2.0", "method": "notifications/initialized"}))

    def test_batch(self):
        answers = server().handle([
            req(1, "ping"),
            {"jsonrpc": "2.0", "method": "notifications/initialized"},
            req(2, "tools/call", {"name": "echo", "arguments": {"text": "x"}}),
        ])
        self.assertEqual([a["id"] for a in answers], [1, 2])

    def test_batch_of_notifications_has_no_answer(self):
        self.assertIsNone(server().handle([{"jsonrpc": "2.0", "method": "notifications/initialized"}]))

    def test_not_a_message(self):
        self.assertEqual(server().handle(42)["error"]["code"], -32600)


if __name__ == "__main__":
    unittest.main()
