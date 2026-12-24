import unittest

from advent.scriptexpr import ParseError
from advent.scriptstmt import End, If, Inc, Move, Say, Set, dump, parse_statements


class StmtTests(unittest.TestCase):
    def test_simple_statements(self):
        got = parse_statements('say "hi"\nset x = 1 + 2\ninc x\ndec y\nmove lamp to cellar\nend win\n')
        self.assertEqual([type(s) for s in got], [Say, Set, Inc, Inc, Move, End])
        self.assertEqual(got[3].delta, -1)
        self.assertEqual(got[4], Move("lamp", "cellar"))

    def test_if_else(self):
        src = 'if flag a and not has lamp:\n    say "x"\n    inc n\nelse:\n    say "y"\n'
        (s,) = parse_statements(src)
        self.assertIsInstance(s, If)
        self.assertEqual(len(s.then), 2)
        self.assertEqual(len(s.orelse), 1)

    def test_nested_if(self):
        src = 'if a:\n    if b:\n        say "deep"\n    end lose\nset z = 0\n'
        got = parse_statements(src)
        self.assertEqual(len(got), 2)
        self.assertIsInstance(got[0].then[0], If)
        self.assertIsInstance(got[0].then[1], End)

    def test_dump(self):
        out = dump(parse_statements('if a:\n    say "x"\nelse:\n    inc n\n'))
        self.assertEqual(out, "if a\n  say 'x'\nelse\n  inc n")

    def test_errors(self):
        for bad in ("set x 1", "move a cellar", "end maybe", "inc 3", "say", "if a\n    say 1",
                    "if a:\nsay 1", "else:\n    say 1", "say 1 2"):
            with self.assertRaises(ParseError, msg=bad):
                parse_statements(bad)

    def test_error_position(self):
        with self.assertRaises(ParseError) as cm:
            parse_statements("say 1\nset x 5")
        self.assertEqual(cm.exception.line, 2)


if __name__ == "__main__":
    unittest.main()
