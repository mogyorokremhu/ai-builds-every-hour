import os
import tempfile
import unittest

from chatbot import (Bot, Channel, FakeGateway, Message, ReminderPlugin, TimerWheel, User,
                     VirtualClock)
from chatbot.persist import JobStore, restore, snapshot

A = User(1, "alice")
CH = Channel(10, "general", guild_id=5)


def make(start=0.0):
    clock = VirtualClock(start)
    wheel = TimerWheel(clock)
    bot = Bot(FakeGateway())
    bot.gateway.connect()
    plugin = bot.plugins.load(ReminderPlugin(wheel))
    return clock, wheel, bot, plugin


def say(bot, clock, text):
    gw = bot.gateway
    n = len(gw.sent)
    bot.handle_message(Message(n + 100, A, CH, text, timestamp=clock.now()))
    return [m.content for m in gw.sent[n:]]


class PersistTests(unittest.TestCase):
    def test_snapshot_roundtrip_keeps_ids_and_due(self):
        clock, wheel, bot, plugin = make()
        say(bot, clock, "!remind 1h bread")
        say(bot, clock, "!remind 2h tea")
        data = snapshot(plugin)
        self.assertEqual([i["id"] for i in data["reminders"]], [1, 2])
        clock2, wheel2, bot2, plugin2 = make()
        self.assertEqual(restore(plugin2, data), 2)
        self.assertEqual(plugin2.reminders[2].due, 7200)
        self.assertEqual(plugin2._next_id, 3)
        wheel2.advance(3600)
        self.assertIn("bread", bot2.gateway.sent[-1].content)
        self.assertEqual(list(plugin2.reminders), [2])

    def test_missed_fire_vs_drop(self):
        clock, wheel, bot, plugin = make()
        say(bot, clock, "!remind 10m soon")
        say(bot, clock, "!remind 5h later")
        data = snapshot(plugin)
        c2, w2, b2, p2 = make(start=3600)  # restarted an hour later
        self.assertEqual(restore(p2, data, missed="fire"), 2)
        w2.advance(0)
        self.assertEqual(len(b2.gateway.sent), 1)
        self.assertIn("soon", b2.gateway.sent[0].content)
        c3, w3, b3, p3 = make(start=3600)
        self.assertEqual(restore(p3, data, missed="drop"), 1)
        w3.advance(0)
        self.assertEqual(b3.gateway.sent, [])
        self.assertEqual(list(p3.reminders), [2])

    def test_restore_replaces_existing_and_new_ids_continue(self):
        clock, wheel, bot, plugin = make()
        say(bot, clock, "!remind 1h one")
        data = snapshot(plugin)
        say(bot, clock, "!remind 2h two")
        restore(plugin, data)
        self.assertEqual(list(plugin.reminders), [1])
        out = say(bot, clock, "!remind 3h three")
        self.assertIn("#2", out[0])

    def test_bad_arguments(self):
        _, _, _, plugin = make()
        with self.assertRaises(ValueError):
            restore(plugin, {"version": 99, "reminders": []})
        with self.assertRaises(ValueError):
            restore(plugin, {"version": 1, "reminders": []}, missed="nope")

    def test_jobstore_file(self):
        with tempfile.TemporaryDirectory() as d:
            store = JobStore(os.path.join(d, "jobs.json"))
            clock, wheel, bot, plugin = make()
            say(bot, clock, "!remind 90m stretch")
            store.save(plugin)
            self.assertEqual(os.listdir(d), ["jobs.json"])
            _, _, _, p2 = make()
            self.assertEqual(store.load(p2), 1)
            self.assertEqual(p2.reminders[1].text, "stretch")

    def test_jobstore_missing_or_corrupt(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "jobs.json")
            _, _, _, plugin = make()
            store = JobStore(path)
            self.assertEqual(store.load(plugin), 0)
            with open(path, "w") as f:
                f.write("{not json")
            self.assertEqual(store.load(plugin), 0)


if __name__ == "__main__":
    unittest.main()
