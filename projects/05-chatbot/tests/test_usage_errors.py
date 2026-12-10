import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from chatbot.registry import CommandRegistry
from chatbot.parser import parse_command, ParseError
from chatbot.usage import usage, command_help, help_index, bind, suggest
from chatbot.errors import (UnknownCommand, MissingArgument, TooManyArguments, BadArgument,
                            UserInputError)


class UsageTests(unittest.TestCase):
    def setUp(self):
        self.reg = CommandRegistry()

        @self.reg.command("roll", aliases=["r"])
        def roll(sides: int, times: int = 1):
            """Roll dice."""
            return sides * times

        @self.reg.command("say")
        def say(*words):
            """Repeat text."""

        @self.reg.command("ping")
        def ping():
            """Pong."""

    def test_usage_strings(self):
        self.assertEqual(usage(self.reg.get("roll")), "!roll <sides> [times=1]")
        self.assertEqual(usage(self.reg.get("say"), "?"), "?say [words...]")
        self.assertEqual(usage(self.reg.get("ping")), "!ping")

    def test_help_text(self):
        h = command_help(self.reg.get("roll"))
        self.assertIn("Roll dice.", h)
        self.assertIn("Aliases: !r", h)
        self.assertIn("sides: number", h)
        idx = help_index(self.reg)
        self.assertIn("!ping  Pong.", idx)
        self.assertEqual(help_index(CommandRegistry()), "No commands available.")

    def test_bind_converts_and_defaults(self):
        cmd, args = bind(self.reg, parse_command("!roll 6"))
        self.assertEqual(args, [6, 1])
        _, args = bind(self.reg, parse_command("!r 20 3"))
        self.assertEqual(args, [20, 3])
        _, args = bind(self.reg, parse_command("!say a b c"))
        self.assertEqual(args, ["a", "b", "c"])

    def test_errors(self):
        with self.assertRaises(MissingArgument) as c:
            bind(self.reg, parse_command("!roll"))
        self.assertIn("Usage: `!roll <sides> [times=1]`", c.exception.render())
        with self.assertRaises(TooManyArguments):
            bind(self.reg, parse_command("!ping x"))
        with self.assertRaises(BadArgument) as c:
            bind(self.reg, parse_command("!roll abc"))
        self.assertEqual(c.exception.param, "sides")
        with self.assertRaises(UnknownCommand) as c:
            bind(self.reg, parse_command("!rol 6"))
        self.assertEqual(c.exception.suggestions, ["roll"])
        self.assertIsInstance(c.exception, ParseError)
        self.assertIsInstance(c.exception, UserInputError)

    def test_suggest_none(self):
        self.assertEqual(suggest(self.reg, "zzzzzz"), [])


if __name__ == "__main__":
    unittest.main()
