import unittest

from advent.parser import ParseError, parse
from advent.shortcuts import parse_normalized

# (line, verb, noun, prep, indirect)
TABLE = [
    ("take lamp", "take", "lamp", "", ""),
    ("TAKE THE LAMP!", "take", "lamp", "", ""),
    ("put the red key in the old box", "put", "red key", "in", "old box"),
    ("unlock door with brass key", "unlock", "door", "with", "brass key"),
    ("look", "look", "", "", ""),
    ("take all from sack", "take", "all", "from", "sack"),
    ('say "Hello There"', "say", "Hello There", "", ""),
    ("ask wizard about the orb", "ask", "wizard", "about", "orb"),
]
NORMALIZED = [
    ("get lamp", "take", "lamp"),
    ("grab the lamp", "take", "lamp"),
    ("n", "go", "north"),
    ("walk up", "go", "up"),
    ("x door", "examine", "door"),
    ("i", "inventory", ""),
]


class ParserTableTests(unittest.TestCase):
    def test_parse_table(self):
        for line, verb, noun, prep, ind in TABLE:
            with self.subTest(line=line):
                c = parse(line)
                self.assertEqual((c.verb, c.noun, c.prep, c.indirect), (verb, noun, prep, ind))

    def test_normalized_table(self):
        for line, verb, noun in NORMALIZED:
            with self.subTest(line=line):
                c = parse_normalized(line)
                self.assertEqual((c.verb, c.noun), (verb, noun))

    def test_empty_raises(self):
        for line in ("", "   ", "the"):
            with self.subTest(line=line):
                with self.assertRaises(ParseError):
                    parse(line)


if __name__ == "__main__":
    unittest.main()
