import unittest

from chatbot import Bot, Channel, FakeGateway, Message, User
from chatbot.trivia import QUESTION_TIMEOUT, TriviaPlugin, make_hint, normalize

A, B = User(1, "alice"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)
QS = [("games", "Which mob explodes?", "Creeper", ("the creeper",))]


class HelperTests(unittest.TestCase):
    def test_normalize_and_hint(self):
        self.assertEqual(normalize("  The  Danube!! "), "danube")
        self.assertEqual(make_hint("Central Unit"), "C______ U___")


class PluginTests(unittest.TestCase):
    def setUp(self):
        self.t = [0.0]
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.tr = self.bot.plugins.load(TriviaPlugin(clock=lambda: self.t[0], seed=1, questions=QS))

    def say(self, text, user=A):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(len(gw.sent) + 100, user, CH, text))
        return [m.content for m in gw.sent[n:]]

    def test_full_round_and_score(self):
        self.assertIn("Which mob explodes?", self.say("!trivia")[0])
        self.assertIn("already running", self.say("!trivia")[0])
        self.assertIn("Not quite", self.say("!answer zombie")[0])
        self.assertIn("+10", self.say("!answer The Creeper!", B)[0])
        self.assertIn("No active question", self.say("!answer creeper")[0])
        self.assertEqual(self.tr.top(5), [(2, 10)])

    def test_hint_penalty_skip_and_timeout(self):
        self.say("!trivia")
        self.assertIn("C______", self.say("!hint")[0])
        self.assertIn("+6", self.say("!a creeper")[0])
        self.say("!trivia")
        self.assertIn("Creeper", self.say("!skip")[0])
        self.say("!trivia")
        self.t[0] += QUESTION_TIMEOUT + 1
        self.assertIn("No active question", self.say("!answer creeper")[0])

    def test_unknown_category_and_leaderboard(self):
        self.assertIn("Unknown category", self.say("!trivia history")[0])
        self.assertIn("Nobody", self.say("!triviatop")[0])


if __name__ == "__main__":
    unittest.main()
