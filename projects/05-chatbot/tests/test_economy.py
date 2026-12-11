import unittest

from chatbot import Bot, Channel, FakeGateway, MemoryStore, Message, User
from chatbot.economy import EconomyError, EconomyPlugin, Ledger

A, B = User(1, "alice"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)


class LedgerTests(unittest.TestCase):
    def test_transfer_rules(self):
        led = Ledger(MemoryStore())
        led.transfer(5, 1, 2, 20)
        self.assertEqual((led.balance(5, 1), led.balance(5, 2)), (30, 70))
        for args in ((1, 2, 0), (1, 1, 5), (1, 2, 999)):
            with self.assertRaises(EconomyError):
                led.transfer(5, *args)

    def test_guilds_isolated_and_top(self):
        led = Ledger(MemoryStore())
        led.add(5, 1, 10)
        led.add(6, 2, 500)
        self.assertEqual(led.top(5), [(1, 60)])


class PluginTests(unittest.TestCase):
    def setUp(self):
        self.t = [0.0]
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.eco = self.bot.plugins.load(EconomyPlugin(clock=lambda: self.t[0], seed=3))

    def say(self, text, user=A):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(len(gw.sent) + 100, user, CH, text))
        return [m.content for m in gw.sent[n:]]

    def test_daily_cooldown(self):
        self.assertIn("+100", self.say("!daily")[0])
        self.assertIn("Come back in 24h", self.say("!daily")[0])
        self.t[0] += 24 * 3600
        self.assertIn("+100", self.say("!daily")[0])

    def test_give_and_balance(self):
        self.assertIn("Sent 30", self.say("!give <@2> 30")[0])
        self.assertIn("**80**", self.say("!bal", B)[0])
        self.assertIn("insufficient", self.say("!give <@2> 500")[0])

    def test_gamble_conserves_or_changes_by_stake(self):
        out = self.say("!gamble 10")[0]
        self.assertTrue(self.eco.ledger.balance(5, 1) in (40, 60), out)
        self.assertIn("Stake", self.say("!gamble 0")[0])

    def test_leaderboard(self):
        self.say("!daily")
        self.say("!bal", B)
        self.say("!give <@2> 10")
        out = self.say("!top")[0]
        self.assertLess(out.index("<@1>"), out.index("<@2>")) if "<@2>" in out else None
        self.assertIn("Leaderboard", out)


if __name__ == "__main__":
    unittest.main()
