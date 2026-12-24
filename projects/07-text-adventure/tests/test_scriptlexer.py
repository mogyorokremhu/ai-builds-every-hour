import unittest

from advent.scriptlexer import LexError, tokenize


def kinds(src):
    return [t.kind for t in tokenize(src)]


class LexerTests(unittest.TestCase):
    def test_simple_statement(self):
        t = tokenize('set x = 3 + 4')
        self.assertEqual([x.kind for x in t], ["KW", "IDENT", "OP", "NUM", "OP", "NUM", "NEWLINE", "EOF"])
        self.assertEqual(t[3].value, 3)

    def test_two_char_ops(self):
        vals = [t.value for t in tokenize("a <= b != c") if t.kind == "OP"]
        self.assertEqual(vals, ["<=", "!="])

    def test_string_escapes(self):
        t = tokenize(r'say "a\"b\n#x"')
        self.assertEqual(t[1].value, 'a"b\n#x')

    def test_comment_and_blank(self):
        self.assertEqual(kinds("# hi\n\nend win # done"), ["KW", "KW", "NEWLINE", "EOF"])

    def test_indent_dedent(self):
        src = "on take lamp:\n    say \"x\"\n    if true:\n        end win\nend lose"
        k = kinds(src)
        self.assertEqual(k.count("INDENT"), 2)
        self.assertEqual(k.count("DEDENT"), 2)

    def test_eof_closes_blocks(self):
        self.assertEqual(kinds("if true:\n    end win")[-3:], ["NEWLINE", "DEDENT", "EOF"])

    def test_errors(self):
        for bad in ['say "oops', "set x = $", "if a:\n  end win", "if a:\n        end win", 'say "\\q"', "if a:\n\tend win"]:
            with self.assertRaises(LexError, msg=bad):
                tokenize(bad)

    def test_positions(self):
        t = tokenize("if a:\n    end win")
        end = [x for x in t if x.value == "end"][0]
        self.assertEqual((end.line, end.col), (2, 5))


if __name__ == "__main__":
    unittest.main()
