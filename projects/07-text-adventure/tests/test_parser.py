import unittest

from advent.parser import Command, ParseError, parse


class ParserTests(unittest.TestCase):
    def test_verb_only(self):
        c = parse("look")
        self.assertEqual((c.verb, c.noun, c.prep, c.indirect), ("look", "", "", ""))

    def test_verb_noun_strips_articles(self):
        c = parse("Take the brass lamp.")
        self.assertEqual((c.verb, c.noun), ("take", "brass lamp"))
        self.assertTrue(c.has_noun)

    def test_indirect_object(self):
        c = parse("put the red key in the wooden box")
        self.assertEqual((c.verb, c.noun, c.prep, c.indirect), ("put", "red key", "in", "wooden box"))
        self.assertTrue(c.has_indirect)

    def test_unlock_with(self):
        c = parse("unlock door with iron key")
        self.assertEqual((c.noun, c.prep, c.indirect), ("door", "with", "iron key"))

    def test_look_at_drops_filler(self):
        self.assertEqual(parse("look at the lamp").noun, "lamp")

    def test_quoted_kept_verbatim(self):
        c = parse('say "Hello There" to troll')
        self.assertEqual((c.verb, c.noun), ("say", "Hello There troll"))

    def test_raw_preserved(self):
        self.assertEqual(parse("  go north ").raw, "go north")

    def test_empty_raises(self):
        for line in ("", "   ", "the", "please"):
            with self.assertRaises(ParseError):
                parse(line)

    def test_leading_preposition_word(self):
        c = parse("look in chest")
        self.assertEqual((c.verb, c.noun, c.prep, c.indirect), ("look", "", "in", "chest"))

    def test_command_is_frozen(self):
        with self.assertRaises(Exception):
            Command("x").verb = "y"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
