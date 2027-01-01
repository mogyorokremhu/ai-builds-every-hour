import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from minidb.lexer import LexError, tokenize  # noqa: E402
from minidb.tokens import TokenType as T  # noqa: E402


def kinds(s):
    return [(t.type, t.value) for t in tokenize(s)][:-1]


class LexerTests(unittest.TestCase):
    def test_keywords_case_insensitive(self):
        self.assertEqual(kinds("select From"), [(T.KEYWORD, "SELECT"), (T.KEYWORD, "FROM")])

    def test_identifiers(self):
        self.assertEqual(kinds("foo _bar2"), [(T.IDENT, "foo"), (T.IDENT, "_bar2")])

    def test_numbers(self):
        self.assertEqual(kinds("1 2.5 .5 1e3 2.5E-2"),
                         [(T.INTEGER, "1"), (T.REAL, "2.5"), (T.REAL, ".5"), (T.REAL, "1e3"), (T.REAL, "2.5E-2")])

    def test_string(self):
        self.assertEqual(kinds("'hi there'"), [(T.STRING, "hi there")])

    def test_operators_longest_match(self):
        self.assertEqual([v for _, v in kinds("a<=b<>c||d")], ["a", "<=", "b", "<>", "c", "||", "d"])

    def test_punct(self):
        self.assertEqual([v for _, v in kinds("(a, b);")], ["(", "a", ",", "b", ")", ";"])

    def test_comments(self):
        self.assertEqual(kinds("a -- x\n/* y\nz */ b"), [(T.IDENT, "a"), (T.IDENT, "b")])

    def test_positions(self):
        t = tokenize("SELECT\n  x")
        self.assertEqual((t[1].line, t[1].col), (2, 3))

    def test_eof(self):
        self.assertEqual(tokenize("")[-1].type, T.EOF)

    def test_errors(self):
        with self.assertRaises(LexError):
            tokenize("'abc")
        with self.assertRaises(LexError):
            tokenize("/* x")
        with self.assertRaises(LexError):
            tokenize("a @ b")


if __name__ == "__main__":
    unittest.main()
