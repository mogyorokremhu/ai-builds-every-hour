"""Tests for the Graphviz export (task 18.4)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.dotexport import main, to_dot

ROOT = Path(__file__).resolve().parent.parent / "worlds"

WORLD = """@world
title: Dot "Test"
start: a
@room a
name: Alpha
description: First.
exit.east: b
exit.up: c
@room b
name: Beta
description: Second.
exit.west: a
exit.south: c
@room c
name: Gamma
description: Third.
exit.down: a
"""


class DotTests(unittest.TestCase):
    def setUp(self):
        self.built = load_text(WORLD)

    def test_structure(self):
        dot = to_dot(self.built)
        self.assertTrue(dot.startswith("digraph world {"))
        self.assertTrue(dot.rstrip().endswith("}"))
        self.assertIn('"a" [label="Alpha"', dot)
        self.assertIn("fillcolor", dot)

    def test_title_quoted(self):
        self.assertIn('label="Dot \\"Test\\""', to_dot(self.built))

    def test_two_way_merged(self):
        dot = to_dot(self.built)
        self.assertEqual(dot.count('"a" -> "b"') + dot.count('"b" -> "a"'), 1)
        self.assertIn("dir=both", dot)

    def test_one_way_single_arrow(self):
        dot = to_dot(self.built)
        self.assertIn('"b" -> "c" [label="south"]', dot)

    def test_vertical_blue(self):
        self.assertIn("color=blue", to_dot(self.built))

    def test_ids_option(self):
        self.assertIn('label="a"', to_dot(self.built, ids=True))

    def test_bundled_worlds(self):
        for p in ROOT.glob("*.adv"):
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(main([str(p)]), 0)
            self.assertIn("digraph", out.getvalue())

    def test_output_file_and_usage(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "w.adv"
            src.write_text(WORLD, encoding="utf-8")
            dst = Path(d) / "w.dot"
            self.assertEqual(main([str(src), "-o", str(dst)]), 0)
            self.assertIn("digraph", dst.read_text(encoding="utf-8"))
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([]), 2)


if __name__ == "__main__":
    unittest.main()
