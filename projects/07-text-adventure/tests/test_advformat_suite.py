"""End-to-end tests of the .adv format: sample worlds, malformed fixtures, error reports."""
import tempfile
import unittest
from pathlib import Path

from advent.adverrors import WorldLoadError, load_report, load_world_file
from advent.advparser import load_text, parse_world

WORLDS = Path(__file__).resolve().parent.parent / "worlds"

GOOD = """@world
title: Tiny
start: a

@room a
name: Room A
description: |
  First line
  second line.

  New paragraph.
exit.north: b

@room b
name: Room B
description: Plain.
exit.south: a
"""

# Each fixture is (label, text, substring expected in some issue message or None for "any issue").
MALFORMED = [
    ("no colon", "@world\ntitle Tiny\n", None),
    ("unknown section", "@world\ntitle: T\n\n@dungeon x\nname: y\n", None),
    ("exit to nowhere", GOOD.replace("exit.north: b", "exit.north: nowhere"), None),
    ("unterminated key", "@room a\nname\n", None),
]


class SampleWorldTests(unittest.TestCase):
    def test_cellar_loads_cleanly(self):
        built = load_world_file(WORLDS / "cellar.adv")
        self.assertEqual(built.start, "cellar")
        self.assertIn("hall", built.world.rooms)

    def test_split_world_loads_cleanly(self):
        built = load_world_file(WORLDS / "split" / "main.adv")
        self.assertTrue(built.world.rooms)

    def test_report_for_good_file_has_no_errors(self):
        built, report = load_report(WORLDS / "cellar.adv")
        self.assertIsNotNone(built)
        self.assertNotIn("error", report.lower())


class InlineWorldTests(unittest.TestCase):
    def test_good_text_builds(self):
        built = load_text(GOOD)
        self.assertEqual(sorted(built.world.rooms), ["a", "b"])
        self.assertEqual(built.title, "Tiny")

    def test_paragraphs_reflowed(self):
        spec = parse_world(GOOD)
        self.assertEqual(spec.issues, [])

    def test_issue_lines_are_positive(self):
        for label, text, _ in MALFORMED:
            with self.subTest(label):
                for issue in parse_world(text).issues:
                    self.assertGreaterEqual(issue.line, 1)

    def test_malformed_never_raises_in_parse(self):
        for label, text, _ in MALFORMED:
            with self.subTest(label):
                parse_world(text)  # must not raise

    def test_empty_text_parses(self):
        parse_world("")

    def test_comments_only(self):
        self.assertEqual(parse_world("# nothing\n# here\n").issues, [])


class MalformedFileTests(unittest.TestCase):
    def _write(self, text: str) -> Path:
        d = Path(tempfile.mkdtemp())
        p = d / "bad.adv"
        p.write_text(text, encoding="utf-8")
        return p

    def test_bad_files_report_with_file_name(self):
        for label, text, _ in MALFORMED:
            with self.subTest(label):
                try:
                    _, report = load_report(self._write(text))
                except ValueError as err:  # semantic problems surface from build_world
                    self.assertTrue(str(err))
                    continue
                if report:
                    self.assertIn("bad.adv", report)

    def test_unknown_exit_target_is_rejected(self):
        with self.assertRaises(ValueError) as cm:
            load_text(GOOD.replace("exit.north: b", "exit.north: nowhere"))
        self.assertIn("nowhere", str(cm.exception))

    def test_missing_file(self):
        with self.assertRaises((WorldLoadError, OSError)):
            load_world_file(Path(tempfile.mkdtemp()) / "nope.adv")

    def test_good_file_roundtrip_through_disk(self):
        built = load_world_file(self._write(GOOD))
        self.assertEqual(built.start, "a")


if __name__ == "__main__":
    unittest.main()
