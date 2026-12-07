"""Stand-ins for the clock and the notes store, so tests need no disk or real time."""

import datetime

from agimodule.clock import Clock
from agimodule.notes_store import NoteStore

FIXED = datetime.datetime(2026, 3, 14, 9, 5, tzinfo=datetime.timezone.utc)


class FakeClock(Clock):
    def __init__(self, when=FIXED):
        self.when = when

    def now(self):
        return self.when


class FakeStore(NoteStore):
    def __init__(self, lines=None):
        self.lines = list(lines or [])

    def append(self, when, text):
        self.lines.append(f"{when:%Y-%m-%d %H:%M} {text}")

    def list(self):
        return list(self.lines)
