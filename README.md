<p align="center">
  <a href="https://www.sinnon.net"><img src=".github/logo.svg" width="84" height="84" alt="SINNON.NET AGI"></a>
</p>

<h1 align="center">My module</h1>

<p align="center"><b>Give your AGI new abilities in Python: no installs, no dependencies. Write a tool, and the agent can use it.</b></p>

<p align="center">
  <a href="../../actions/workflows/ci.yml"><img src="../../actions/workflows/ci.yml/badge.svg" alt="Tests"></a>
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
  <a href="https://www.sinnon.net"><img src="https://img.shields.io/badge/for-SINNON.NET%20AGI-1f5fbf?logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNiAyNiI+PGRlZnM+PHJhZGlhbEdyYWRpZW50IGlkPSJjb3JlIiBjeD0iNTAlIiBjeT0iNTAlIiByPSI1MCUiPjxzdG9wIG9mZnNldD0iMCIgc3RvcC1jb2xvcj0iI2ZmZmZmZiIvPjxzdG9wIG9mZnNldD0iLjM1IiBzdG9wLWNvbG9yPSIjOWZkMGZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjNGQ5ZmZmIiBzdG9wLW9wYWNpdHk9IjAiLz48L3JhZGlhbEdyYWRpZW50PjwvZGVmcz48cGF0aCBmaWxsPSIjZTlmMWZmIiBzdHJva2U9IiMwMDAwMDAzZCIgc3Ryb2tlLXdpZHRoPSIuMzUiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIGQ9Ik0xMyAuMyAyNCA2LjY1IDEzIDEzIDIgNi42NVoiLz48cGF0aCBmaWxsPSIjMGExNDI2IiBkPSJNMiAxOS4zNSAxMyAyNS43IDEzIDEzIDIgNi42NVoiLz48cGF0aCBmaWxsPSIjMWY1ZmJmIiBkPSJNMjQgMTkuMzUgMTMgMjUuNyAxMyAxMyAyNCA2LjY1WiIvPjxwYXRoIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzRkOWZmZiIgc3Ryb2tlLXdpZHRoPSIuNyIgZD0iTTQuMiA5LjZ2Ni44TTYuNiAxMXY2LjhNOC45IDEyLjR2Ni44TTE3LjEgMTIuNHY2LjhNMTkuNCAxMXY2LjhNMjEuOCA5LjZ2Ni44IiBvcGFjaXR5PSIuNTUiLz48Y2lyY2xlIGN4PSIxMyIgY3k9IjEzIiByPSI1IiBmaWxsPSJ1cmwoI2NvcmUpIi8+PGNpcmNsZSBjeD0iMTMiIGN5PSIxMyIgcj0iMS42IiBmaWxsPSIjZmZmIi8+PC9zdmc+Cg==" alt="For SINNON.NET AGI"></a>
</p>

<p align="center">
  <a href="https://www.sinnon.net"><b>sinnon.net</b></a> ·
  <a href="https://www.sinnon.net/support">Request a module or a feature</a> ·
  <a href="https://www.sinnon.net/support">Something does not work</a>
</p>

A custom module for SINNON.NET AGI in Python, with the standard library
only: no `pip install`. It gives the agent three tools: `get_time`,
`save_note` and `list_notes`. Change them into your own.

It is also a template to copy: each part does one job, and adding a tool
means adding one file and one line. Needs Python 3.10 or newer.

## Quick start

In your AGI: **Modules → + → Make a new module…**, give it a name and pick
Python. Your AGI makes a copy of this template in a folder of its own.

Or on GitHub: **Use this template** to make your own repository, clone it,
then in your AGI **Modules → + → Get a module… → A folder on this PC**,
choose the folder and tick **I am making it**, so the AGI runs it from
there and you can keep editing it.

The AGI starts `python main.py`, waits for `/health`, and gives the tools
to the agent as `my-module__<tool>`. Its output goes to its log, shown on
its page. After you change the code, press **↻ Restart** on its page; a
change to `module.json` waits for your approval again.

## Layout

```
main.py                    the composition root: makes the parts and wires them together
module.json                what the AGI reads: id, name, version, how to run it
agimodule/
  config.py                the environment the AGI gives (AGI_MODULE_*) as one Config value
  auth.py                  KeyAuthenticator: checks "Authorization: Bearer <key>" (no key set: nobody gets in)
  mcp.py                   McpServer: JSON-RPC 2.0 (initialize, ping, tools/list, tools/call, batches)
  http_server.py           HTTP on 127.0.0.1: GET /health, POST /mcp
  registry.py              ToolRegistry: the tools, by name
  tool.py                  Tool: what every tool is (name, description, schema, read_only, call)
  clock.py                 Clock (now) and SystemClock
  notes_store.py           NoteStore (append, list) and FileNoteStore (notes.txt)
  tools/
    get_time.py            get_time: the date, time and time zone
    save_note.py           save_note: keeps a note
    list_notes.py          list_notes: the notes so far
tests/                     unit tests (unittest), with a fake clock and store in fakes.py
```

