"""Full playthroughs of Clockwork Manor: Heir of Time, Caretaker and Seized (task 16.6)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "clockwork"))
import cw_endings as endings  # noqa: E402
import cw_timed as timed  # noqa: E402

GET_KEY = ["n", "u", "e", "open music box", "take key from music box"]
GET_MATCH = ["w", "u", "w", "take match from toy chest", "e", "d", "d"]
WIND = ["wind cogsworth"]
BOOKCASE = ["w", "pull green book", "pull red book", "pull blue book"]
WORKSHOP = ["n", "take steel", "take escapement", "take oil can", "s", "e"]
OIL = ["oil cogsworth"]
SPRING = ["e", "d", "take coal", "pull left lever", "pull middle lever", "pull right lever", "e",
          "open boiler", "put coal in boiler", "light boiler", "temper steel", "w", "u"]
ORRERY = ["n", "dial 312 on drawer", "take bob from drawer", "s", "w"]
TO_BELFRY = ["u", "u", "u"]
START = ["start clock"]

HEIR = GET_KEY + GET_MATCH + WIND + BOOKCASE + WORKSHOP + OIL + SPRING + ORRERY + TO_BELFRY + START
CARETAKER = (["n", "u", "w", "u", "w", "take match from toy chest", "e", "d", "d"] + BOOKCASE
             + ["n", "take steel", "take escapement", "s", "e"] + SPRING + ORRERY + TO_BELFRY + START)


class WalkthroughTests(unittest.TestCase):
    def test_heir_of_time_with_full_score(self):
        g = endings.build_game()
        out = g.run_script(HEIR)
        self.assertIn("HEIR OF TIME", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "heir_of_time")
        self.assertTrue(g.finished)
        self.assertEqual(g.ctx.player.score, 100)

    def test_heir_walkthrough_beats_the_midnight_chime(self):
        g = endings.build_game()
        g.run_script(HEIR)
        self.assertNotIn("seized", g.ctx.world.flags_set)
        self.assertLess(len(HEIR), timed.MIDNIGHT_TURNS)
        self.assertGreater(timed.midnight_left(g.ctx.world), 0)

    def test_caretaker_path_scores_seventy(self):
        g = endings.build_game()
        out = g.run_script(CARETAKER)
        self.assertIn("CARETAKER", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "caretaker")
        self.assertEqual(g.ctx.player.score, 70)
        self.assertTrue(g.finished)

    def test_seized_when_midnight_passes(self):
        g = endings.build_game()
        out = g.run_script(["wait"] * (timed.MIDNIGHT_TURNS + 2))
        self.assertIn("SEIZED", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "seized")
        self.assertTrue(g.finished)

    def test_midnight_warnings_appear_on_the_way(self):
        g = endings.build_game()
        out = g.run_script(["wait"] * 76)
        for text in ("forty minutes", "Fifteen minutes", "Five minutes"):
            self.assertIn(text, out)

    def test_starting_clock_without_parts_does_not_end_game(self):
        g = endings.build_game()
        out = g.run_script(["n", "u", "u", "u", "start clock"])
        self.assertIn("still needs", out)
        self.assertFalse(g.finished)


if __name__ == "__main__":
    unittest.main()
