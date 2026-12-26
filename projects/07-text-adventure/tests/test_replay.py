"""Tests for transcript replay (task 19.2)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.game import Game
from advent.player import Player
from advent.replay import replay, main
from advent.transcript import Entry, Recorder, load_transcript

HERE = Path(__file__).resolve().parent
WORLD = HERE.parent / "worlds" / "cellar.adv"
GOLDEN = HERE / "transcripts" / "cellar_walk.txt"


def fresh() -> Game:
    built = load_text(WORLD.read_text(encoding="utf-8"))
    return Game(built.world, Player(built.start), built.intro)


class ReplayTests(unittest.TestCase):
    def test_golden_transcript_matches(self):
        res = replay(fresh(), load_transcript(GOLDEN))
        self.assertTrue(res.ok, res.report())
        self.assertEqual(res.turns, 10)

    def test_fresh_recording_replays_clean(self):
        rec = Recorder(fresh())
        tr = rec.run(["look", "east", "take key", "west", "inventory"])
        self.assertTrue(replay(fresh(), tr).ok)

    def test_changed_reply_is_reported(self):
        tr = load_transcript(GOLDEN)
        tr.entries[1] = Entry("inventory", "You carry a piano.")
        res = replay(fresh(), tr)
        self.assertFalse(res.ok)
        self.assertEqual([m.index for m in res.mismatches], [1])
        self.assertIn("-You carry a piano.", res.mismatches[0].diff())
        self.assertIn("turn 2 'inventory'", res.report())

    def test_changed_opening_is_reported(self):
        tr = load_transcript(GOLDEN)
        tr.opening = "Something else entirely."
        res = replay(fresh(), tr)
        self.assertEqual(res.mismatches[0].index, -1)
        self.assertTrue(replay(fresh(), tr, check_opening=False).ok)

    def test_whitespace_differences_ignored(self):
        tr = load_transcript(GOLDEN)
        tr.entries[0] = Entry("look", tr.entries[0].reply.replace("\n", "  \n") + "\n\n")
        self.assertTrue(replay(fresh(), tr).ok)

    def test_early_quit_counts_missing_turns(self):
        tr = load_transcript(GOLDEN)
        tr.entries.insert(1, Entry("quit", "Bye."))
        res = replay(fresh(), tr)
        self.assertGreater(res.missing, 0)
        self.assertFalse(res.ok)

    def test_cli_exit_codes(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main([str(WORLD), str(GOLDEN), "--quiet"])
        self.assertEqual(code, 0)
        self.assertTrue(buf.getvalue().startswith("OK"))
        bad = load_transcript(GOLDEN)
        bad.entries[0] = Entry("look", "nope")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text(bad.to_json(), encoding="utf-8")
            with redirect_stdout(io.StringIO()) as out:
                code = main([str(WORLD), str(p)])
        self.assertEqual(code, 1)
        self.assertIn("FAILED", out.getvalue())


if __name__ == "__main__":
    unittest.main()
