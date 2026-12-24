import unittest
from advent import script_spec as s


class SpecTests(unittest.TestCase):
    def test_identifiers(self):
        self.assertTrue(s.is_identifier("lamp_taken2"))
        self.assertTrue(s.is_identifier("_x"))
        self.assertFalse(s.is_identifier("if"))
        self.assertFalse(s.is_identifier("Lamp"))
        self.assertFalse(s.is_identifier("2x"))
        self.assertFalse(s.is_identifier(""))

    def test_precedence_order(self):
        self.assertLess(s.precedence("or"), s.precedence("and"))
        self.assertLess(s.precedence("and"), s.precedence("not", True))
        self.assertLess(s.precedence("not", True), s.precedence("=="))
        self.assertLess(s.precedence("=="), s.precedence("+"))
        self.assertLess(s.precedence("+"), s.precedence("*"))
        self.assertLess(s.precedence("*"), s.precedence("-", True))

    def test_builtins_are_keywords(self):
        for b in s.BUILTINS:
            self.assertIn(b, s.KEYWORDS)
        self.assertEqual(s.arity("random"), 1)

    def test_statements_known(self):
        for st in s.STATEMENTS:
            self.assertIn(st, s.KEYWORDS)

    def test_spec_doc_mentions_events(self):
        import pathlib
        text = (pathlib.Path(__file__).parent.parent / "SCRIPTING.md").read_text()
        for e in s.EVENTS:
            self.assertIn(e, text)


if __name__ == "__main__":
    unittest.main()
