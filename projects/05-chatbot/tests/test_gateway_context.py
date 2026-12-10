import unittest

from chatbot import (Channel, Context, EventBus, FakeGateway, Gateway, GatewayError, Message,
                     OutgoingMessage, User, split_text)

ALICE = User(1, "alice")
BOB = User(2, "bob")
GEN = Channel(10, "general", guild_id=5)


class GatewayTests(unittest.TestCase):
    def test_abstract(self):
        with self.assertRaises(TypeError):
            Gateway()

    def test_connect_twice_and_send_closed(self):
        gw = FakeGateway()
        with self.assertRaises(GatewayError):
            gw.send(OutgoingMessage(10, "x"))
        gw.connect()
        with self.assertRaises(GatewayError):
            gw.connect()

    def test_needs_callback(self):
        gw = FakeGateway()
        gw.connect()
        gw.script("ping")
        with self.assertRaises(GatewayError):
            gw.poll()

    def test_replay_order_and_clock(self):
        gw = FakeGateway(start_time=100)
        seen = []
        gw.set_callback(lambda n, d: seen.append((n, gw.clock)))
        gw.connect()
        gw.script("a", 1).script("b", 2.5).script("c")
        self.assertEqual(gw.run_until_empty(), 3)
        self.assertEqual(seen, [("a", 101), ("b", 103.5), ("c", 103.5)])
        self.assertFalse(gw.poll())

    def test_message_timestamp_stamped(self):
        gw = FakeGateway(start_time=5)
        got = []
        gw.set_callback(lambda n, d: got.append(d["message"]))
        gw.connect()
        gw.script_message(ALICE, GEN, "hi <@2>", delay=2)
        gw.run_until_empty()
        self.assertEqual(got[0].timestamp, 7)
        self.assertEqual(got[0].mentions, [2])

    def test_dispatch_order_through_bus(self):
        gw = FakeGateway()
        bus = EventBus()
        order = []
        bus.on("message_create", lambda m: order.append(("late", m.content)), priority=5)
        bus.on("message_create", lambda m: order.append(("early", m.content)), priority=-1)
        gw.set_callback(lambda n, d: bus.emit(n, d["message"]))
        gw.connect()
        gw.script_message(ALICE, GEN, "one").script_message(BOB, GEN, "two")
        gw.run_until_empty()
        self.assertEqual(order, [("early", "one"), ("late", "one"), ("early", "two"), ("late", "two")])


class ContextTests(unittest.TestCase):
    def make(self):
        gw = FakeGateway()
        gw.connect()
        msg = Message(77, ALICE, GEN, "!ping")
        return gw, Context(msg, gw)

    def test_send_and_reply(self):
        gw, ctx = self.make()
        ctx.send("pong")
        ctx.reply("pong2")
        ctx.mention_reply("hey")
        self.assertEqual(gw.sent_texts(), ["pong", "pong2", "<@1> hey"])
        self.assertIsNone(gw.sent[0].reply_to)
        self.assertEqual(gw.sent[1].reply_to, 77)
        self.assertEqual({m.channel_id for m in gw.sent}, {10})
        self.assertEqual(len({m.id for m in gw.sent}), 3)

    def test_long_reply_split(self):
        gw, ctx = self.make()
        ctx.reply("word " * 900)
        self.assertGreater(len(gw.sent), 1)
        self.assertTrue(all(len(t) <= 2000 for t in gw.sent_texts()))
        self.assertEqual(gw.sent[0].reply_to, 77)
        self.assertIsNone(gw.sent[1].reply_to)

    def test_split_text(self):
        self.assertEqual(split_text("abc"), ["abc"])
        self.assertEqual(split_text(""), [""])
        self.assertEqual(split_text("aaaa bbbb", 5), ["aaaa", "bbbb"])
        self.assertEqual(split_text("x" * 7, 3), ["xxx", "xxx", "x"])
        self.assertEqual("".join(split_text("a\nb\nc\nd", 3)).replace("\n", ""), "abcd")


if __name__ == "__main__":
    unittest.main()
