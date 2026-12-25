"""Full winning playthrough of The Lighthouse Keeper to the Beacon ending (task 15.6)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "lighthouse"))
import endings  # noqa: E402
import puzzles  # noqa: E402

TO_TOWER = ["take key from driftwood", "n", "unlock door with key", "open door", "n", "take crowbar",
            "take coat", "s", "s", "e", "e"]
WARM_MAREN = ["ring bell", "ring bell", "ring bell", "take flare", "give coat to maren"]
TO_KITCHEN = ["w", "w", "n", "n", "e"]
TO_STUDY = ["unlock hatch with crowbar", "open hatch", "d", "take wick", "u", "e", "e"]
TO_OIL = ["take lantern", "light lantern", "dial 1907", "take crank from drawer", "w", "s", "take oil can", "n"]
LAMP = ["u", "u", "craft wick with oil can", "light pedestal"]
BACK_DOWN = ["d", "d", "w", "w", "s", "s", "e", "e"]
WIN = ["rescue maren", "w", "w", "n"]

WALKTHROUGH = (TO_TOWER + WARM_MAREN + TO_KITCHEN + TO_STUDY + TO_OIL + LAMP + BACK_DOWN + WIN)


class WalkthroughTests(unittest.TestCase):
    def test_full_walkthrough_reaches_beacon_with_100_points(self):
        g = puzzles.build_game()
        out = g.run_script(WALKTHROUGH)
        self.assertIn("BEACON", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "beacon")
        self.assertTrue(g.finished)
        self.assertEqual(g.ctx.player.score, 100)

    def test_walkthrough_fits_before_midnight(self):
        g = puzzles.build_game()
        g.run_script(WALKTHROUGH)
        self.assertNotIn("midnight_passed", g.ctx.world.flags_set)
        self.assertLess(len(WALKTHROUGH), puzzles.MIDNIGHT_TURNS)

    def test_passing_jetty_after_finding_maren_does_not_end_game(self):
        g = puzzles.build_game()
        out = g.run_script(TO_TOWER + WARM_MAREN + TO_KITCHEN + TO_STUDY + TO_OIL + LAMP + BACK_DOWN[:5])
        self.assertIn("Maren is still up", out)
        self.assertFalse(g.finished)

    def test_lamp_first_without_finding_maren_is_lone_light(self):
        g = puzzles.build_game()
        script = (["take key from driftwood", "n", "unlock door with key", "open door", "n", "take crowbar",
                   "take coat", "e"] + TO_STUDY[:0] + ["unlock hatch with crowbar", "open hatch", "d",
                   "take wick", "u", "e", "e"] + TO_OIL + LAMP + ["d", "d", "w", "w", "s"])
        out = g.run_script(script)
        self.assertIn("LONE LIGHT", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "lone_light")


if __name__ == "__main__":
    unittest.main()
