"""Notes store: where notes are kept, as lines "YYYY-MM-DD HH:MM text".

Tools only see NoteStore, so the file could become a database without
touching them.
"""

import abc
import datetime
import pathlib
from typing import List


class NoteStore(abc.ABC):
    @abc.abstractmethod
    def append(self, when: datetime.datetime, text: str) -> None:
        ...

    @abc.abstractmethod
    def list(self) -> List[str]:
        ...


class FileNoteStore(NoteStore):
    def __init__(self, path: pathlib.Path):
        self._path = path

    def append(self, when: datetime.datetime, text: str) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        with open(self._path, "a", encoding="utf-8") as f:
            f.write(f"{when:%Y-%m-%d %H:%M} {text}\n")

    def list(self) -> List[str]:
        if not self._path.exists():
            return []
        return self._path.read_text(encoding="utf-8").splitlines()
