import unittest

from chatbot import (BadArgument, Bot, Channel, CommandRegistry, ErrorHooks, FakeGateway,
                     Guild, MissingArgument, User, UserInputError)

A = User(1, "alice")
BOT = User(99, "bot", bot=True)
CH = Channel(10, "general", guild_id=5)


def make(reply_unknown=True):
    reg = CommandRegistry()

    @reg.command()
    def add(ctx, a: int, b: int):
        """Add two numbers."""
        return str(a + b)

    @reg.command()
    def boom(ctx):
        """Always fails."""
        raise ValueError("kaput")

    @reg.command()
    def echo(ctx, text: str = "hi"):
        """Echo."""
        return text

    gw = FakeGateway()
    bot = Bot(gw, reg, reply_unknown=reply_unknown)
    bot.add_guild(Guild(5, "g", owner_id=1))
    return bot, gw


def say(gw, text, user=A, delay=1.0):
    gw.script_message(user, CH, text, delay=delay)


class HookTests(unittest.TestCase):
    def test_global_handler_suppresses_default_reply(self):
        bot, gw = make()
        seen = []

        @bot.errors.on_error(ValueError)
        def h(ctx, exc):
            seen.append(str(exc))
            ctx.send("custom oops")
            return True

        say(gw, "!boom")
        bot.run()
        self.assertEqual(seen, ["kaput"])
        self.assertEqual(gw.sent_texts(), ["custom oops"])

    def test_unhandled_falls_back_to_default(self):
        bot, gw = make()
        bot.errors.on_error(KeyError)(lambda ctx, exc: True)
        say(gw, "!boom")
        bot.run()
        self.assertIn("failed: ValueError", gw.sent_texts()[0])

    def test_handler_returning_false_passes_on(self):
        bot, gw = make()
        order = []
        bot.errors.on_error(Exception)(lambda c, e: order.append("generic") or True)
        bot.errors.on_error(ValueError)(lambda c, e: order.append("specific") and False)
        say(gw, "!boom")
        bot.run()
        self.assertEqual(order, ["specific", "generic"])

    def test_command_handler_runs_before_global(self):
        bot, gw = make()
        order = []
        bot.errors.on_error()(lambda c, e: order.append("global") or True)
        bot.errors.on_command_error("boom")(lambda c, e: order.append("cmd") or True)
        say(gw, "!boom")
        bot.run()
        self.assertEqual(order, ["cmd"])

    def test_user_input_errors_reach_hooks(self):
        bot, gw = make()
        kinds = []

        @bot.errors.on_error(UserInputError)
        def h(ctx, exc):
            kinds.append(type(exc))
            return type(exc) is MissingArgument

        say(gw, "!add 1")
        say(gw, "!add 1 x")
        bot.run()
        self.assertEqual(kinds, [MissingArgument, BadArgument])
        self.assertEqual(len(gw.sent_texts()), 1)

    def test_broken_handler_is_recorded_not_fatal(self):
        bot, gw = make()

        def bad(ctx, exc):
            raise RuntimeError("handler bug")

        bot.errors.on_error()(bad)
        say(gw, "!boom")
        bot.run()
        self.assertEqual(bot.errors.failures[0][0], "bad")
        self.assertTrue(gw.sent_texts())

    def test_dispatch_standalone(self):
        hooks = ErrorHooks()
        hooks.on_error(KeyError)(lambda c, e: True)
        self.assertTrue(hooks.dispatch(None, KeyError("x")))
        self.assertFalse(hooks.dispatch(None, ValueError("x")))


class RoundTripTests(unittest.TestCase):
    def test_full_conversation(self):
        bot, gw = make()
        events = []
        bot.events.on("command", lambda ctx, cmd: events.append(cmd.name))
        say(gw, "!add 2 3")
        say(gw, "just chatting")
        say(gw, "!echo hello")
        say(gw, "!nope")
        say(gw, "!add 2 3", user=BOT)
        bot.run()
        texts = gw.sent_texts()
        self.assertEqual(texts[0], "5")
        self.assertEqual(texts[1], "hello")
        self.assertIn("nope", texts[2].lower())
        self.assertEqual(len(texts), 3)
        self.assertEqual(events, ["add", "echo"])
        self.assertEqual(bot.commands_run, 2)

    def test_prefix_change_round_trip(self):
        bot, gw = make()
        say(gw, "!prefix ?")
        say(gw, "!add 1 1")
        say(gw, "?add 1 1")
        bot.run()
        texts = gw.sent_texts()
        self.assertIn("Prefix is now `?`", texts[0])
        self.assertEqual(texts[-1], "2")
        self.assertEqual(len(texts), 2)

    def test_ready_event(self):
        bot, gw = make()
        ready = []
        bot.events.on("ready", lambda b: ready.append(b))
        bot.run()
        self.assertEqual(ready, [bot])


if __name__ == "__main__":
    unittest.main()
