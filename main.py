"""A custom module for SINNON.NET AGI: the composition root.

The one place that makes the concrete parts (agimodule/) and wires them
together. To add a tool, add one .add(...) line to build_registry().
"""

from agimodule import config as configuration
from agimodule.auth import KeyAuthenticator
from agimodule.clock import SystemClock
from agimodule.http_server import make_server
from agimodule.mcp import McpServer
from agimodule.notes_store import FileNoteStore
from agimodule.registry import ToolRegistry
from agimodule.tools import GetTime, ListNotes, SaveNote


def build_registry(cfg: configuration.Config) -> ToolRegistry:
    clock = SystemClock()
    notes = FileNoteStore(cfg.data_dir / "notes.txt")
    return (ToolRegistry()
            .add(GetTime(clock))
            .add(SaveNote(notes, clock))
            .add(ListNotes(notes))
            )


def main() -> None:
    cfg = configuration.from_env()
    mcp = McpServer(build_registry(cfg), cfg.module_id, cfg.version)
    health = {"ok": True, "module": cfg.module_id, "version": cfg.version}
    server = make_server("127.0.0.1", cfg.port, mcp, KeyAuthenticator(cfg.key), health)
    print(f"{cfg.module_id} {cfg.version} listening on 127.0.0.1:{cfg.port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
