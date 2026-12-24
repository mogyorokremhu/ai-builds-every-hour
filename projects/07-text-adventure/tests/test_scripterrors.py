import unittest

from advent.scripterrors import check_script, format_error
from advent.scriptexpr import ParseError


class ErrorReportTests(unittest.TestCase):
    def test_ok_has_empty_report(self):
        rules, report = check_script('on tick:\n    inc turns\n')
        self.assertEqual(len(rules), 1)
        self.assertEqual(report, "")

    def test_unknown_event_shows_caret(self):
        rules, report = check_script('on frobnicate lamp:\n    say "x"\n', "demo.adv")
        self.assertEqual(rules, ())
        lines = report.splitlines()
        self.assertTrue(lines[0].startswith("demo.adv:1:"))
        self.assertIn("unknown event", lines[0])
        self.assertIn("on frobnicate lamp:", lines[1])
        self.assertEqual(lines[2].strip(), "^")

    def test_caret_column_aligns(self):
        err = ParseError("boom", 2, 5)
        out = format_error("a\n    bcd\n", err).splitlines()
        self.assertEqual(out[2].index("^"), out[1].index("b"))

    def test_lex_error_reported(self):
        _, report = check_script('on tick:\n    say "oops\n')
        self.assertIn("error:", report)
        self.assertIn("^", report)

    def test_line_out_of_range(self):
        self.assertEqual(format_error("x", ParseError("m", 9, 1)), "script:9:1: error: m")


if __name__ == "__main__":
    unittest.main()
