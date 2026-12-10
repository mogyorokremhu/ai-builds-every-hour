import unittest
from datetime import datetime, timezone

from chatbot.clock import VirtualClock
from chatbot.cron import CronError, CronExpr, CronScheduler
from chatbot.timers import TimerWheel


def ts(y, mo, d, h=0, mi=0):
    return datetime(y, mo, d, h, mi, tzinfo=timezone.utc).timestamp()


class CronExprTests(unittest.TestCase):
    def test_every_15(self):
        e = CronExpr("*/15 * * * *")
        self.assertEqual(e.next_after(ts(2026, 1, 1, 10, 1)), ts(2026, 1, 1, 10, 15))
        self.assertEqual(e.next_after(ts(2026, 1, 1, 10, 45)), ts(2026, 1, 1, 11, 0))

    def test_strictly_after(self):
        e = CronExpr("30 12 * * *")
        self.assertEqual(e.next_after(ts(2026, 1, 1, 12, 30)), ts(2026, 1, 2, 12, 30))

    def test_names_and_ranges(self):
        e = CronExpr("0 9 * jan-mar mon-fri")
        # 2026-01-03 is Saturday -> next Monday the 5th
        self.assertEqual(e.next_after(ts(2026, 1, 3, 9, 0)), ts(2026, 1, 5, 9, 0))
        self.assertEqual(e.next_after(ts(2026, 3, 31, 9, 0)), ts(2027, 1, 1, 9, 0))

    def test_dom_or_dow(self):
        e = CronExpr("0 0 13 * fri")
        self.assertTrue(e.matches(ts(2026, 12, 13)))  # Sunday the 13th
        self.assertTrue(e.matches(ts(2026, 12, 11)))  # Friday

    def test_aliases_and_sunday_7(self):
        self.assertEqual(CronExpr("@hourly").next_after(ts(2026, 5, 5, 5, 5)), ts(2026, 5, 5, 6, 0))
        self.assertTrue(CronExpr("0 0 * * 7").matches(ts(2026, 12, 13)))

    def test_leap_day(self):
        self.assertEqual(CronExpr("0 0 29 2 *").next_after(ts(2026, 3, 1)), ts(2028, 2, 29))

    def test_errors(self):
        for bad in ["* * * *", "61 * * * *", "*/0 * * * *", "a * * * *", "5-1 * * * *", "0 0 31 2 *"][:5]:
            with self.assertRaises(CronError):
                CronExpr(bad)
        with self.assertRaises(CronError):
            CronExpr("0 0 31 2 *").next_after(0)


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.clock = VirtualClock(ts(2026, 1, 1, 0, 0))
        self.wheel = TimerWheel(self.clock)
        self.cron = CronScheduler(self.wheel)

    def test_recurring(self):
        hits = []
        self.cron.add("tick", "*/10 * * * *", lambda: hits.append(self.clock.now()))
        self.wheel.advance(3600)
        self.assertEqual(len(hits), 6)
        self.assertEqual(hits[0], ts(2026, 1, 1, 0, 10))

    def test_remove_and_duplicate(self):
        n = []
        self.cron.add("a", "* * * * *", lambda: n.append(1))
        with self.assertRaises(KeyError):
            self.cron.add("a", "* * * * *", print)
        self.wheel.advance(120)
        self.assertTrue(self.cron.remove("a"))
        self.wheel.advance(600)
        self.assertEqual(len(n), 2)
        self.assertFalse(self.cron.remove("a"))

    def test_failing_job_keeps_schedule(self):
        def boom():
            raise RuntimeError("x")
        job = self.cron.add("b", "* * * * *", boom)
        with self.assertRaises(RuntimeError):
            self.wheel.advance(60)
        self.assertEqual(job.runs, 1)
        self.assertEqual(self.cron.next_runs()[0][1], ts(2026, 1, 1, 0, 2))


if __name__ == "__main__":
    unittest.main()
