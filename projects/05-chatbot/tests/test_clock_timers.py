import unittest

from chatbot import SystemClock, TimerWheel, VirtualClock


class ClockTests(unittest.TestCase):
    def test_advance_and_set(self):
        c = VirtualClock(10)
        self.assertEqual(c.advance(5), 15)
        self.assertEqual(c(), 15)
        self.assertEqual(c.set(20), 20)

    def test_no_backwards(self):
        c = VirtualClock(10)
        with self.assertRaises(ValueError):
            c.advance(-1)
        with self.assertRaises(ValueError):
            c.set(5)

    def test_watchers(self):
        c, seen = VirtualClock(), []
        c.watch(seen.append)
        c.advance(3)
        c.advance(2)
        self.assertEqual(seen, [3, 5])

    def test_system_clock_moves(self):
        self.assertGreater(SystemClock().now(), 1_000_000_000)


class TimerTests(unittest.TestCase):
    def setUp(self):
        self.clock = VirtualClock()
        self.w = TimerWheel(self.clock)
        self.log = []

    def test_fires_in_order_at_due_time(self):
        self.w.call_later(5, lambda: self.log.append(("b", self.clock.now())))
        self.w.call_later(2, lambda: self.log.append(("a", self.clock.now())))
        self.assertEqual(self.w.advance(10), 2)
        self.assertEqual(self.log, [("a", 2), ("b", 5)])
        self.assertEqual(self.clock.now(), 10)

    def test_not_fired_early(self):
        self.w.call_later(5, self.log.append, "x")
        self.w.advance(4.9)
        self.assertEqual(self.log, [])
        self.w.advance(0.1)
        self.assertEqual(self.log, ["x"])

    def test_cancel(self):
        t = self.w.call_later(1, self.log.append, "x")
        self.assertTrue(t.cancel())
        self.assertFalse(t.cancel())
        self.w.advance(5)
        self.assertEqual(self.log, [])
        self.assertEqual(self.w.pending(), [])

    def test_cannot_cancel_fired(self):
        t = self.w.call_later(1, lambda: None)
        self.w.advance(1)
        self.assertTrue(t.fired)
        self.assertFalse(t.cancel())

    def test_callback_schedules_more(self):
        def chain():
            self.log.append(self.clock.now())
            if len(self.log) < 3:
                self.w.call_later(1, chain)
        self.w.call_later(1, chain)
        self.w.advance(10)
        self.assertEqual(self.log, [1, 2, 3])

    def test_same_time_keeps_insertion_order(self):
        for n in "abc":
            self.w.call_at(3, self.log.append, n)
        self.w.advance(3)
        self.assertEqual(self.log, ["a", "b", "c"])

    def test_negative_delay(self):
        with self.assertRaises(ValueError):
            self.w.call_later(-1, lambda: None)

    def test_next_due(self):
        self.assertIsNone(self.w.next_due())
        self.w.call_at(7, lambda: None)
        self.assertEqual(self.w.next_due(), 7)

    def test_advance_needs_virtual(self):
        with self.assertRaises(TypeError):
            TimerWheel(SystemClock()).advance(1)


if __name__ == "__main__":
    unittest.main()
