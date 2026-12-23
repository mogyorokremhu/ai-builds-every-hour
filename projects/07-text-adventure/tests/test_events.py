import unittest

from advent.clock import advance
from advent.events import cancel_event, fire_due, pending_events, schedule_event, schedule_in
from advent.game import Game
from tests.test_verbs import make_ctx


class EventTests(unittest.TestCase):
    def test_fires_at_turn_via_game(self):
        ctx = make_ctx()
        schedule_event(ctx.world, 2, "A bell tolls.", flag="bell")
        g = Game(ctx.world, ctx.player)
        self.assertNotIn("bell tolls", g.submit("look"))
        self.assertIn("A bell tolls.", g.submit("look"))
        self.assertIn("bell", ctx.world.flags_set)
        self.assertNotIn("bell tolls", g.submit("look"))

    def test_room_limited_still_sets_flag(self):
        w = make_ctx().world
        schedule_event(w, 1, "Far off thunder.", room="nowhere", flag="thunder")
        advance(w)
        self.assertEqual(fire_due(w, "elsewhere"), [])
        self.assertIn("thunder", w.flags_set)

    def test_order_and_schedule_in(self):
        w = make_ctx().world
        schedule_event(w, 3, "second")
        schedule_in(w, 1, "first")
        advance(w, 3)
        self.assertEqual(fire_due(w, "x"), ["first", "second"])
        self.assertEqual(pending_events(w), [])

    def test_cancel_and_bad_args(self):
        w = make_ctx().world
        schedule_event(w, 5, "boom", name="b")
        self.assertEqual(cancel_event(w, "b"), 1)
        self.assertEqual(pending_events(w), [])
        with self.assertRaises(ValueError):
            schedule_in(w, 0, "x")
        with self.assertRaises(ValueError):
            schedule_event(w, -1, "x")


if __name__ == "__main__":
    unittest.main()
