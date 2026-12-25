"""Tests for the Lighthouse Keeper endings (task 15.5)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "lighthouse"))
import endings  # noqa: E402
import puzzles  # noqa: E402


def game_at(room, *flags):
    g = puzzles.build_game()
    g.start()
    g.ctx.player.location = room
    g.ctx.world.__dict__.setdefault("flags_set", set()).update(flags)
    return g


class RescueTests(unittest.TestCase):
    def test_rescue_needs_lamp(self):
        g = game_at("bell_tower", "maren_warm")
        self.assertIn("lamp first", g.submit("rescue maren"))
        self.assertNotIn("maren_rescued", g.ctx.world.__dict__["flags_set"])

    def test_rescue_needs_warmth(self):
        g = game_at("bell_tower", "lamp_lit")
        self.assertIn("shivering", g.submit("rescue maren"))

    def test_rescue_needs_presence(self):
        g = game_at("kitchen", "lamp_lit", "maren_warm")
        self.assertIn("not here", g.submit("rescue maren"))

    def test_rescue_pays_ten_points(self):
        g = game_at("bell_tower", "lamp_lit", "maren_warm")
        out = g.submit("rescue maren")
        self.assertIn("jetty", out)
        self.assertIn("maren_rescued", g.ctx.world.__dict__["flags_set"])
        self.assertEqual(g.ctx.player.score, 45)  # lamp 35 + rescue 10

    def test_synonym_verbs(self):
        g = game_at("bell_tower", "lamp_lit", "maren_warm")
        self.assertIn("jetty", g.submit("lift maren"))


class EndingTests(unittest.TestCase):
    def test_beacon(self):
        g = game_at("bell_tower", "lamp_lit", "maren_warm")
        g.submit("rescue maren")
        g.ctx.player.location = "shingle"
        out = g.submit("look")
        self.assertNotIn("BEACON", out)
        g.ctx.player.location = "jetty"
        out = g.submit("look")
        self.assertIn("BEACON", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "beacon")
        self.assertTrue(g.finished)
        self.assertIn("rank", out)

    def test_lone_light(self):
        g = game_at("jetty", "lamp_lit")
        out = g.submit("look")
        self.assertIn("LONE LIGHT", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "lone_light")

    def test_wreck_when_midnight_passes_dark(self):
        g = puzzles.build_game()
        g.start()
        for _ in range(puzzles.MIDNIGHT_TURNS + 2):
            out = g.submit("look")
            if g.finished:
                break
        self.assertTrue(g.finished)
        self.assertEqual(endings.ending_of(g.ctx.world), "wreck")
        self.assertIn("WRECK", out)

    def test_no_wreck_when_lamp_lit(self):
        g = game_at("kitchen", "lamp_lit")
        g.ctx.world.__dict__.setdefault("flags_set", set()).add("midnight_passed")
        g.submit("look")
        self.assertFalse(g.finished)

    def test_jetty_without_lamp_is_fine(self):
        g = game_at("jetty")
        g.submit("look")
        self.assertFalse(g.finished)

    def test_ending_fires_once(self):
        g = game_at("jetty", "lamp_lit")
        g.submit("look")
        self.assertEqual(endings.check_ending(g.ctx), [])

    def test_commands_ignored_after_ending(self):
        g = game_at("jetty", "lamp_lit")
        g.submit("look")
        self.assertEqual(g.submit("look"), "")


if __name__ == "__main__":
    unittest.main()
