import unittest

from chatbot import (Bot, Channel, FakeGateway, Message, PluginError, ReminderPlugin, TimerWheel,
                     User, VirtualClock, fmt_duration)

A = User(1, "alice")
B = User(2, "bob")
CH = Channel(10, "general", guild_id=5)


class ReminderTests(unittest.TestCase):
    def setUp(self):
        self.clock = VirtualClock()
        self.wheel = TimerWheel(self.clock)
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.plugin = self.bot.plugins.load(ReminderPlugin(self.wheel))

    def say(self, text, user=A):
        gw = self.bot.gateway
        before = len(gw.sent)
        self.bot.handle_message(Message(len(gw.sent) + 100, user, CH, text, timestamp=self.clock.now()))
        return [m.content for m in gw.sent[before:]]

    def test_fmt_duration(self):
        self.assertEqual(fmt_duration(0), "0s")
        self.assertEqual(fmt_duration(5430), "1h 30m 30s")
        self.assertEqual(fmt_duration(90000), "1d 1h")

    def test_set_and_fire(self):
        out = self.say("!remind 1h30m take out the bread")
        self.assertIn("#1", out[0])
        self.assertIn("1h 30m", out[0])
        self.wheel.advance(5399)
        self.assertEqual(len(self.bot.gateway.sent), 1)
        self.wheel.advance(1)
        self.assertEqual(self.bot.gateway.sent[-1].content, f"⏰ {A.mention} reminder: take out the bread")
        self.assertEqual(self.bot.gateway.sent[-1].channel_id, CH.id)
        self.assertEqual(self.plugin.reminders, {})

    def test_list_and_cancel(self):
        self.say("!remind 10m a")
        self.say("!remind 5m b")
        out = self.say("!reminders")[0].splitlines()
        self.assertTrue(out[0].startswith("#2 in 5m"))
        self.assertTrue(out[1].startswith("#1 in 10m"))
        self.assertIn("cancelled", self.say("!unremind 2")[0])
        self.wheel.advance(3600)
        texts = [m.content for m in self.bot.gateway.sent]
        self.assertFalse(any("reminder: b" in t for t in texts))
        self.assertTrue(any("reminder: a" in t for t in texts))

    def test_cannot_cancel_others(self):
        self.say("!remind 10m secret")
        self.assertIn("No reminder #1", self.say("!unremind 1", user=B)[0])
        self.assertEqual(self.say("!reminders", user=B), ["You have no pending reminders."])

    def test_validation(self):
        self.assertIn("at most", self.say("!remind 31d x")[0])
        self.assertIn("what to remind", self.say("!remind 5m")[0])
        for i in range(10):
            self.say(f"!remind 1h item{i}")
        self.assertIn("already have 10", self.say("!remind 1h one more")[0])

    def test_unload_cancels_timers(self):
        self.say("!remind 1m x")
        self.bot.plugins.unload("reminders")
        self.wheel.advance(120)
        self.assertEqual(len(self.bot.gateway.sent), 1)

    def test_requires_timer_wheel(self):
        bot = Bot(FakeGateway())
        with self.assertRaises(PluginError):
            bot.plugins.load(ReminderPlugin)


if __name__ == "__main__":
    unittest.main()
