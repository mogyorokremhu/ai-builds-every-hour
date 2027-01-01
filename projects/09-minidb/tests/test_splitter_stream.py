import unittest
from minidb.splitter import split_statements, split_tokens
from minidb.stream import ParseError, TokenStream
from minidb.lexer import tokenize
from minidb.tokens import TokenType


class SplitterTests(unittest.TestCase):
    def test_two_statements(self):
        s = split_tokens("SELECT 1; SELECT 2;")
        self.assertEqual(len(s), 2)
        self.assertEqual(s[1][-1].type, TokenType.EOF)

    def test_semicolon_in_string_and_comment(self):
        s = split_tokens("SELECT 'a;b'; -- x;y\nSELECT 2 /* ; */")
        self.assertEqual(len(s), 2)

    def test_empty_statements_dropped(self):
        self.assertEqual(len(split_tokens(";; SELECT 1 ;;")), 1)
        self.assertEqual(split_tokens("  -- nothing\n"), [])

    def test_no_trailing_semicolon(self):
        self.assertEqual(len(split_tokens("SELECT 1")), 1)

    def test_source_text(self):
        src = "SELECT 'a;b' FROM t;\nDELETE FROM t\n WHERE x = 1;"
        self.assertEqual(split_statements(src), ["SELECT 'a;b' FROM t", "DELETE FROM t\n WHERE x = 1"])


class StreamTests(unittest.TestCase):
    def mk(self, s):
        return TokenStream(tokenize(s))

    def test_peek_next(self):
        ts = self.mk("SELECT a")
        self.assertEqual(ts.peek().value, "SELECT")
        self.assertEqual(ts.peek(1).value, "a")
        ts.next(); ts.next()
        self.assertTrue(ts.at_end())
        self.assertTrue(ts.next().type is TokenType.EOF)

    def test_match_and_expect(self):
        ts = self.mk("SELECT a , b")
        self.assertIsNotNone(ts.match_kw("SELECT"))
        self.assertIsNone(ts.match_kw("FROM"))
        self.assertEqual(ts.expect_ident().value, "a")
        ts.expect_punct(",")

    def test_errors(self):
        ts = self.mk("SELECT")
        ts.next()
        with self.assertRaises(ParseError) as cm:
            ts.expect_kw("FROM")
        self.assertIn("end of input", str(cm.exception))

    def test_mark_reset(self):
        ts = self.mk("a b c")
        m = ts.mark(); ts.next(); ts.next(); ts.reset(m)
        self.assertEqual(ts.peek().value, "a")


if __name__ == "__main__":
    unittest.main()