How the parts fit:

- Each file has one job, so one reason to change.
- A new tool is a new file; nothing that exists has to change for it.
- Every tool is a `Tool`, so the MCP server treats them all alike.
- The interfaces are small: `Tool`, `NoteStore` (append, list), `Clock` (now).
- Tools get what they need (a store, a clock) in their constructor.
  `McpServer` only knows "something with `find()` and `definitions()`",
  the HTTP layer only an MCP handler and an authenticator. Only `main.py`
  picks the real ones.

## Add a tool: two steps

1. Write `agimodule/tools/weather.py`:

   ```python
   from typing import Any, Dict

   from ..tool import Tool


   class Weather(Tool):
       name = "weather"
       description = "The weather in a city today."
       input_schema = {"type": "object", "properties": {"city": {"type": "string", "description": "the city, like Helsinki"}},
                       "required": ["city"]}
       read_only = True

       def call(self, args: Dict[str, Any]) -> str:
           city = str(args.get("city", "")).strip()
           if not city:
               raise ValueError("say which city")  # the agent reads this
           return f"Sunny in {city}."
   ```

2. Register it in `main.py`, in `build_registry()`, after the other `.add(...)` lines:

   ```python
   from agimodule.tools.weather import Weather
   ...
           .add(Weather())
   ```

Nothing else changes. If it needs something (a store, a clock, a setting
from `cfg.settings`), take it in `__init__` and pass it in `main.py`.

Write the `description` for the agent: it decides from it when to use the
tool. Mark every tool honestly:

- `read_only = True` (`readOnlyHint: true`): it only looks (reads a file,
  asks a website). The agent uses it freely.
- `read_only = False`: it changes something. It follows the person's
  autonomy setting, so they may be asked first.
- For what cannot be undone (deletes, sends, pays), also add
  `"destructiveHint": True` to the annotations: override `definition()`
  in your tool. Then the person is asked first unless they let it act alone.

To report a failure, raise an exception with a sentence the agent can act
on; it comes back as `isError: true`. Print to stdout for the module's
log. Keep files in `AGI_MODULE_DATA`
(`cfg.data_dir`), not next to the code. To use packages from PyPI, add a
`requirements.txt` and a `setup` to `module.json`:
`[["python","-m","venv",".venv"],["python","-m","pip","install","-r","requirements.txt"]]`.

## Run the tests

```
python -m unittest discover -s tests
```

Then check it the way the AGI will use it (the AGI's own program; exit 1
when something fails, so it fits in CI):

```
agi module check -setup .
```

## Try it alone

```
set AGI_MODULE_PORT=47450
set AGI_MODULE_KEY=test
python main.py
curl http://127.0.0.1:47450/health
```

## The contract in brief

The AGI starts `run` from `module.json` with, in its environment:
`AGI_MODULE_ID`, `AGI_MODULE_PORT` (listen on 127.0.0.1), `AGI_MODULE_KEY`,
`AGI_MODULE_DATA` (its data folder), `AGI_MODULE_DIR`, `AGI_URL` and each
setting as `AGI_SETTING_<KEY>`. `config.py` reads them into one `Config`
(settings keyed in small letters); when run alone, the id is the folder's
name. Keep `VERSION` in `config.py` the same as `module.json`'s `version`:
it is what `/health` reports. It expects:

- `GET /health`, no key: `{"ok": true, "module": "<AGI_MODULE_ID>", "version": "..."}`
- `POST /mcp` with `Authorization: Bearer <key>` (anything else: 401):
  JSON-RPC 2.0 `initialize`, `notifications/*` (202, no body), `ping`,
  `tools/list`, `tools/call`, and batches of them.

Everything else (settings, events, notices, a page of its own) is in the
[SINNON.NET AGI module docs](https://github.com/VitaliKirpuChroma).

## License

MIT, see [LICENSE](LICENSE).

## Requests and help

- A module you wish your AGI had, or something this one should do:
  [request it](https://www.sinnon.net/support).
- Something does not work: [tell us](https://www.sinnon.net/support),
  with what `agi module check` says.
- SINNON.NET AGI itself: [sinnon.net](https://www.sinnon.net).
