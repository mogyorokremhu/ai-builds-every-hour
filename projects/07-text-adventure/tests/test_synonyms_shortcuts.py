import unittest

from advent.parser import parse
from advent.shortcuts import expand_shortcuts, parse_normalized
from advent.synonyms import canonical_verb, is_known_verb, synonyms_of


class SynonymTests(unittest.TestCase):
    def test_canonical(self):
        for w in ("get", "GRAB", "pick"):
            self.assertEqual(canonical_verb(w), "take")
        self.assertEqual(canonical_verb("x"), "examine")
        self.assertEqual(canonical_verb("xyzzy"), "xyzzy")

    def test_known(self):
        self.assertTrue(is_known_verb("take"))
        self.assertTrue(is_known_verb("grab"))
        self.assertFalse(is_known_verb("frobnicate"))

    def test_synonyms_of(self):
        self.assertIn("get", synonyms_of("take"))
        self.assertEqual(synonyms_of("nothing"), ())


class ShortcutTests(unittest.TestCase):
    def test_bare_direction(self):
        c = parse_normalized("n")
        self.assertEqual((c.verb, c.noun), ("go", "north"))
        self.assertEqual(parse_normalized("SW").noun, "southwest")

    def test_go_direction(self):
        for line in ("go north", "walk n", "head up"):
            c = parse_normalized(line)
            self.assertEqual(c.verb, "go")
        self.assertEqual(parse_normalized("head u").noun, "up")

    def test_non_direction_untouched(self):
        c = parse("go kitchen")
        self.assertEqual(expand_shortcuts(c), c)
        self.assertEqual(parse_normalized("grab lamp").verb, "take")

    def test_raw_preserved(self):
        self.assertEqual(parse_normalized("go  n").raw, "go  n")


if __name__ == "__main__":
    unittest.main()
