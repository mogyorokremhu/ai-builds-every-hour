import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from chatbot.models import User, Channel, Guild, Message
from chatbot.events import EventBus


class ModelTests(unittest.TestCase):
    def setUp(self):
        self.alice = User(1, "Alice")
        self.bob = User(2, "Bob")
        self.guild = Guild(10, "Lab", owner_id=1)
        self.guild.add_member(self.alice)
        self.guild.add_member(self.bob)
        self.general = self.guild.add_channel(Channel(100, "general", 10))

    def test_mentions_and_lookup(self):
        self.assertEqual(self.alice.mention, "<@1>")
        self.assertEqual(self.general.mention, "<#100>")
        self.assertEqual(self.guild.find_member("bOb"), self.bob)
        self.assertIs(self.guild.find_channel("general"), self.general)
        self.assertEqual(self.guild.owner, self.alice)

    def test_wrong_guild_channel_rejected(self):
        with self.assertRaises(ValueError):
            self.guild.add_channel(Channel(5, "x", 99))

    def test_dm_channel(self):
        self.assertTrue(Channel(7, "dm").is_dm)
        self.assertFalse(self.general.is_dm)

    def test_message_mentions_extracted(self):
        m = Message(1, self.alice, self.general, "hi <@2> and <@!3> and <@2> <@x> <@9")
        self.assertEqual(m.mentions, [2, 3])
        self.assertEqual(m.guild_id, 10)

    def test_remove_member(self):
        self.assertEqual(self.guild.remove_member(2), self.bob)
        self.assertIsNone(self.guild.remove_member(2))


class BusTests(unittest.TestCase):
    def test_priority_then_registration_order(self):
        bus, seen = EventBus(), []
        bus.on("e", lambda: seen.append("c"), priority=5)
        bus.on("e", lambda: seen.append("a"), priority=-1)
        bus.on("e", lambda: seen.append("b"))
        bus.on("e", lambda: seen.append("b2"))
        bus.emit("e")
        self.assertEqual(seen, ["a", "b", "b2", "c"])

    def test_decorator_and_results(self):
        bus = EventBus()

        @bus.on("sum")
        def add(a, b):
            return a + b
        self.assertEqual(bus.emit("sum", 2, b=3), [5])
        self.assertEqual(bus.emit("nothing"), [])

    def test_once_and_off(self):
        bus, n = EventBus(), []
        bus.on("e", lambda: n.append(1), once=True)
        h = lambda: n.append(2)
        bus.on("e", h)
        bus.emit("e"); bus.emit("e")
        self.assertEqual(n, [1, 2, 2])
        self.assertTrue(bus.off("e", h))
        self.assertFalse(bus.off("e", h))
        self.assertEqual(bus.listeners("e"), 0)

    def test_handler_error_isolated(self):
        bus = EventBus()
        bus.on("e", lambda: 1 / 0, priority=0)
        bus.on("e", lambda: "ok", priority=1)
        self.assertEqual(bus.emit("e"), ["ok"])
        self.assertIsInstance(bus.errors[0][2], ZeroDivisionError)


if __name__ == "__main__":
    unittest.main()
