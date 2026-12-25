"""Tests for the Lighthouse Keeper puzzle chain (task 15.3)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "lighthouse"))
import puzzles  # noqa: E402

TO_KITCHEN = ["take key from driftwood", "n", "unlock door with key", "open door", "n",
              "take crowbar", "take coat", "e"]
TO_STUDY = ["unlock hatch with crowbar", "open hatch", "d", "take wick", "u", "e", "e"]
TO_OIL = ["take lantern", "light lantern", "dial 1907", "take crank from drawer", "w", "s", "take oil can", "n"]
TO_LAMP = ["u", "u"]


def play(*chunks):
    g = puzzles.build_game()
    lines = [x for c in chunks for x in c]
    return g, g.run_script(lines)


class PuzzleTests(unittest.TestCase):
    def test_key_hidden_in_driftwood(self):
        g, out = play(["take key"])
        self.assertIn("can't see any key", out)
        g, out = play(["take key from driftwood"])
        self.assertIn("rusty key", out)
        self.assertEqual(g.ctx.player.score, 5)

    def test_hatch_needs_crowbar(self):
        g, out = play(TO_KITCHEN[:5] + ["n", "e"], ["unlock hatch with key"])
        self.assertTrue(g.ctx.world.items["cellar_hatch"].locked)

    def test_drawer_will_not_open_without_code(self):
        g, out = play(TO_KITCHEN, TO_STUDY[:0], ["e", "e", "open drawer"])
        self.assertIn("will not budge", out)

    def test_wrong_code_feedback_then_right(self):
        g, out = play(TO_KITCHEN, TO_STUDY, ["dial 1900", "dial 1907", "open drawer"])
        self.assertIn("3 digits feel right", out)
        self.assertIn("already open", out)
        self.assertIn("drawer_open", g.ctx.world.flags_set)

    def test_oil_store_dark_without_light(self):
        g, out = play(TO_KITCHEN, TO_STUDY, ["w", "s"])
        self.assertIn("pitch dark", out)

    def test_bell_three_peals_reveals_flare(self):
        g, out = play(["e", "e", "take flare", "ring bell", "ring bell"])
        self.assertIn("can't see any flare", out)
        g, out = play(["e", "e", "ring bell", "ring bell", "ring bell", "take flare"])
        self.assertIn("third peal", out)
        self.assertTrue(g.ctx.player.carrying("flare"))

    def test_hidden_exits_found_by_search(self):
        g, out = play(["search", "d"])
        self.assertIn("Sea Cave", out)

    def test_full_chain_lights_lamp_and_stops_timer(self):
        g, out = play(TO_KITCHEN, TO_STUDY, TO_OIL, TO_LAMP, ["craft wick with oil can", "light pedestal"])
        self.assertIn("great lens begins to turn", out)
        self.assertIn("lamp_lit", g.ctx.world.flags_set)
        self.assertNotIn("midnight_passed", g.ctx.world.flags_set)
        self.assertEqual(puzzles.deadline_left(g), 0)

    def test_lamp_needs_all_parts(self):
        g, out = play(TO_KITCHEN, TO_STUDY, TO_OIL, TO_LAMP, ["light pedestal"])
        self.assertIn("soaked in oil", out)

    def test_midnight_passes(self):
        g = puzzles.build_game()
        for _ in range(puzzles.MIDNIGHT_TURNS + 1):
            g.submit("look")
        self.assertIn("midnight_passed", g.ctx.world.flags_set)

    def test_max_score_is_100_with_rescue(self):
        g = puzzles.build_game()
        self.assertEqual(g.ctx.player.max_score, 100)


if __name__ == "__main__":
    unittest.main()
