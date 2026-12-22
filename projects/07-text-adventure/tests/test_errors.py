import unittest

from advent.errors import check_command, missing_noun_message, unknown_noun_message, unknown_verb_message
from advent.shortcuts import parse_normalized

HERE = ["brass key", "lamp", "wooden box"]

# (input, expected error substring or None)
PHRASES = [
    ("take lamp", None),
    ("get the brass key", None),
    ("grab key", None),
    ("n", None),
    ("go north", None),
    ("inventory", None),
    ("look", None),
    ("put key in box", None),
    ("take", "What do you want to take?"),
    ("drop", "What do you want to drop?"),
    ("go", "Which way"),
    ("talk", "Who do you want to talk to?"),
    ("xyzzy", "don't know the word"),
    ("frobnicate lamp", "don't know the word"),
    ("take sword", "can't see any sword"),
    ("examine red herring", "can't see any red herring"),
    ("put key in", "Put key where?"),
    ("unlock box with", "Unlock box with what?"),
    ("put key on box", None),
    ("examine wooden box", None),
]


class ErrorTests(unittest.TestCase):
    def test_phrase_table(self):
        for line, expected in PHRASES:
            with self.subTest(line=line):
                msg = check_command(parse_normalized(line), HERE)
                if expected is None:
                    self.assertIsNone(msg)
                else:
                    self.assertIn(expected, msg or "")

    def test_without_noun_list_skips_noun_check(self):
        self.assertIsNone(check_command(parse_normalized("take sword")))

    def test_message_helpers(self):
        self.assertIn("xyz", unknown_verb_message("xyz", 1))
        self.assertNotEqual(unknown_verb_message("a", 0), unknown_verb_message("a", 1))
        self.assertEqual(unknown_noun_message("orb"), "You can't see any orb here.")
        self.assertEqual(missing_noun_message("open"), "What do you want to open?")


if __name__ == "__main__":
    unittest.main()
