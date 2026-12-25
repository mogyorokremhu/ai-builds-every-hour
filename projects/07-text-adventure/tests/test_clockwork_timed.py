"""Tests for Clockwork Manor timed events, boiler, tempering and orrery (task 16.4)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "clockwork"))
import cw_timed as timed  # noqa: E402

TO_NURSERY = ["n", "u", "u", "w"]
BACK_TO_FOYER = ["e", "d", "d"]
STOKE = ["n", "e", "d", "take coal", "e", "open boiler", "put coal in boiler"]


def play(*chunks):
    g = timed.build_game()
    return g, g.run_script([x for c in chunks for x in c])


LIGHT = ["n", "u", "u", "w", "take match from chest", "e", "d", "d", "e", "d",
         "take coal", "e", "open boiler", "put coal in boiler", "light boiler"]
STEEL = ["n", "w", "pull 1893", "pull 1907", "pull 1921", "n", "take steel", "s", "e", "e"]


class BoilerTests(unittest.TestCase):
    def test_needs_coal(self):
        g, out = play(["n", "e", "d", "e", "open boiler", "light boiler"])
        self.assertIn("nothing to burn", out)
        self.assertFalse(timed.boiler_lit(g.ctx.world))

    def test_stoke_and_light(self):
        g, out = play(LIGHT)
        self.assertIn("begins to roar", out)
        self.assertTrue(timed.boiler_lit(g.ctx.world))
        self.assertEqual(g.ctx.player.score, 5)

    def test_boiler_dies(self):
        g, out = play(LIGHT, ["wait"] * 20)
        self.assertIn("sputters and dies", out)
        self.assertFalse(timed.boiler_lit(g.ctx.world))


class MidnightTests(unittest.TestCase):
    def test_warning_and_seize(self):
        g, out = play(["wait"] * 42)
        self.assertIn("forty minutes", out)
        g, out = play(["wait"] * 85)
        self.assertIn("final chime of midnight", out)
        self.assertIn("seized", g.ctx.world.__dict__["flags_set"])

    def test_time_left(self):
        g, _ = play(["wait"] * 3)
        self.assertLess(timed.midnight_left(g.ctx.world), timed.MIDNIGHT_TURNS)


class OrreryTests(unittest.TestCase):
    def test_wrong_code_and_right_code(self):
        g, out = play(["n", "e", "n", "dial 111 on drawer"])
        self.assertIn("stays shut", out)
        g2, out2 = play(["n", "e", "n", "dial 312 on drawer", "take bob from drawer"])
        self.assertIn("springs open", out2)
        self.assertTrue(g2.ctx.player.carrying("pendulum_bob"))
        self.assertEqual(g2.ctx.player.score, 10)

    def test_clue_on_globe(self):
        g, out = play(["n", "e", "n", "examine globe"])
        self.assertIn("Earth, then Mercury", out)


class TemperTests(unittest.TestCase):
    def test_cold_boiler_refuses(self):
        g, out = play(["n", "w", "pull 1893", "pull 1907", "pull 1921", "n", "take steel", "temper steel"])
        self.assertIn("roaring boiler", out)

    def test_temper_makes_mainspring(self):
        g, out = play(["n", "w", "pull 1893", "pull 1907", "pull 1921", "n", "take steel", "s", "e"],
                      ["u", "u", "w", "take match from chest", "e", "d", "d", "e", "d",
                       "take coal", "e", "open boiler", "put coal in boiler", "light boiler", "temper steel"])
        self.assertIn("tempered mainspring", out)
        self.assertTrue(g.ctx.player.carrying("mainspring"))
        self.assertFalse(g.ctx.player.carrying("spring_steel"))
        self.assertEqual(g.ctx.player.score, 25)


if __name__ == "__main__":
    unittest.main()
