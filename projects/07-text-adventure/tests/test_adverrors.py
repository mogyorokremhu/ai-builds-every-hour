import tempfile
import unittest
from pathlib import Path

from advent.adverrors import (WorldLoadError, excerpt, format_issue, format_issues, load_report,
                              load_world_file)
from advent.advparser import ParseIssue

SPLIT = Path(__file__).resolve().parent.parent / "worlds" / "split" / "main.adv"


class FormatTests(unittest.TestCase):
    def test_plain_issue(self):
        self.assertEqual(format_issue(ParseIssue(3, "bad"), "w.adv"), "w.adv:3: bad")

    def test_source_prefers_issue_source(self):
        self.assertEqual(format_issue(ParseIssue(3, "bad", "r.adv"), "w.adv"), "r.adv:3: bad")

    def test_excerpt_and_caret(self):
        text = format_issue(ParseIssue(2, "oops"), "w.adv", {"w.adv": ["@world", "  colour: red"]})
        rows = text.splitlines()
        self.assertEqual(rows[0], "w.adv:2: oops")
        self.assertEqual(rows[1], "  2 |   colour: red")
        self.assertTrue(rows[2].endswith("^"))

    def test_context_lines(self):
        rows = excerpt(["a", "b", "c", "d"], 2, 1)
        self.assertEqual(len(rows), 3)
        self.assertIn("| a", rows[0])

    def test_excerpt_out_of_range(self):
        self.assertEqual(excerpt(["a"], 5), [])
        self.assertEqual(format_issue(ParseIssue(9, "x"), "w", {"w": ["a"]}), "w:9: x")

    def test_count_line(self):
        self.assertTrue(format_issues([ParseIssue(1, "a"), ParseIssue(2, "b")]).endswith("2 problems found"))
        self.assertTrue(format_issues([ParseIssue(1, "a")]).endswith("1 problem found"))
        self.assertEqual(format_issues([]), "no problems found")


class LoadTests(unittest.TestCase):
    def test_good_world(self):
        world, report = load_report(SPLIT)
        self.assertIsNotNone(world)
        self.assertEqual(report, "")

    def test_bad_include_reports_line(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "main.adv"
            p.write_text("@world\ntitle: T\nstart: a\n@include nope.adv\n", encoding="utf-8")
            world, report = load_report(p)
            self.assertIsNone(world)
            self.assertIn("main.adv:4", report)
            self.assertIn("file not found", report)
            self.assertIn("@include nope.adv", report)

    def test_raises_with_report(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "m.adv"
            p.write_text("@include missing.adv\n", encoding="utf-8")
            with self.assertRaises(WorldLoadError) as cm:
                load_world_file(p)
            self.assertTrue(cm.exception.issues)
            self.assertIn("m.adv:1", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
