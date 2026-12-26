"""Tests for output formatting and colour (task 19.5)."""
import io
import unittest
from contextlib import redirect_stdout

from advent import play
from advent.colour import Style, colour_enabled, paint, strip_ansi


class Tty(io.StringIO):
    def isatty(self):
        return True


class ColourTests(unittest.TestCase):
    def test_modes(self):
        self.assertTrue(colour_enabled("always"))
        self.assertFalse(colour_enabled("never", Tty()))
        with self.assertRaises(ValueError):
            colour_enabled("sometimes")

    def test_auto_rules(self):
        self.assertTrue(colour_enabled("auto", Tty(), {}))
        self.assertFalse(colour_enabled("auto", Tty(), {"NO_COLOR": "1"}))
        self.assertFalse(colour_enabled("auto", Tty(), {"TERM": "dumb"}))
        self.assertFalse(colour_enabled("auto", io.StringIO(), {}))
        self.assertFalse(colour_enabled("auto", None, {}))

    def test_plain_unchanged(self):
        t = "Damp Cellar\nExits: east.\n"
        self.assertEqual(Style().render(t), t)

    def test_title_and_exits(self):
        out = Style(colour=True).render("Damp Cellar\nWater drips.\nExits: east.")
        lines = out.split("\n")
        self.assertIn("\x1b[1m", lines[0])
        self.assertEqual(lines[1], "Water drips.")
        self.assertIn("\x1b[36m", lines[2])
        self.assertEqual(strip_ansi(out), "Damp Cellar\nWater drips.\nExits: east.")

    def test_dim_and_score(self):
        out = Style(colour=True).render("[Saved.]\n\nYou have scored 3 of 10 points.")
        self.assertIn("\x1b[2m", out)
        self.assertIn("\x1b[33m", out)

    def test_sentence_not_title(self):
        out = Style(colour=True).render("You can't go that way.")
        self.assertNotIn("\x1b", out)

    def test_wrap_keeps_indent(self):
        out = Style(width=20).render("  alpha beta gamma delta epsilon")
        for ln in out.split("\n"):
            self.assertLessEqual(len(ln), 20)
            self.assertTrue(ln.startswith("  "))

    def test_paint_empty(self):
        self.assertEqual(paint("", "bold"), "")

    def test_play_cli_never(self):
        import tempfile, os
        src = open(os.path.join(os.path.dirname(__file__), "..", "worlds", "cellar.adv"), encoding="utf-8").read()
        with tempfile.NamedTemporaryFile("w", suffix=".adv", delete=False, encoding="utf-8") as f:
            f.write(src)
        sys.stdin = io.StringIO("look\nquit\n")
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                rc = play.main([f.name, "--colour", "never", "--width", "40"])
        finally:
            sys.stdin = sys.__stdin__
            os.unlink(f.name)
        self.assertEqual(rc, 0)
        self.assertNotIn("\x1b", buf.getvalue())
        self.assertIn("Damp Cellar", buf.getvalue())
        self.assertTrue(all(len(l) <= 40 for l in buf.getvalue().split("\n") if "> " not in l))


import sys  # noqa: E402

if __name__ == "__main__":
    unittest.main()
