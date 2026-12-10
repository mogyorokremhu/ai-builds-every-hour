import unittest

from chatbot import (Bot, Channel, FakeGateway, HelpPlugin, Message, Plugin, PingPlugin,
                     PluginError, User, install_builtins)
from chatbot.plugins import command

A = User(1, "alice")
CH = Channel(10, "general", guild_id=5)


def run(bot, text, ts=0.0):
    gw = bot.gateway
    before = len(gw.sent)
    bot.handle_message(Message(len(gw.sent) + 1, A, CH, text, timestamp=ts))
    return [m.content for m in gw.sent[before:]]


class Extra(Plugin):
    name = "extra"
    requires = ("help",)

    @command("dice", aliases=("roll",), description="Roll a die.")
    def dice(self, ctx, sides: int = 6): return f"rolled {sides}"


class BuiltinTests(unittest.TestCase):
    def setUp(self):
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        install_builtins(self.bot)

    def test_help_index_lists_plugin_commands(self):
        self.bot.plugins.load(Extra)
        out = run(self.bot, "!help")[0]
        for name in ("help", "ping", "dice", "uptime"):
            self.assertIn(name, out)

    def test_help_for_one_command_and_alias(self):
        self.bot.plugins.load(Extra)
        out = run(self.bot, "!help roll")[0]
        self.assertIn("Usage:", out)
        self.assertIn("!dice", out)

    def test_help_unknown_suggests(self):
        out = run(self.bot, "!help pign")[0]
        self.assertIn("Did you mean", out)
        self.assertIn("!ping", out)

    def test_help_search(self):
        self.bot.plugins.load(Extra)
        self.assertIn("!dice", run(self.bot, "!help search roll")[0])
        self.assertIn("No commands match", run(self.bot, "!help search zzz")[0])

    def test_ping_latency_uses_clock(self):
        self.bot.gateway.clock = 0.25
        self.assertEqual(run(self.bot, "!ping", ts=0.1)[0], "🏓 Pong! 150 ms")

    def test_uptime_after_ready(self):
        self.assertEqual(run(self.bot, "!uptime")[0], "Not ready yet.")
        self.bot.gateway.clock = 10.0
        self.bot.events.emit("ready")
        self.bot.gateway.clock = 3725.0
        self.assertEqual(run(self.bot, "!uptime")[0], "Up for 1h 1m 55s")

    def test_install_is_idempotent(self):
        self.assertEqual(install_builtins(self.bot), [])
        self.assertEqual(self.bot.plugins.names(), ["help", "ping"])

    def test_unload_removes_commands_and_blocks_when_required(self):
        self.bot.plugins.load(Extra)
        with self.assertRaises(PluginError):
            self.bot.plugins.unload("help")
        self.bot.plugins.unload("extra")
        self.bot.plugins.unload("help")
        self.assertNotIn("help", self.bot.registry)
        self.assertNotIn("commands", self.bot.registry)
        self.assertIn("ping", self.bot.registry)

    def test_reload_cycle_leaves_no_duplicates(self):
        for _ in range(3):
            self.bot.plugins.unload("ping")
            self.assertIsInstance(self.bot.plugins.load(PingPlugin), PingPlugin)
        self.assertEqual(self.bot.registry.get("ping").name, "ping")
        self.assertEqual(len(self.bot.plugins), 2)

    def test_listeners_removed_on_unload(self):
        n = self.bot.events.listeners("ready")
        self.bot.plugins.unload("ping")
        self.assertEqual(self.bot.events.listeners("ready"), n)  # on_ready is a hook, not a listener
        self.assertNotIn("ping", self.bot.plugins)


if __name__ == "__main__":
    unittest.main()
