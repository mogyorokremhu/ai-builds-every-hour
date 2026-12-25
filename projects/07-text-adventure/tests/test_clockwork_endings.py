"""Tests for the Clockwork Manor endings (task 16.5)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "clockwork"))
import cw_endings as endings  # noqa: E402


def game_at(room, *flags, carry=()):
    g = endings.build_game()
    g.start()
    p, w = g.ctx.player, g.ctx.world
    p.location = room
    w.__dict__.setdefault("flags_set", set()).update(flags)
    for iid in carry:
        p.inventory.append(iid)
        w.item_location[iid] = None
    return g


PARTS = ("escapement", "mainspring", "pendulum_bob")


class ButlerTests(unittest.TestCase):
    def test_wind_needs_key(self):
        g = game_at("foyer")
        self.assertIn("winding key", g.submit("wind cogsworth"))

    def test_wind_pays(self):
        g = game_at("foyer", carry=("winding_key",))
        self.assertIn("shudders", g.submit("wind cogsworth"))
        self.assertEqual(g.ctx.player.score, 15)
        self.assertIn("already wound", g.submit("wind butler"))

    def test_wind_needs_presence(self):
        g = game_at("library", carry=("winding_key",))
        self.assertIn("not here", g.submit("wind cogsworth"))

    def test_oil_needs_wound(self):
        g = game_at("foyer", carry=("oil_can",))
        self.assertIn("Wind him first", g.submit("oil cogsworth"))

    def test_oil_pays(self):
        g = game_at("foyer", "butler_wound", carry=("oil_can",))
        self.assertIn("Most obliged", g.submit("oil cogsworth"))
        self.assertTrue(endings.butler_freed(g.ctx.world))
        self.assertEqual(g.ctx.player.score, 15)


class StartClockTests(unittest.TestCase):
    def test_wrong_room(self):
        g = game_at("foyer", carry=PARTS)
        self.assertIn("belfry", g.submit("start clock"))

    def test_missing_parts(self):
        g = game_at("belfry", carry=("escapement",))
        out = g.submit("start clock")
        self.assertIn("mainspring", out)
        self.assertIn("pendulum bob", out)
        self.assertIsNone(endings.ending_of(g.ctx.world))

    def test_caretaker(self):
        g = game_at("belfry", carry=PARTS)
        out = g.submit("start clock")
        self.assertIn("CARETAKER", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "caretaker")
        self.assertTrue(g.finished)
        self.assertEqual(g.ctx.player.score, 20)

    def test_heir_of_time(self):
        g = game_at("belfry", "butler_wound", "butler_oiled", carry=PARTS)
        out = g.submit("start clock")
        self.assertIn("HEIR OF TIME", out)
        self.assertIn("rank", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "heir_of_time")

    def test_wound_only_is_caretaker(self):
        g = game_at("belfry", "butler_wound", carry=PARTS)
        self.assertIn("CARETAKER", g.submit("start clock"))


class SeizedTests(unittest.TestCase):
    def test_midnight_seizes(self):
        g = game_at("foyer")
        out = ""
        for _ in range(85):
            out += g.submit("wait")
            if g.finished:
                break
        self.assertIn("SEIZED", out)
        self.assertEqual(endings.ending_of(g.ctx.world), "seized")

    def test_only_one_ending(self):
        g = game_at("belfry", carry=PARTS)
        g.submit("start clock")
        g.ctx.world.__dict__["flags_set"].add("seized")
        self.assertEqual(endings.check_ending(g.ctx), [])
        self.assertEqual(endings.ending_of(g.ctx.world), "caretaker")


if __name__ == "__main__":
    unittest.main()
