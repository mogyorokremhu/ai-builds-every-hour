import os
import tempfile
import unittest

from chatbot.config import BotConfig, ConfigError, build, from_env, load, parse_text


class ConfigTests(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(build({}), BotConfig())

    def test_coercion_from_strings(self):
        c = build({"owner_ids": "1, 2 3", "reply_unknown": "yes", "max_messages": "50",
                   "log_level": "debug"})
        self.assertEqual(c.owner_ids, (1, 2, 3))
        self.assertTrue(c.reply_unknown)
        self.assertEqual((c.max_messages, c.log_level), (50, "DEBUG"))

    def test_errors(self):
        for bad in ({"nope": 1}, {"log_level": "LOUD"}, {"max_messages": 0},
                    {"reply_unknown": "maybe"}, {"owner_ids": "a"}, {"max_messages": "x"}):
            with self.assertRaises(ConfigError):
                build(bad)

    def test_parse_formats(self):
        self.assertEqual(parse_text('{"prefix": "?"}'), {"prefix": "?"})
        self.assertEqual(parse_text("[bot]\nprefix = ?\n", "ini"), {"prefix": "?"})
        for text, fmt in (("[1]", "json"), ("{", "json"), ("x", "ini"), ("", "yaml")):
            with self.assertRaises(ConfigError):
                parse_text(text, fmt)

    def test_env(self):
        self.assertEqual(from_env({"CHATBOT_PREFIX": "$", "HOME": "/x"}), {"prefix": "$"})

    def test_precedence(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "bot.json")
            with open(p, "w") as fh:
                fh.write('{"prefix": "?", "plugin_dir": "a", "log_level": "ERROR"}')
            c = load(p, {"CHATBOT_PLUGIN_DIR": "b", "CHATBOT_LOG_LEVEL": "warning"},
                     {"log_level": "DEBUG"})
        self.assertEqual((c.prefix, c.plugin_dir, c.log_level), ("?", "b", "DEBUG"))

    def test_ini_file_and_missing(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "bot.ini")
            with open(p, "w") as fh:
                fh.write("[bot]\nprefix = %\nowner_ids = 7\n")
            self.assertEqual(load(p).owner_ids, (7,))
            with self.assertRaises(ConfigError):
                load(os.path.join(d, "none.json"))

    def test_to_dict_roundtrip(self):
        c = build({"owner_ids": "4,5", "prefix": "~"})
        self.assertEqual(build(c.to_dict()), c)


if __name__ == "__main__":
    unittest.main()
