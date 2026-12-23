import unittest

from advent.clock import advance
from advent.events import fire_due
from advent.game import Game
from advent.timed import running_timers, solve_timer, start_timer, time_left
from tests.test_verbs import make_ctx


class TimedTests(unittest.TestCase):
    def test_warning_then_failure(self):
        w = make_ctx().world
        start_timer(w, "flood", 3, "The room floods!", fail_flag="drowned", warnings={1: "Water at your chin."})
        seen = []
        for _ in range(3):
            advance(w)
            seen += fire_due(w, "x")
        self.assertEqual(seen, ["Water at your chin.", "The room floods!"])
        self.assertIn("drowned", w.flags_set)
        self.assertIsNone(time_left(w, "flood"))

    def test_solve_cancels_and_sets_flag(self):
        w = make_ctx().world
        start_timer(w, "bomb", 5, "Boom.", warnings={2: "Tick."})
        advance(w)
        self.assertEqual(time_left(w, "bomb"), 4)
        self.assertTrue(solve_timer(w, "bomb", flag="defused"))
        self.assertFalse(solve_timer(w, "bomb"))
        for _ in range(6):
            advance(w)
            self.assertEqual(fire_due(w, "x"), [])
        self.assertIn("defused", w.flags_set)

    def test_restart_and_listing_and_game(self):
        ctx = make_ctx()
        start_timer(ctx.world, "a", 4, "A fails.")
        start_timer(ctx.world, "a", 2, "A fails sooner.")
        start_timer(ctx.world, "b", 6, "B fails.")
        self.assertEqual(running_timers(ctx.world), {"a": 2, "b": 6})
        g = Game(ctx.world, ctx.player)
        outs = [g.submit("look") for _ in range(2)]
        self.assertIn("A fails sooner.", outs[1])
        with self.assertRaises(ValueError):
            start_timer(ctx.world, "c", 0, "x")


if __name__ == "__main__":
    unittest.main()
