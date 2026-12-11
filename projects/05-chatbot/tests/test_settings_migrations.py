import unittest

from chatbot.migrations import VERSION_KEY, MigrationError, Migrator, migrator
from chatbot.settings import GuildSettings, SettingError
from chatbot.store import MemoryStore


class SettingsTests(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.g = GuildSettings(self.store, 7)

    def test_defaults(self):
        self.assertEqual(self.g.get("prefix"), "!")
        self.assertFalse(self.g.get("welcome_enabled"))
        self.assertIsNone(self.g.get("welcome_channel"))

    def test_set_and_coerce(self):
        self.assertTrue(self.g.set("welcome_enabled", "on"))
        self.assertEqual(self.g.set("welcome_channel", "<#123>"), 123)
        self.assertEqual(self.g.set("language", "HU"), "hu")
        self.assertEqual(self.g.overrides()["language"], "hu")

    def test_invalid(self):
        with self.assertRaises(SettingError):
            self.g.set("prefix", "toolongprefix")
        with self.assertRaises(SettingError):
            self.g.set("welcome_enabled", "maybe")
        with self.assertRaises(SettingError):
            self.g.get("nope")
        with self.assertRaises(SettingError):
            self.g.set("language", "english")

    def test_default_clears_key(self):
        self.g.set("prefix", "?")
        self.assertEqual(len(self.store.keys("guild:7:")), 1)
        self.g.set("prefix", "!")
        self.assertEqual(self.store.keys("guild:7:"), [])

    def test_guilds_isolated_and_clear(self):
        self.g.set("prefix", "?")
        other = GuildSettings(self.store, 8)
        other.set("prefix", "$")
        self.assertEqual(self.g.get("prefix"), "?")
        self.assertEqual(self.g.clear(), 1)
        self.assertEqual(other.get("prefix"), "$")
        self.assertFalse(self.g.reset("prefix"))


class MigrationTests(unittest.TestCase):
    def test_runs_in_order_and_is_idempotent(self):
        s = MemoryStore()
        s.set("prefix:5", "?")
        s.set("guild:5:settings:welcome", "on")
        self.assertEqual(len(migrator.run(s)), 2)
        self.assertEqual(s.get(VERSION_KEY), 2)
        self.assertEqual(GuildSettings(s, 5).get("prefix"), "?")
        self.assertTrue(GuildSettings(s, 5).get("welcome_enabled"))
        self.assertEqual(migrator.run(s), [])
        self.assertFalse(s.has("prefix:5"))

    def test_resume_after_partial(self):
        s = MemoryStore()
        s.set(VERSION_KEY, 1)
        s.set("guild:1:settings:welcome", "off")
        self.assertEqual(migrator.pending(s), [2])
        migrator.run(s)
        self.assertFalse(s.get("guild:1:settings:welcome_enabled"))

    def test_too_new_and_gaps(self):
        s = MemoryStore()
        s.set(VERSION_KEY, 99)
        with self.assertRaises(MigrationError):
            migrator.run(s)
        m = Migrator()
        m.register(2, "x")(lambda st: None)
        with self.assertRaises(MigrationError):
            m.run(MemoryStore())
        with self.assertRaises(MigrationError):
            m.register(2, "dup")


if __name__ == "__main__":
    unittest.main()
