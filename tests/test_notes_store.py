import pathlib
import tempfile
import unittest

from agimodule.notes_store import FileNoteStore
from fakes import FIXED


class FileNoteStoreTest(unittest.TestCase):
    def test_appends_lines_to_the_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / "sub" / "notes.txt"
            store = FileNoteStore(path)
            self.assertEqual(store.list(), [])
            store.append(FIXED, "first")
            store.append(FIXED, "second")
            self.assertEqual(store.list(), ["2026-03-14 09:05 first", "2026-03-14 09:05 second"])
            self.assertEqual(path.read_text(encoding="utf-8"),
                             "2026-03-14 09:05 first\n2026-03-14 09:05 second\n")


if __name__ == "__main__":
    unittest.main()
