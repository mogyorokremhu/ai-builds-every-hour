import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from minidb.errors import format_error  # noqa: E402
from minidb.lexer import LexError, tokenize  # noqa: E402
from minidb.tokens import TokenType as T  # noqa: E402


def kinds(s):
    return [(t.type, t.value) for t in tokenize(s)][:-1]


class QuoteTests(unittest.TestCase):
    def test_escaped_quote(self):
        self.assertEqual(kinds("'it''s'"), [(T.STRING, "it's")])

    def test_empty_string(self):
        self.assertEqual(kinds("''"), [(T.STRING, "")])

    def test_double_quoted_ident_is_not_keyword(self):
        self.assertEqual(kinds('"select" `from`'), [(T.IDENT, "select"), (T.IDENT, "from")])

    def test_ident_with_spaces_and_escape(self):
        self.assertEqual(kinds('"my ""col"""'), [(T.IDENT, 'my "col"')])

    def test_unterminated_and_empty(self):
        with self.assertRaises(LexError):
            tokenize('"abc')
        with self.assertRaises(LexError):
            tokenize('""')
        with self.assertRaises(LexError):
            tokenize("'abc''")

    def test_multiline_string_positions(self):
        toks = tokenize("'a\nb' x")
        self.assertEqual((toks[1].line, toks[1].col), (2, 4))


class ErrorFormatTests(unittest.TestCase):
    def test_caret(self):
        out = format_error("SELECT 1\nFROM @", "unexpected character '@'", 2, 6)
        self.assertEqual(out.split("\n")[-1], "  |      ^")
        self.assertIn("2 | FROM @", out)
        self.assertIn("1 | SELECT 1", out)

    def test_lex_error_pretty(self):
        src = "SELECT #"
        try:
            tokenize(src)
        except LexError as e:
            self.assertTrue(e.pretty(src).endswith("       ^"))
        else:
            self.fail("no error")

    def test_bad_line(self):
        self.assertIn("line 9", format_error("x", "boom", 9, 1))


if __name__ == "__main__":
    unittest.main()
