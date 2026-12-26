"""Tests for the world linter (task 18.1)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.lint import lint_world, main, summary

ROOT = Path(__file__).resolve().parent.parent / "worlds"

BASE = """@world
title: T
start: a
@room a
name: Alpha
description: First.
exit.east: b
@room b
name: Beta
description: Second.
exit.west: a
"""


def codes(text: str) -> set[str]:
    return {f.code for f in lint_world(load_text(text))}


class LintTests(unittest.TestCase):
    def test_clean_world(self) -> None:
        self.assertEqual(lint_world(load_text(BASE)), [])

    def test_unreachable_room(self) -> None:
        self.assertIn("unreachable", codes(BASE + "@room c\nname: Gamma\ndescription: Far.\n"))

    def test_one_way_and_dead_end(self) -> None:
        text = BASE.replace("exit.west: a\n", "")
        self.assertEqual(codes(text), {"one-way", "dead-end"})

    def test_empty_description(self) -> None:
        self.assertIn("empty-room-desc", codes(BASE.replace("description: Second.\n", "")))

    def test_duplicate_room_name(self) -> None:
        self.assertIn("dup-room-name", codes(BASE.replace("name: Beta", "name: Alpha")))

    def test_duplicate_noun(self) -> None:
        items = ("@item k1\nname: brass key\ndescription: x\nlocation: a\n"
                 "@item k2\nname: iron key\ndescription: y\nlocation: a\n")
        self.assertIn("dup-noun", codes(BASE + items.replace("iron key", "brass key")))

    def test_item_without_location(self) -> None:
        self.assertIn("no-location", codes(BASE + "@item k\nname: key\ndescription: x\n"))

    def test_bad_door(self) -> None:
        self.assertIn("bad-door", codes(BASE.replace("exit.east: b", "exit.east: b | door=ghost")))

    def test_errors_sorted_first(self) -> None:
        text = BASE.replace("exit.east: b", "exit.east: b | door=ghost").replace("exit.west: a\n", "")
        sev = [f.severity for f in lint_world(load_text(text))]
        self.assertEqual(sev, sorted(sev, key=lambda s: s != "error"))

    def test_summary_text(self) -> None:
        self.assertEqual(summary([]), "0 errors, 0 warnings")

    def test_shipped_worlds_have_no_errors(self) -> None:
        for name in ("library", "clockwork", "lighthouse", "split"):
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = main([str(ROOT / name / "main.adv"), "--quiet"])
            self.assertEqual(rc, 0, f"{name}: {buf.getvalue()}")

    def test_cli_reports_parse_error(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.adv"
            p.write_text("@room x\nbogus line here\n", encoding="utf-8")
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = main([str(p)])
        self.assertEqual(rc, 2)

    def test_cli_strict_fails_on_warning(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "w.adv"
            p.write_text(BASE.replace("exit.west: a\n", ""), encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(p)]), 0)
                self.assertEqual(main([str(p), "--strict"]), 1)

    def test_cli_usage(self) -> None:
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([]), 2)


if __name__ == "__main__":
    unittest.main()
