import unittest

from chatbot import Bot, Channel, FakeGateway, Message, User, Permission
from chatbot.welcome import (WelcomePlugin, WelcomeError, render, validate_template)

ADMIN, BOB = User(1, "admin"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)
HALL = 77


class WelcomeTests(unittest.TestCase):
    def setUp(self):
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        self.bot.permissions.create_role(5, "admin", Permission.MANAGE_GUILD)
        self.bot.permissions.assign(5, ADMIN.id, "admin")
        self.w = self.bot.plugins.load(WelcomePlugin(server_names={5: "Castle"}))

    def say(self, text, user=ADMIN):
        gw = self.bot.gateway
        n = len(gw.sent)
        self.bot.handle_message(Message(500 + n, user, CH, text))
        return [m.content for m in gw.sent[n:]]

    def join(self, user=BOB, count=9):
        self.bot.gateway.script("member_join", guild_id=5, user=user, member_count=count)
        self.bot.gateway.run_until_empty()

    def test_render(self):
        self.assertEqual(render("hi {user} {mention} {server} {count} {nope}", BOB, "S", 3),
                         "hi bob <@2> S 3 {nope}")
        with self.assertRaises(WelcomeError):
            validate_template("   ")
        with self.assertRaises(WelcomeError):
            validate_template("x" * 400)
        with self.assertRaises(WelcomeError):
            validate_template("{unclosed")

    def test_silent_until_channel_set(self):
        self.join()
        self.assertEqual(self.bot.gateway.sent, [])
        self.assertEqual(self.w.greeted, [])

    def test_join_greeting(self):
        self.assertIn("channel set", self.say(f"!welcome channel {HALL}")[0])
        self.join()
        m = self.bot.gateway.sent[-1]
        self.assertEqual(m.channel_id, HALL)
        self.assertEqual(m.content, "👋 Welcome to Castle, <@2>! You are member #9.")
        self.assertEqual(self.w.greeted, [2])

    def test_custom_message_and_test_preview(self):
        self.say(f"!welcome channel {HALL}")
        self.say("!welcome message Hey {user}, enjoy {server}!")
        self.assertIn("Hey admin, enjoy Castle!", self.say("!welcome test")[0])
        self.join()
        self.assertEqual(self.bot.gateway.sent[-1].content, "Hey bob, enjoy Castle!")

    def test_bots_skipped_and_toggle(self):
        self.say(f"!welcome channel {HALL}")
        self.join(User(9, "robo", bot=True))
        self.assertEqual(self.w.greeted, [])
        self.say("!welcome off")
        self.join()
        self.assertEqual(self.w.greeted, [])
        self.say("!welcome on")
        self.join()
        self.assertEqual(self.w.greeted, [2])

    def test_goodbye(self):
        self.say(f"!welcome channel {HALL}")
        self.bot.gateway.script("member_leave", guild_id=5, user=BOB)
        self.bot.gateway.run_until_empty()
        self.assertEqual(len(self.bot.gateway.sent), 1)  # only the command reply
        self.say("!welcome goodbye Bye {user}")
        self.bot.gateway.script("member_leave", guild_id=5, user=BOB)
        self.bot.gateway.run_until_empty()
        self.assertEqual(self.bot.gateway.sent[-1].content, "Bye bob")
        self.assertIn("disabled", self.say("!welcome goodbye off")[0])

    def test_permission_validation_reset(self):
        self.assertIn("permission", self.say("!welcome show", BOB)[0].lower())
        self.assertIn("❌", self.say("!welcome channel abc")[0])
        self.assertIn("❌", self.say("!welcome message {broken")[0])
        self.assertIn("❌ Usage", self.say("!welcome frobnicate")[0])
        self.say(f"!welcome channel {HALL}")
        self.assertIn(str(HALL), self.say("!welcome show")[0])
        self.assertIn("Reset 1", self.say("!welcome reset")[0])
        self.assertIn("not set", self.say("!welcome show")[0])


if __name__ == "__main__":
    unittest.main()
