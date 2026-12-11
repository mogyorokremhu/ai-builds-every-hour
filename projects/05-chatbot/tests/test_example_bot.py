import os
import tempfile
import unittest

from examples.example_bot import build_bot, run_demo
from chatbot.config import BotConfig


class ExampleBotTests(unittest.TestCase):
    def test_demo_passes_and_reports_metrics(self):
        out = run_demo()
        self.assertNotIn("!!", out)
        self.assertIn("commands run: 5", out)
        self.assertIn("unknown: nonsense", out)

    def test_demo_is_deterministic_apart_from_dice(self):
        a = [ln for ln in run_demo().splitlines() if "rolled" not in ln]
        b = [ln for ln in run_demo().splitlines() if "rolled" not in ln]
        self.assertEqual(a, b)

    def test_config_prefix_and_owners_applied(self):
        bot, _, _ = build_bot(BotConfig(prefix="?", owner_ids=(7,)))
        self.assertEqual(bot.owner_ids, {7})
        self.assertIn("economy", bot.plugins)

    def test_sqlite_file_persists_balances(self):
        from chatbot import Channel, Message, User
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "bot.db")
            u, ch = User(1, "alice"), Channel(10, "general", guild_id=5)
            bot, _, store = build_bot(BotConfig(store_path=path))
            bot.handle_message(Message(1, u, ch, "!daily"))
            store.close()
            bot2, _, store2 = build_bot(BotConfig(store_path=path))
            n = len(bot2.gateway.sent)
            bot2.handle_message(Message(2, u, ch, "!balance"))
            self.assertIn("points", bot2.gateway.sent[n].content)
            self.assertNotIn("**50**", bot2.gateway.sent[n].content)
            store2.close()
