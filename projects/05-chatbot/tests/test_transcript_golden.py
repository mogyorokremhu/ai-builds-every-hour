"""Transcript recorder and golden-file tests."""
import tempfile
import unittest
from pathlib import Path

from chatbot import Bot, FakeGateway, install_builtins
from chatbot.transcript import check_golden, diff, record

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def fresh():
    bot = Bot(FakeGateway())
    install_builtins(bot)
    return bot


class TranscriptTests(unittest.TestCase):
    def test_hello_matches_golden(self):
        text = record(fresh(), (SCRIPTS / "hello.chat").read_text())
        golden = (SCRIPTS / "hello.golden").read_text()
        self.assertEqual(diff(golden, text, "hello"), "")

    def test_record_is_deterministic(self):
        src = (SCRIPTS / "hello.chat").read_text()
        self.assertEqual(record(fresh(), src), record(fresh(), src))

    def test_failures_appear_in_transcript(self):
        src = "@user a 1\n@channel c 2 3\na: !ping\n= nope\n"
        self.assertIn("!! line 4", record(fresh(), src))

    def test_missing_golden_is_created(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sub" / "x.golden"
            self.assertEqual(check_golden(p, "hi\n"), "")
            self.assertEqual(p.read_text(), "hi\n")

    def test_mismatch_gives_diff_and_update_fixes_it(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.golden"
            p.write_text("a\nb\n")
            out = check_golden(p, "a\nc\n", update=False)
            self.assertIn("-b", out)
            self.assertIn("+c", out)
            self.assertEqual(check_golden(p, "a\nc\n", update=True), "")
            self.assertEqual(check_golden(p, "a\nc\n", update=False), "")

    def test_equal_text_has_empty_diff(self):
        self.assertEqual(diff("x\n", "x\n"), "")


if __name__ == "__main__":
    unittest.main()
