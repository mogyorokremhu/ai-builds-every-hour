"""Tests for the ASCII map generator (task 18.2)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.mapgen import main, place_rooms, render

ROOT = Path(__file__).resolve().parent.parent / "worlds"

WORLD = """@world
title: Grid
start: a
@room a
name: Alpha
description: First.
exit.east: b
exit.south: c
exit.up: d
@room b
name: Beta
description: Second.
exit.west: a
@room c
name: Gamma
description: Third.
exit.north: a
@room d
name: Delta
description: Fourth.
exit.down: a
@room e
name: Lonely
description: Nobody links here.
"""


class MapgenTests(unittest.TestCase):
    def setUp(self):
        self.built = load_text(WORLD)

    def test_compass_placement(self):
        pos, _ = place_rooms(self.built)
        self.assertEqual(pos["a"], (0, 0, 0))
        self.assertEqual(pos["b"], (1, 0, 0))
        self.assertEqual(pos["c"], (0, 1, 0))

    def test_up_exit_changes_level(self):
        pos, _ = place_rooms(self.built)
        self.assertEqual(pos["d"], (0, 0, 1))

    def test_unlinked_room_noted(self):
        pos, notes = place_rooms(self.built)
        self.assertEqual(pos["e"][2], 99)
        self.assertTrue(any("lonely" in n or "e" in n for n in notes))

    def test_render_has_boxes_and_connectors(self):
        text = render(self.built)
        self.assertIn("[Alpha", text)
        self.assertIn("---", text)
        self.assertIn("|", text)
        self.assertIn("Ground level", text)
        self.assertIn("Level +1 (up)", text)

    def test_start_flag(self):
        line = next(l for l in render(self.built).splitlines() if "[Alpha" in l)
        self.assertIn("*", line)

    def test_ids_option(self):
        self.assertIn("[a ", render(self.built, ids=True))

    def test_overlap_is_moved_and_noted(self):
        text = WORLD.replace("exit.south: c", "exit.south: c\nexit.east: c").replace(
            "exit.west: a\n@room c", "exit.west: a\n@room c")
        built = load_text(text.replace("exit.up: d", "exit.northeast: d").replace("exit.down: a", "exit.southwest: a"))
        pos, _ = place_rooms(built)
        cells = [p for p in pos.values()]
        self.assertEqual(len(cells), len(set(cells)))

    def test_one_way_arrow(self):
        w = load_text(WORLD.replace("exit.west: a\n@room c", "@room c").replace(
            "@room c\nname: Gamma", "@room c\nname: Gamma"))
        self.assertIn(">", render(w))

    def test_width_option_and_truncation(self):
        text = render(self.built, width=8)
        self.assertTrue(all(len(l) < 40 for l in text.splitlines() if '[' in l))
        self.assertIn("[Alp *^]", text)

    def test_real_worlds_render(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main([str(ROOT / "cellar.adv")]), 0)
            self.assertEqual(main([str(ROOT / "library" / "main.adv"), "--hidden"]), 0)
        self.assertIn("Sunken Library", out.getvalue())

    def test_cli_errors(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main([]), 2)
            self.assertEqual(main(["x.adv", "--width", "abc"]), 2)
            with tempfile.TemporaryDirectory() as d:
                bad = Path(d) / "bad.adv"
                bad.write_text("@room\n")
                self.assertEqual(main([str(bad)]), 2)


if __name__ == "__main__":
    unittest.main()
