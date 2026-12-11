"""Load test with many fake users."""
import unittest

from chatbot import Bot, FakeGateway, install_builtins
from chatbot.loadtest import make_users, run_load


def fresh():
    bot = Bot(FakeGateway())
    install_builtins(bot)
    return bot


class LoadTests(unittest.TestCase):
    def test_users_unique(self):
        us = make_users(50)
        self.assertEqual(len({u.id for u in us}), 50)
        self.assertEqual(us[0].name, "user0001")

    def test_counts_add_up(self):
        r = run_load(fresh(), users=40, messages_per_user=5)
        self.assertEqual(r.messages, 200)
        self.assertEqual(sum(r.per_command.values()), r.handled)
        self.assertEqual(sum(r.per_user.values()), r.replies)
        self.assertGreater(r.handled, 0)
        self.assertLess(r.handled, r.messages)  # chatter is ignored

    def test_deterministic_with_seed(self):
        a = run_load(fresh(), users=20, messages_per_user=4, seed=7)
        b = run_load(fresh(), users=20, messages_per_user=4, seed=7)
        self.assertEqual((a.handled, a.replies, dict(a.per_command)),
                         (b.handled, b.replies, dict(b.per_command)))

    def test_ping_only_replies_once_each(self):
        bot = fresh()
        r = run_load(bot, users=10, messages_per_user=3, commands=["ping"])
        self.assertEqual(r.per_command.get("ping", 0), r.handled)
        self.assertEqual(r.replies, r.handled)

    def test_virtual_clock_advances(self):
        bot = fresh()
        r = run_load(bot, users=10, messages_per_user=10, gap=0.1)
        self.assertAlmostEqual(r.virtual_seconds, 10.0, places=6)
        self.assertAlmostEqual(bot.gateway.clock, 10.0, places=6)

    def test_percentiles_and_summary(self):
        r = run_load(fresh(), users=5, messages_per_user=5)
        self.assertLessEqual(r.percentile(50), r.percentile(99))
        self.assertIn("5 users, 25 messages", r.summary())

    def test_large_run_is_fast(self):
        r = run_load(fresh(), users=500, messages_per_user=4)
        self.assertEqual(r.messages, 2000)
        self.assertLess(sum(r.latencies), 10.0)

    def test_bad_args(self):
        with self.assertRaises(ValueError):
            run_load(fresh(), users=0)


if __name__ == "__main__":
    unittest.main()
