"""Cross-plugin checks: every content plugin loads together, unloads cleanly and is documented."""
import unittest

from chatbot import (Bot, Channel, FakeGateway, Message, User, Permission, install_builtins,
                     DicePollPlugin, ModerationPlugin, ReminderPlugin, TimerWheel, TriviaPlugin,
                     VirtualClock, WelcomePlugin)
from chatbot.economy import EconomyPlugin

A = User(1, "alice")
CH = Channel(10, "general", guild_id=5)
FACTORIES = [DicePollPlugin, EconomyPlugin, ModerationPlugin, TriviaPlugin, WelcomePlugin,
             lambda: ReminderPlugin(TimerWheel(VirtualClock()))]


def make_bot():
    bot = Bot(FakeGateway())
    bot.gateway.connect()
    install_builtins(bot)
    return bot


def say(bot, text, n=[0]):
    n[0] += 1
    before = len(bot.gateway.sent)
    bot.handle_message(Message(9000 + n[0], A, CH, text))
    return [m.content for m in bot.gateway.sent[before:]]


class AllPluginsTests(unittest.TestCase):
    def test_all_load_together_without_collisions(self):
        bot = make_bot()
        base = len(bot.registry)
        for f in FACTORIES:
            bot.plugins.load(f())
        self.assertGreater(len(bot.registry), base + 15)
        for f in FACTORIES:
            self.assertIn(f().name, bot.plugins)

    def test_unload_restores_registry_and_listeners(self):
        for f in FACTORIES:
            bot = make_bot()
            names = {c.name for c in bot.registry.commands(True)}
            p = bot.plugins.load(f())
            self.assertTrue(p.commands, f"{p.name} registers no commands")
            bot.plugins.unload(p.name)
            self.assertNotIn(p.name, bot.plugins)
            for c in p.commands or []:
                self.assertNotIn(c.name, bot.registry)
            self.assertEqual(names, {c.name for c in bot.registry.commands(True)})

    def test_reload_cycle_is_repeatable(self):
        bot = make_bot()
        for _ in range(3):
            for f in FACTORIES:
                bot.plugins.load(f())
            for f in FACTORIES:
                bot.plugins.unload(f().name)
        self.assertEqual(bot.plugins.names(), ["help", "ping"])

    def test_every_command_has_description(self):
        bot = make_bot()
        for f in FACTORIES:
            p = bot.plugins.load(f())
            for c in p.commands:
                self.assertTrue(c.description.strip(), f"{p.name}:{c.name} lacks a description")

    def test_help_lists_each_plugin_command(self):
        bot = make_bot()
        loaded = [bot.plugins.load(f()) for f in FACTORIES]
        out = " ".join(say(bot, "!help"))
        for p in loaded:
            visible = [c for c in p.commands if not c.hidden]
            self.assertTrue(visible, p.name)
            self.assertIn(visible[0].name, out)

    def test_plugins_have_metadata(self):
        for f in FACTORIES:
            p = f()
            self.assertTrue(p.name and p.version, f)
            self.assertEqual(p.name, p.name.lower())

    def test_plugin_names_unique(self):
        names = [f().name for f in FACTORIES]
        self.assertEqual(len(names), len(set(names)))


if __name__ == "__main__":
    unittest.main()
