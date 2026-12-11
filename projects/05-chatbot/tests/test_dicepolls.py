import random
import unittest

from chatbot import (Bot, Channel, DiceError, DicePollPlugin, FakeGateway, Message, User,
                     parse_dice, roll_dice)

A, B = User(1, "alice"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)


class DiceTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_dice("2d6+3"), (2, 6, 3))
        self.assertEqual(parse_dice("d20"), (1, 20, 0))
        self.assertEqual(parse_dice("3D8 - 2"), (3, 8, -2))

    def test_parse_errors(self):
        for bad in ("banana", "0d6", "101d6", "1d1", "1d1001", "2d"):
            with self.assertRaises(DiceError, msg=bad):
                parse_dice(bad)

    def test_roll_range_and_seed(self):
        for _ in range(50):
            rolls, mod, total = roll_dice("4d6+1", random.Random())
            self.assertTrue(all(1 <= r <= 6 for r in rolls))
            self.assertEqual(total, sum(rolls) + 1)
        self.assertEqual(roll_dice("5d10", random.Random(7)), roll_dice("5d10", random.Random(7)))


class PollTests(unittest.TestCase):
    def setUp(self):
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.plugin = self.bot.plugins.load(DicePollPlugin(seed=1))

    def say(self, text, user=A):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(len(gw.sent) + 100, user, CH, text))
        return [m.content for m in gw.sent[n:]]

    def test_roll_command(self):
        out = self.say("!roll 2d6+3")[0]
        self.assertIn("🎲", out)
        self.assertIn("**", out)
        self.assertIn("not a dice expression", self.say("!roll nope")[0])

    def test_poll_lifecycle(self):
        out = self.say("!poll Best color? | red | blue")[0]
        self.assertIn("Poll #1", out)
        self.assertIn("Voted for red", self.say("!vote 1 1")[0])
        self.assertIn("Changed vote to blue", self.say("!vote 1 2")[0])
        self.say("!vote 1 1", B)
        self.assertEqual(self.plugin.polls[1].tally(), [1, 1])
        self.assertIn("50%", self.say("!results 1")[0])

    def test_vote_validation(self):
        self.say("!poll Q? | a | b")
        self.assertIn("1 to 2", self.say("!vote 1 3")[0])
        self.assertIn("No poll #9", self.say("!vote 9 1")[0])

    def test_end_poll_author_only(self):
        self.say("!poll Q? | a | b")
        self.assertIn("Only the poll's author", self.say("!endpoll 1", B)[0])
        self.assertIn("(closed)", self.say("!endpoll 1")[0])
        self.assertIn("closed", self.say("!vote 1 1", B)[0])

    def test_poll_usage_errors(self):
        self.assertIn("Usage", self.say("!poll just a question")[0])
        many = " | ".join(["q"] + [f"o{i}" for i in range(10)])
        self.assertIn("At most", self.say("!poll " + many)[0])


if __name__ == "__main__":
    unittest.main()
