import unittest

from advent.clock import advance
from advent.events import fire_due, schedule_event
from advent.ordering import limit_per_turn, set_priority, upcoming
from tests.test_verbs import make_ctx


class OrderingTests(unittest.TestCase):
    def test_priority_within_turn(self):
        w = make_ctx().world
        schedule_event(w, 1, "low", priority=-1)
        schedule_event(w, 1, "mid")
        schedule_event(w, 1, "high", priority=5)
        advance(w)
        self.assertEqual(fire_due(w, "x"), ["high", "mid", "low"])

    def test_overdue_beats_priority_and_ties_stable(self):
        w = make_ctx().world
        schedule_event(w, 2, "late-high", priority=9)
        schedule_event(w, 1, "early")
        schedule_event(w, 2, "a")
        schedule_event(w, 2, "b")
        advance(w, 2)
        self.assertEqual(fire_due(w, "x"), ["early", "late-high", "a", "b"])

    def test_set_priority_and_upcoming(self):
        w = make_ctx().world
        schedule_event(w, 3, "one", name="one")
        schedule_event(w, 3, "two", name="two")
        self.assertEqual(set_priority(w, "two", 4), 1)
        self.assertEqual([u[2] for u in upcoming(w)], ["two", "one"])

    def test_limit_per_turn_carries_over(self):
        w = make_ctx().world
        self.assertEqual(limit_per_turn(w, ["a", "b", "c"], 2), ["a", "b"])
        self.assertEqual(limit_per_turn(w, ["d"], 2), ["c", "d"])
        with self.assertRaises(ValueError):
            limit_per_turn(w, [], 0)
