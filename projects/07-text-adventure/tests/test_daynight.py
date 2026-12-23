import unittest

from advent.clock import advance, configure_clock
from advent.daynight import (announce_period_change, is_night, is_outdoors, period_name, set_outdoors,
                             sky_text)
from advent.game import Game
from tests.test_verbs import make_ctx


class DayNightTests(unittest.TestCase):
    def test_period_names(self):
        self.assertEqual(period_name(0), "night")
        self.assertEqual(period_name(5 * 60), "dawn")
        self.assertEqual(period_name(13 * 60), "afternoon")
        self.assertEqual(period_name(19 * 60 + 59), "dusk")
        self.assertEqual(period_name(23 * 60), "night")

    def test_sky_verb_needs_outdoors(self):
        ctx = make_ctx()
        g = Game(ctx.world, ctx.player)
        self.assertIn("can't see the sky", g.submit("sky"))
        set_outdoors(ctx.world, "hall")
        self.assertTrue(is_outdoors(ctx.world, "hall"))
        self.assertIn("morning sky", g.submit("sky"))

    def test_announce_only_outdoors_on_change(self):
        w = make_ctx().world
        configure_clock(w, "06:50", 5)
        set_outdoors(w, "hall")
        self.assertEqual(announce_period_change(w, "hall"), [])  # first call records dawn
        advance(w)  # 6:55 dawn
        self.assertEqual(announce_period_change(w, "hall"), [])
        advance(w)  # 7:00 morning
        self.assertIn("morning sun", announce_period_change(w, "hall")[0])
        for _ in range(12 * 12):  # to afternoon indoors: silent
            advance(w)
        self.assertEqual(announce_period_change(w, "lib"), [])
        self.assertFalse(is_night(w))

    def test_night_via_game(self):
        ctx = make_ctx()
        configure_clock(ctx.world, "19:50", 5)
        set_outdoors(ctx.world, "hall")
        g = Game(ctx.world, ctx.player)
        out = [g.submit("look") for _ in range(4)]
        self.assertTrue(any("Night falls" in o for o in out))
        self.assertTrue(is_night(ctx.world))
        self.assertIn("Stars", sky_text(ctx.world))


if __name__ == "__main__":
    unittest.main()
