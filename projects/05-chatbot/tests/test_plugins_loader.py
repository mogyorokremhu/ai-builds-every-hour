import tempfile
import unittest
from pathlib import Path

from chatbot import (Bot, Channel, FakeGateway, Message, Plugin, PluginError, User,
                     load_directory, discover)
from chatbot.plugins import command, listener

A = User(1, "alice")
CH = Channel(10, "general", guild_id=5)


def make_bot():
    return Bot(FakeGateway())


class Greeter(Plugin):
    name = "greeter"

    def __init__(self):
        super().__init__()
        self.log = []

    def on_load(self, bot): self.log.append("load")
    def on_ready(self, bot): self.log.append("ready")
    def on_unload(self, bot): self.log.append("unload")

    @command("hello", aliases=("hi",))
    def hello(self, ctx, who: str = "world"):
        """Say hello."""
        return f"hello {who}"

    @listener("custom")
    def seen(self, x):
        self.log.append(f"custom:{x}")


class PluginTests(unittest.TestCase):
    def test_load_registers_commands_and_listeners(self):
        bot = make_bot()
        p = bot.plugins.load(Greeter)
        self.assertIn("hello", bot.registry)
        self.assertIn("hi", bot.registry)
        self.assertEqual(bot.registry.get("hello").description, "Say hello.")
        bot.events.emit("custom", 7)
        self.assertEqual(p.log, ["load", "custom:7"])

    def test_ready_hook_fires_on_start_and_immediately_when_late(self):
        bot = make_bot()
        p = bot.plugins.load(Greeter)
        bot.start()
        self.assertEqual(p.log, ["load", "ready"])
        bot2 = make_bot(); bot2.start()
        p2 = bot2.plugins.load(Greeter)
        self.assertEqual(p2.log, ["load", "ready"])

    def test_unload_cleans_up(self):
        bot = make_bot()
        p = bot.plugins.load(Greeter)
        bot.plugins.unload("greeter")
        self.assertNotIn("hello", bot.registry)
        self.assertNotIn("hi", bot.registry)
        self.assertEqual(bot.events.listeners("custom"), 0)
        self.assertEqual(p.log[-1], "unload")
        with self.assertRaises(PluginError):
            bot.plugins.unload("greeter")

    def test_duplicate_plugin_and_command_conflicts(self):
        bot = make_bot()
        bot.plugins.load(Greeter)
        with self.assertRaises(PluginError):
            bot.plugins.load(Greeter)

        class Clash(Plugin):
            @command("hello")
            def h(self, ctx): return "x"
        with self.assertRaises(PluginError):
            bot.plugins.load(Clash)
        self.assertNotIn("clash", bot.plugins)

    def test_failing_on_load_rolls_back(self):
        class Bad(Plugin):
            @command("bad")
            def bad(self, ctx): return "x"
            def on_load(self, bot): raise RuntimeError("boom")
        bot = make_bot()
        with self.assertRaises(PluginError):
            bot.plugins.load(Bad)
        self.assertNotIn("bad", bot.registry)
        self.assertEqual(len(bot.plugins), 0)

    def test_default_name_is_lowercased_class(self):
        class Echo(Plugin): pass
        self.assertEqual(Echo().name, "echo")

    def test_plugin_command_runs_through_bot(self):
        gw = FakeGateway()
        bot = Bot(gw)
        bot.plugins.load(Greeter)
        gw.script_message(A, CH, "!hi bob")
        bot.run()
        self.assertEqual(gw.sent_texts(), ["hello bob"])


PLUGIN_SRC = '''
from chatbot import Plugin
from chatbot.plugins import command

class Ping(Plugin):
    @command("ping")
    def ping(self, ctx):
        return "pong"
'''


class LoaderTests(unittest.TestCase):
    def test_load_directory_skips_private_and_collects_errors(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "ping.py").write_text(PLUGIN_SRC)
            (d / "_helper.py").write_text("raise SystemExit")
            (d / "broken.py").write_text("def (:\n")
            (d / "notes.txt").write_text("hi")
            self.assertEqual([p.name for p in discover(d)], ["broken.py", "ping.py"])
            bot = make_bot()
            loaded, errors = load_directory(bot.plugins, d)
            self.assertEqual([p.name for p in loaded], ["ping"])
            self.assertEqual(list(errors), ["broken.py"])
            self.assertIn("ping", bot.registry)

    def test_missing_directory(self):
        with self.assertRaises(PluginError):
            discover("/nonexistent/plugins/dir")


if __name__ == "__main__":
    unittest.main()
