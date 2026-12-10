import unittest

from chatbot import (Bot, Channel, CommandRegistry, FakeGateway, Guild, PrefixConfig, PrefixError,
                     User)

OWNER = User(1, "owner")
BOB = User(2, "bob")
ROBOT = User(3, "robot", bot=True)
G1 = Channel(10, "general", guild_id=5)
G2 = Channel(11, "lounge", guild_id=6)
DM = Channel(12, "dm")


def make(**kw):
    gw = FakeGateway()
    reg = CommandRegistry()

    @reg.command("add")
    def add(ctx, a: int, b: int = 1):
        """Add numbers."""
        return str(a + b)

    @reg.command("boom")
    def boom(ctx):
        raise RuntimeError("x")

    @reg.command("plain")
    def plain():
        return "plain!"

    bot = Bot(gw, reg, **kw)
    bot.add_guild(Guild(5, "One", owner_id=1))
    return bot, gw


class BotTests(unittest.TestCase):
    def test_round_trip_and_ctx(self):
        bot, gw = make()
        gw.script_message(BOB, G1, "!add 2 3")
        bot.run()
        self.assertEqual(gw.sent_texts(), ["5"])
        self.assertEqual(bot.commands_run, 1)

    def test_default_arg_and_no_ctx_command(self):
        bot, gw = make()
        gw.script_message(BOB, G1, "!add 4").script_message(BOB, G1, "!plain")
        bot.run()
        self.assertEqual(gw.sent_texts(), ["5", "plain!"])

    def test_bots_and_non_commands_ignored(self):
        bot, gw = make()
        gw.script_message(ROBOT, G1, "!add 1 1").script_message(BOB, G1, "hello")
        bot.run()
        self.assertEqual(gw.sent, [])

    def test_errors_reported(self):
        bot, gw = make()
        gw.script_message(BOB, G1, "!add").script_message(BOB, G1, "!add x")
        bot.run()
        self.assertEqual(len(gw.sent), 2)
        self.assertIn("Usage", gw.sent[0].content)
        self.assertEqual(gw.sent[0].reply_to is not None, True)

    def test_handler_crash_isolated(self):
        bot, gw = make()
        seen = []
        bot.events.on("command_error", lambda ctx, exc: seen.append(type(exc).__name__))
        gw.script_message(BOB, G1, "!boom").script_message(BOB, G1, "!plain")
        bot.run()
        self.assertEqual(seen, ["RuntimeError"])
        self.assertIn("plain!", gw.sent_texts()[-1])

    def test_unknown_silent_by_default(self):
        bot, gw = make()
        unknown = []
        bot.events.on("command_unknown", lambda ctx, name: unknown.append(name))
        gw.script_message(BOB, G1, "!nope")
        bot.run()
        self.assertEqual(unknown, ["nope"])
        self.assertEqual(gw.sent, [])

    def test_unknown_reply_option(self):
        bot, gw = make(reply_unknown=True)
        gw.script_message(BOB, G1, "!ad 1")
        bot.run()
        self.assertIn("add", gw.sent[0].content)


class PrefixTests(unittest.TestCase):
    def test_config(self):
        c = PrefixConfig("!")
        c.set(5, "?")
        self.assertEqual((c.get(5), c.get(6), c.get(None)), ("?", "!", "!"))
        self.assertTrue(c.reset(5))
        self.assertFalse(c.reset(5))
        for bad in ("", "toolong", "a b", "<@1>"):
            with self.assertRaises(PrefixError):
                c.set(5, bad)

    def test_builtin_prefix_command_and_isolation(self):
        bot, gw = make()
        bot.add_guild(Guild(6, "Two", owner_id=1))
        gw.script_message(BOB, G1, "!prefix ?")          # not owner
        gw.script_message(OWNER, G1, "!prefix ?")
        gw.script_message(BOB, G1, "!plain")             # old prefix now dead in guild 5
        gw.script_message(BOB, G1, "?plain")
        gw.script_message(BOB, G2, "!plain")             # other guild unaffected
        gw.script_message(BOB, DM, "!prefix")
        gw.script_message(OWNER, G1, "?prefix reset")
        gw.script_message(BOB, G1, "!plain")
        bot.run()
        t = gw.sent_texts()
        self.assertIn("Only the server owner", t[0])
        self.assertEqual(t[1], "Prefix is now `?`.")
        self.assertEqual(t[2:4], ["plain!", "plain!"])
        self.assertIn("DMs", t[4])
        self.assertIn("reset", t[5])
        self.assertEqual(t[6], "plain!")
        self.assertEqual(len(t), 7)


if __name__ == "__main__":
    unittest.main()
