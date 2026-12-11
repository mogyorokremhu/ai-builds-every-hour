"""Logging and metrics."""
import json
import unittest

from chatbot import Bot, FakeGateway, install_builtins
from chatbot.loadtest import run_load
from chatbot.metrics import Logger, Metrics


def fresh():
    bot = Bot(FakeGateway())
    install_builtins(bot)
    return bot


class LoggerTests(unittest.TestCase):
    def test_level_filter(self):
        lg = Logger("WARNING")
        self.assertIsNone(lg.info("x"))
        self.assertIsNotNone(lg.error("y", a=1))
        self.assertEqual(len(lg.records), 1)

    def test_bad_level(self):
        with self.assertRaises(ValueError):
            Logger("LOUD")

    def test_capacity_and_sink(self):
        out = []
        lg = Logger("DEBUG", capacity=2, sink=out.append)
        for i in range(4):
            lg.debug("e", i=i)
        self.assertEqual([r.fields["i"] for r in lg.records], [2, 3])
        self.assertEqual(len(out), 4)
        self.assertIn("i=0", out[0])

    def test_jsonl(self):
        lg = Logger("INFO")
        lg.info("hello", who="bob")
        row = json.loads(lg.dump_jsonl().strip())
        self.assertEqual((row["event"], row["who"], row["level"]), ("hello", "bob", "INFO"))


class MetricsTests(unittest.TestCase):
    def test_counts_match_load_report(self):
        bot = fresh()
        m = Metrics().attach(bot)
        r = run_load(bot, users=15, messages_per_user=6, seed=3)
        s = m.snapshot()
        self.assertEqual(s["commands_total"], r.handled)
        self.assertEqual(s["messages"], r.messages)

    def test_unknown_and_top(self):
        bot = fresh()
        m = Metrics().attach(bot)
        run_load(bot, users=5, messages_per_user=5, seed=1)
        self.assertLessEqual(len(m.top(2)), 2)
        self.assertIn("messages seen", m.render())

    def test_detach_stops_counting(self):
        bot = fresh()
        m = Metrics().attach(bot)
        m.detach(bot)
        run_load(bot, users=5, messages_per_user=3, seed=1)
        self.assertEqual(m.snapshot()["messages"], 0)


if __name__ == "__main__":
    unittest.main()
