import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from chatbot.registry import CommandRegistry, RegistryError
from chatbot.converters import (to_int, to_bool, to_user_id, to_duration, convert,
                                ConversionError)
from chatbot.parser import ParseError


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.reg = CommandRegistry()

        @self.reg.command("ping", aliases=["p"])
        def ping():
            """Reply with pong."""
            return "pong"

        @self.reg.command(hidden=True)
        def secret(a, b=1):
            return a

        self.ping, self.secret = ping, secret

    def test_lookup_alias_case(self):
        self.assertIs(self.reg.get("PING"), self.ping)
        self.assertIs(self.reg.get("p"), self.ping)
        self.assertIn("secret", self.reg)

    def test_metadata(self):
        self.assertEqual(self.ping.description, "Reply with pong.")
        self.assertEqual([p.name for p in self.secret.params], ["a", "b"])
        self.assertEqual(self.ping(), "pong")

    def test_hidden_listing(self):
        self.assertEqual([c.name for c in self.reg.commands()], ["ping"])
        self.assertEqual(len(self.reg.commands(include_hidden=True)), 2)

    def test_duplicates(self):
        with self.assertRaises(RegistryError):
            self.reg.command("x", aliases=["p"])(lambda: None)
        self.assertNotIn("x", self.reg)

    def test_remove(self):
        self.reg.remove("ping")
        self.assertNotIn("p", self.reg)
        with self.assertRaises(RegistryError):
            self.reg.remove("ping")


class ConverterTests(unittest.TestCase):
    def test_int_bool(self):
        self.assertEqual(to_int("-5"), -5)
        self.assertTrue(to_bool("Yes"))
        self.assertFalse(to_bool("off"))
        with self.assertRaises(ConversionError):
            to_int("x")
        with self.assertRaises(ParseError):
            to_bool("maybe")

    def test_user(self):
        self.assertEqual(to_user_id("<@123>"), 123)
        self.assertEqual(to_user_id("<@!9>"), 9)
        self.assertEqual(to_user_id("77"), 77)
        with self.assertRaises(ConversionError):
            to_user_id("<@abc>")

    def test_duration(self):
        self.assertEqual(to_duration("1h30m"), 5400)
        self.assertEqual(to_duration("2d"), 172800)
        self.assertEqual(to_duration("1w 1s"), 604801)
        self.assertEqual(to_duration("90"), 90)
        for bad in ("", "h", "5x", "1h xx"):
            with self.assertRaises(ConversionError):
                to_duration(bad)

    def test_convert(self):
        self.assertEqual(convert("4", int), 4)
        self.assertEqual(convert("1.5", float), 1.5)
        self.assertEqual(convert("hi", str), "hi")
        self.assertEqual(convert("hi", object), "hi")


if __name__ == "__main__":
    unittest.main()
