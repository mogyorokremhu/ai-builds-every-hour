"""Tests for the scaffold generator (task 18.6)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advparser import load_text
from advent.scaffold import generate, main, slug


class ScaffoldTests(unittest.TestCase):
    def test_parses_for_many_sizes(self):
        for n in (3, 4, 6, 9, 14, 20):
            for seed in (0, 1, 7):
                built = load_text(generate("Test", n, seed))
                self.assertEqual(len(built.world.rooms), n, (n, seed))

    def test_all_rooms_reachable(self):
        built = load_text(generate("Test", 12, 3))
        rooms = built.world.rooms
        seen, todo = {built.start}, [built.start]
        while todo:
            for ex in rooms[todo.pop()].exits.values():
                if ex.target not in seen:
                    seen.add(ex.target)
                    todo.append(ex.target)
        self.assertEqual(seen, set(rooms))

    def test_deterministic(self):
        self.assertEqual(generate("A", 6, 5), generate("A", 6, 5))
        self.assertNotEqual(generate("A", 8, 1), generate("A", 8, 2))

    def test_todo_markers_and_author(self):
        text = generate("A", 5, 0, "Me")
        self.assertIn("TODO", text)
        self.assertIn("author: Me", text)

    def test_too_few_rooms(self):
        with self.assertRaises(ValueError):
            generate("A", 2)

    def test_slug(self):
        self.assertEqual(slug("My Big Quest!"), "my_big_quest")
        self.assertEqual(slug("1st"), "w1st")

    def test_cli_stdout_and_file(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(main(["Hi", "--rooms", "4"]), 0)
        self.assertIn("title: Hi", buf.getvalue())
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.adv"
            self.assertEqual(main(["Hi", "-o", str(p)]), 0)
            load_text(p.read_text(encoding="utf-8"))
        self.assertEqual(main(["Hi", "--rooms", "1"]), 2)


if __name__ == "__main__":
    unittest.main()
