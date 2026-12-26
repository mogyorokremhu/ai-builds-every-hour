"""Tests for the transcript recorder (task 19.1)."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.game import Game
from advent.player import Player
from advent.transcript import Recorder, Transcript, Entry, load_transcript, parse_text, main

WORLDS = Path(__file__).resolve().parent.parent / "worlds"


def cellar_game() -> Game:
    built = load_text((WORLDS / "cellar.adv").read_text(encoding="utf-8"))
    return Game(built.world, Player(built.start), built.intro)


class RecorderTests(unittest.TestCase):
    def test_records_commands_and_replies(self):
        rec = Recorder(cellar_game(), world="cellar")
        tr = rec.run(["look", "inventory", "xyzzyplugh"])
        self.assertEqual(tr.commands(), ["look", "inventory", "xyzzyplugh"])
        self.assertTrue(tr.opening)
        self.assertTrue(all(e.reply for e in tr.entries))

    def test_stops_after_quit(self):
        rec = Recorder(cellar_game())
        tr = rec.run(["look", "quit", "look"])
        self.assertEqual(tr.commands(), ["look", "quit"])
        self.assertEqual(rec.send("look"), "")

    def test_start_is_idempotent(self):
        rec = Recorder(cellar_game())
        first = rec.start()
        self.assertEqual(rec.start(), first)

    def test_text_roundtrip(self):
        tr = Recorder(cellar_game(), world="cellar").run(["look", "inventory", "foo bar"])
        back = parse_text(tr.to_text())
        self.assertEqual(back.meta, tr.meta)
        self.assertEqual(back.opening, tr.opening)
        self.assertEqual([(e.command, e.reply) for e in back.entries],
                         [(e.command, e.reply) for e in tr.entries])

    def test_roundtrip_with_multiline_reply_and_quote_prefix(self):
        tr = Transcript("Hello\n\nWorld", [Entry("look", "Line one\n\n> not a command\n\\back\nlast")])
        back = parse_text(tr.to_text())
        self.assertEqual(back.opening, "Hello\n\nWorld")
        self.assertEqual(back.entries[0].reply, "Line one\n\n> not a command\n\\back\nlast")

    def test_json_roundtrip_via_file(self):
        rec = Recorder(cellar_game(), world="cellar")
        rec.run(["look", "inventory"])
        with tempfile.TemporaryDirectory() as d:
            for as_json, name in ((True, "t.json"), (False, "t.txt")):
                p = Path(d) / name
                rec.save(p, as_json)
                back = load_transcript(p)
                self.assertEqual(back.commands(), ["look", "inventory"])
                self.assertEqual(back.opening, rec.transcript.opening)

    def test_bad_header_rejected(self):
        with self.assertRaises(ValueError):
            parse_text("hello")

    def test_cli_reads_stdin(self):
        old = sys.stdin
        sys.stdin = io.StringIO("look\ninventory\n\n")
        try:
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(main([str(WORLDS / "cellar.adv")]), 0)
        finally:
            sys.stdin = old
        text = out.getvalue()
        self.assertIn("> look", text)
        self.assertIn("> inventory", text)
        self.assertEqual(len(parse_text(text).entries), 2)


if __name__ == "__main__":
    unittest.main()
