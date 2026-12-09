from typing import Any, Dict

from ..clock import Clock
from ..notes_store import NoteStore
from ..tool import Tool


class SaveNote(Tool):
    name = "save_note"
    description = "Keep a short note in this module's notes."
    input_schema = {"type": "object", "properties": {"text": {"type": "string", "description": "the note, one or two sentences"}}, "required": ["text"]}
    read_only = False

    def __init__(self, store: NoteStore, clock: Clock):
        self._store = store
        self._clock = clock

    def call(self, args: Dict[str, Any]) -> str:
        text = str(args.get("text", "")).strip()
        if not text:
            raise ValueError("text is empty")
        self._store.append(self._clock.now(), text)
        return "Saved."
