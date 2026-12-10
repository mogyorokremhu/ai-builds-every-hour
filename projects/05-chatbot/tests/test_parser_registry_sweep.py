"""Phase 1 sweep: edge cases across tokeniser, parser, registry and bind."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from chatbot import (tokenize, parse_command, ParseError, CommandRegistry, RegistryError, bind,
                     UnknownCommand, BadArgument)


class Sweep(unittest.TestCase):
    def test_tokenize_edges(self):
        self.assertEqual(tokenize(""), [])
        self.assertEqual(tokenize("   "), [])
        self.assertEqual(tokenize('a "b c" d'), ["a", "b c", "d"])
        self.assertEqual(tokenize('""'), [""])
        with self.assertRaises(ParseError):
            tokenize('oops "unterminated')

    def test_parse_prefix_rules(self):
        self.assertIsNone(parse_command("hello"))
        self.assertIsNone(parse_command("!"))
        self.assertIsNone(parse_command("!   "))
        self.assertEqual(parse_command("?Ping", "?").name, "ping")
        p = parse_command("!x --a --k=v -- --b c")
        self.assertEqual((p.flags, p.args), ({"a": True, "k": "v"}, ["--b", "c"]))

    def test_registry_rules(self):
        reg = CommandRegistry()

        @reg.command("add", aliases=["plus"])
        def add(a: int, b: int):
            return a + b
        self.assertIs(reg.get("plus"), reg.get("add"))
        with self.assertRaises(RegistryError):
            reg.command("plus")(lambda: None)
        reg.remove("add")
        self.assertNotIn("plus", reg)

    def test_bind_round_trip(self):
        reg = CommandRegistry()

        @reg.command("add")
        def add(a: int, b: int):
            return a + b
        cmd, args = bind(reg, parse_command("!add 2 40"))
        self.assertEqual(cmd(*args), 42)
        with self.assertRaises(UnknownCommand):
            bind(reg, parse_command("!sub 1 2"))
        with self.assertRaises(BadArgument):
            bind(reg, parse_command("!add x 2"))


if __name__ == "__main__":
    unittest.main()
