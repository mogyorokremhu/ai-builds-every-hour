import unittest

from chatbot import Bot, Channel, FakeGateway, Message, User, Permission
from chatbot.moderation import ModerationPlugin, fmt_secs

MOD, BOB, EVE = User(1, "mod"), User(2, "bob"), User(3, "eve")
CH = Channel(10, "general", guild_id=5)


class ModerationTests(unittest.TestCase):
    def setUp(self):
        self.t = [1000.0]
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.bot.permissions.create_role(5, "mod", Permission.KICK_MEMBERS)
        self.bot.permissions.assign(5, MOD.id, "mod")
        self.mod = self.bot.plugins.load(ModerationPlugin(clock=lambda: self.t[0]))

    def say(self, text, user=MOD):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(len(gw.sent) + 100, user, CH, text))
        return [m.content for m in gw.sent[n:]]

    def test_fmt(self):
        self.assertEqual(fmt_secs(3725), "1h2m5s")
        self.assertEqual(fmt_secs(0), "0s")

    def test_requires_permission(self):
        out = self.say("!warn <@3> spam", BOB)
        self.assertIn("permission", out[0].lower())
        self.assertEqual(self.mod.mods.warnings(5, 3), [])

    def test_warn_list_clear(self):
        self.assertIn("1/3", self.say("!warn <@2> being rude")[0])
        self.assertIn("being rude", self.say("!warnings <@2>")[0])
        self.assertIn("Cleared 1", self.say("!clearwarns <@2>")[0])
        self.assertIn("no warnings", self.say("!warnings <@2>")[0])

    def test_automute_on_third_warning(self):
        for _ in range(2):
            self.say("!warn <@2> x")
        self.assertFalse(self.mod.is_muted(5, 2))
        self.assertIn("Auto-muted", self.say("!warn <@2> x")[0])
        self.assertTrue(self.mod.is_muted(5, 2))

    def test_mute_expiry_and_attempts(self):
        self.assertIn("muted for 10m", self.say("!mute <@2> 10m")[0])
        self.say("hello", BOB)
        self.assertEqual(self.mod.muted_attempts[2], 1)
        self.assertIn("left", self.say("!mutes")[0])
        self.t[0] += 601
        self.assertFalse(self.mod.is_muted(5, 2))
        self.assertEqual(self.say("!mutes"), ["Nobody is muted."])

    def test_unmute_and_self_guard(self):
        self.say("!mute <@2> 1h")
        self.assertIn("unmuted", self.say("!unmute <@2>")[0])
        self.assertIn("wasn't muted", self.say("!unmute <@2>")[0])
        self.assertIn("yourself", self.say("!warn <@1> hi")[0])
        self.assertIn("between", self.say("!mute <@2> 90d")[0])


if __name__ == "__main__":
    unittest.main()
