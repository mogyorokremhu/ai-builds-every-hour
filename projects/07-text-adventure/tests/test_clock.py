import unittest

from advent.clock import (advance, clock_minutes, configure_clock, day_number, format_time,
                          parse_hhmm, turn_count)
from advent.game import Game
from tests.test_verbs import make_ctx


class ClockTests(unittest.TestCase):
    def test_format_time(self):
        self.assertEqual(format_time(0), "12:00 am")
        self.assertEqual(format_time(450), "7:30 am")
        self.assertEqual(format_time(720), "12:00 pm")
        self.assertEqual(format_time(23 * 60 + 59), "11:59 pm")

    def test_parse_bad(self):
        with self.assertRaises(ValueError):
            parse_hhmm("25:00")
        with self.assertRaises(ValueError):
            parse_hhmm("noon")

    def test_wrap_and_day(self):
        w = make_ctx().world
        configure_clock(w, "23:50", 5)
        self.assertEqual(day_number(w), 1)
        advance(w, 2)
        self.assertEqual(clock_minutes(w), 0)
        self.assertEqual(day_number(w), 2)
        self.assertEqual(turn_count(w), 2)

    def test_verbs_via_game(self):
        ctx = make_ctx()
        configure_clock(ctx.world, "08:00", 10)
        g = Game(ctx.world, ctx.player)
        g.submit("look")
        g.submit("look")
        self.assertIn("8:20 am on day 1", g.submit("time"))
        self.assertIn("3 turns", g.submit("turns"))

    def test_bad_minutes(self):
        with self.assertRaises(ValueError):
            configure_clock(make_ctx().world, "08:00", 0)


if __name__ == "__main__":
    unittest.main()
