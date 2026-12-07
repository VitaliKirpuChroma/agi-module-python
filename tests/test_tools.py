import unittest

from agimodule.tools import GetTime, ListNotes, SaveNote
from fakes import FakeClock, FakeStore


class GetTimeTest(unittest.TestCase):
    def test_says_the_clock_time(self):
        self.assertEqual(GetTime(FakeClock()).call({}), "Saturday 14 March 2026, 09:05 (UTC)")

    def test_is_read_only(self):
        self.assertTrue(GetTime(FakeClock()).definition()["annotations"]["readOnlyHint"])


class SaveNoteTest(unittest.TestCase):
    def test_keeps_the_note_with_the_time(self):
        store = FakeStore()
        self.assertEqual(SaveNote(store, FakeClock()).call({"text": "  buy milk "}), "Saved.")
        self.assertEqual(store.lines, ["2026-03-14 09:05 buy milk"])

    def test_refuses_empty_text(self):
        store = FakeStore()
        with self.assertRaisesRegex(ValueError, "text is empty"):
            SaveNote(store, FakeClock()).call({"text": "   "})
        self.assertEqual(store.lines, [])

    def test_definition(self):
        d = SaveNote(FakeStore(), FakeClock()).definition()
        self.assertEqual(d["name"], "save_note")
        self.assertEqual(d["inputSchema"]["required"], ["text"])
        self.assertFalse(d["annotations"]["readOnlyHint"])


class ListNotesTest(unittest.TestCase):
    def test_no_notes(self):
        self.assertEqual(ListNotes(FakeStore()).call({}), "No notes yet.")

    def test_lists_notes_one_per_line(self):
        store = FakeStore(["2026-03-14 09:05 a", "2026-03-14 09:06 b"])
        self.assertEqual(ListNotes(store).call({}), "2026-03-14 09:05 a\n2026-03-14 09:06 b\n")

    def test_is_read_only(self):
        self.assertTrue(ListNotes(FakeStore()).definition()["annotations"]["readOnlyHint"])


if __name__ == "__main__":
    unittest.main()
