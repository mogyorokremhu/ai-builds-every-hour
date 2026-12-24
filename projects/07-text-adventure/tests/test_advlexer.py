import unittest
from pathlib import Path

from advent.advformat import LineKind
from advent.advlexer import group_sections, lex_errors, tokenize

SAMPLE = Path(__file__).resolve().parent.parent / "worlds" / "cellar.adv"


class LexerTests(unittest.TestCase):
    def test_skips_comments_and_blanks_with_line_numbers(self):
        toks = tokenize("# c\n\n@room a\nname: A\n")
        self.assertEqual([(t.kind, t.line) for t in toks],
                         [(LineKind.HEADER, 3), (LineKind.PROPERTY, 4)])

    def test_block_continuations(self):
        toks = tokenize("@room a\ndescription: |\n  one\n\n  two\nname: A\n")
        kinds = [t.kind for t in toks]
        self.assertEqual(kinds, [LineKind.HEADER, LineKind.PROPERTY, LineKind.CONTINUATION,
                                 LineKind.CONTINUATION, LineKind.CONTINUATION,
                                 LineKind.PROPERTY])
        self.assertEqual(toks[3].value, "")
        self.assertEqual(toks[4].value, "two")

    def test_invalid_reported_not_raised(self):
        toks = tokenize("@bogus x\nnonsense\n")
        self.assertEqual(lex_errors(toks)[0], (1, "unknown section '@bogus'"))
        self.assertEqual(len(lex_errors(toks)), 2)

    def test_stray_indentation_is_invalid(self):
        self.assertEqual(lex_errors(tokenize("@room a\n  oops\n")),
                         [(2, "unexpected indentation")])

    def test_group_sections(self):
        runs = group_sections(tokenize("@room a\nname: A\n@room b\nname: B\n"))
        self.assertEqual([r[0].value for r in runs], ["a", "b"])
        self.assertEqual(len(runs[0]), 2)

    def test_leading_run_before_first_header(self):
        runs = group_sections(tokenize("name: x\n@room a\n"))
        self.assertEqual(len(runs), 2)
        self.assertEqual(runs[0][0].kind, LineKind.PROPERTY)

    def test_include_starts_run(self):
        runs = group_sections(tokenize("@room a\n@include more.adv\n"))
        self.assertEqual(runs[1][0].kind, LineKind.INCLUDE)

    def test_sample_world_lexes_cleanly(self):
        toks = tokenize(SAMPLE.read_text(encoding="utf-8"))
        self.assertEqual(lex_errors(toks), [])
        headers = [t.value for t in toks if t.kind is LineKind.HEADER and t.key == "room"]
        self.assertEqual(headers, ["cellar", "hall", "tunnel", "garden"])
        self.assertEqual(len(group_sections(toks)), 9)


if __name__ == "__main__":
    unittest.main()
