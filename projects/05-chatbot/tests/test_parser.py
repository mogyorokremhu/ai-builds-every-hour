import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from chatbot.parser import tokenize, parse_command, ParseError


class TokenizeTests(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(tokenize("a  b\tc"), ["a", "b", "c"])

    def test_quotes(self):
        self.assertEqual(tokenize('say "hello world" \'x y\''), ["say", "hello world", "x y"])

    def test_empty_quoted(self):
        self.assertEqual(tokenize('a "" b'), ["a", "", "b"])

    def test_escape(self):
        self.assertEqual(tokenize(r'a\ b "c\"d"'), ["a b", 'c"d'])

    def test_errors(self):
        with self.assertRaises(ParseError):
            tokenize('"open')
        with self.assertRaises(ParseError):
            tokenize("end\\")


class CommandTests(unittest.TestCase):
    def test_not_command(self):
        self.assertIsNone(parse_command("hello"))
        self.assertIsNone(parse_command("!"))

    def test_basic(self):
        c = parse_command('!Roll 2d6 --verbose --times=3 "a b"')
        self.assertEqual(c.name, "roll")
        self.assertEqual(c.args, ["2d6", "a b"])
        self.assertEqual(c.flags, {"verbose": True, "times": "3"})

    def test_double_dash(self):
        c = parse_command("?echo -- --not-a-flag", prefix="?")
        self.assertEqual(c.args, ["--not-a-flag"])
        self.assertEqual(c.flags, {})


if __name__ == "__main__":
    unittest.main()
