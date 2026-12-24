import unittest

from advent.scriptexpr import ParseError
from advent.scriptrules import parse_script, rules_for, dump_rules
from advent.scriptstmt import If, Say

SRC = '''# demo
on take lamp:
    say "You lift the lamp."
    if flag a:
        inc n

on tick:
    inc turns
on enter cellar:
    say "Damp."
'''


class RuleTests(unittest.TestCase):
    def test_parse_three_rules(self):
        rules = parse_script(SRC)
        self.assertEqual([(r.event, r.noun) for r in rules], [("take", "lamp"), ("tick", None), ("enter", "cellar")])
        self.assertIsInstance(rules[0].body[0], Say)
        self.assertIsInstance(rules[0].body[1], If)

    def test_matching(self):
        rules = parse_script(SRC)
        self.assertEqual(len(rules_for(rules, "tick", "anything")), 1)
        self.assertEqual(len(rules_for(rules, "take", "lamp")), 1)
        self.assertEqual(rules_for(rules, "take", "key"), [])

    def test_empty_script(self):
        self.assertEqual(parse_script("# nothing\n\n"), ())

    def test_unknown_event(self):
        with self.assertRaises(ParseError):
            parse_script('on dance floor:\n    say "x"\n')

    def test_missing_colon_and_body(self):
        with self.assertRaises(ParseError):
            parse_script('on take lamp\n    say "x"\n')
        with self.assertRaises(ParseError):
            parse_script('on take lamp:\nsay "x"\n')

    def test_dump(self):
        self.assertIn("on enter cellar", dump_rules(parse_script(SRC)))

    def test_rule_line(self):
        self.assertEqual(parse_script(SRC)[0].line, 2)


if __name__ == "__main__":
    unittest.main()
