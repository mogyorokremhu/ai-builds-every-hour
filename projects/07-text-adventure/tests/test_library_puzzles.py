"""Tests for the Sunken Library light puzzles (task 17.3)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "library"))
import lib_puzzles as lp  # noqa: E402


TO_STACKS = ["take matchbook", "n", "d", "light matchbook"]


def play(*chunks):
    g = lp.build_game()
    return g, g.run_script([x for c in chunks for x in c])


class MatchTests(unittest.TestCase):
    def test_dark_without_light(self):
        g, out = play([ "take matchbook", "n", "d"])
        self.assertIn("pitch dark", out)

    def test_match_lights_room(self):
        g, out = play(TO_STACKS, ["look"])
        self.assertIn("Upper Stacks", out.split("flares")[-1])

    def test_matches_run_out(self):
        g, out = play(["take matchbook"] + ["light matchbook"] + ["wait"] * 7
                      + ["light matchbook"] + ["wait"] * 7 + ["light matchbook"] + ["wait"] * 7 + ["light matchbook"])
        self.assertIn("matchbook is empty", out)

    def test_match_burns_six_turns(self):
        g, out = play(["take matchbook", "light matchbook"])
        src = lp.light.source_of(g.ctx.world, "matchbook")
        self.assertEqual((src.fuel, src.lit), (5, True))


class SearchTests(unittest.TestCase):
    def test_search_needs_light(self):
        g, out = play(["n", "d", "d", "search"])
        self.assertIn("grope", out)

    def test_search_reveals_lamp_vault(self):
        g, out = play(["take matchbook", "n", "d", "d", "light matchbook", "search", "s"])
        self.assertEqual(g.ctx.player.location, "lamp_vault")
        self.assertEqual(g.ctx.player.score, 5)


class LanternTests(unittest.TestCase):


    def _to_vault(self):
        return ["take matchbook", "n", "w", "take wick from coat", "e", "e", "e", "take ledger", "w", "w",
                "d", "d", "light matchbook", "search", "s", "take lantern"]

    def test_lantern_needs_wick(self):
        g, out = play(self._to_vault(), ["light lantern"])
        self.assertIn("no wick", out)

    def test_cask_needs_word(self):
        g, out = play(self._to_vault(), ["fit wick", "fill lantern"])
        self.assertIn("won't turn", out)

    def test_wrong_word(self):
        g, out = play(self._to_vault(), ["say fish"])
        self.assertIn("not the depth", out)

    def test_full_chain(self):
        g, out = play(self._to_vault(), ["fit wick", "say fathom", "fill lantern", "light lantern"])
        self.assertIn("Dark oil", out)
        src = lp.light.source_of(g.ctx.world, "oil_lantern")
        self.assertTrue(src.lit)
        self.assertEqual(g.ctx.player.score, 15)

    def test_fill_without_wick_refused(self):
        g, out = play(self._to_vault(), ["say fathom", "fill lantern"])
        self.assertIn("leak", out)


class DiveTests(unittest.TestCase):
    def _ready(self):
        return ["take matchbook", "n", "w", "take wick from coat", "e", "e", "e", "e", "w", "w", "d", "d",
                "light matchbook", "search", "s", "take lantern", "fit wick", "say fathom", "fill lantern",
                "light lantern", "n", "w"]

    def test_dive_blocked_without_lantern(self):
        g, out = play(["n", "d", "d", "w", "d"])
        self.assertEqual(g.ctx.player.location, "reading_pool")
        self.assertIn("diving blind", out)

    def test_dive_with_lantern(self):
        g, out = play(self._ready(), ["d"])
        self.assertEqual(g.ctx.player.location, "sunken_vault")
        self.assertEqual(g.ctx.player.score, 25)

    def test_match_drowns_in_vault(self):
        g, out = play(self._ready(), ["d", "light matchbook"])
        self.assertIn("drowns", out)

    def test_lichen_jar_is_permanent_light(self):
        g, out = play(["n", "e", "n", "take jar"] + ["wait"] * 30, ["s", "w", "d"])
        src = lp.light.source_of(g.ctx.world, "lichen_jar")
        self.assertIsNone(src.fuel)


if __name__ == "__main__":
    unittest.main()
