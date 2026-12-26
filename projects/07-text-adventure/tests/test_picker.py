"""Tests for the adventure picker (task 19.6)."""
import tempfile
import unittest
from pathlib import Path

from advent import picker

WORLD = "@world\ntitle: {t}\nauthor: Me\nstart: a\nintro: |\n  Hello {t}.\n\n@room a\nname: A\ndescription: x\n"


class PickerTests(unittest.TestCase):
    def make(self):
        d = Path(tempfile.mkdtemp())
        (d / "zeta.adv").write_text(WORLD.format(t="Zeta"))
        (d / "alpha").mkdir()
        (d / "alpha" / "main.adv").write_text(WORLD.format(t="Alpha"))
        (d / "notes.adv").write_text("# no world here\n")
        (d / "readme.txt").write_text("hi")
        return d

    def test_read_header(self):
        h = picker.read_header(WORLD.format(t="Q"))
        self.assertEqual((h["title"], h["author"], h["intro"]), ("Q", "Me", "Hello Q."))

    def test_discover_sorted_and_filtered(self):
        es = picker.discover([self.make()])
        self.assertEqual([e.title for e in es], ["Alpha", "Zeta"])

    def test_bundled_worlds(self):
        titles = [e.title for e in picker.discover([picker.DEFAULT_DIR])]
        self.assertIn("The Cellar Key", titles)
        self.assertGreaterEqual(len(titles), 5)

    def test_pick(self):
        es = picker.discover([self.make()])
        self.assertEqual(picker.pick(es, "2").title, "Zeta")
        self.assertEqual(picker.pick(es, "alp").title, "Alpha")
        self.assertIsNone(picker.pick(es, "9"))
        self.assertIsNone(picker.pick(es, "a"))  # ambiguous: Alpha and... only Alpha has 'a'? both do

    def test_menu_loop(self):
        es = picker.discover([self.make()])
        answers = iter(["zzz", "0", "1"])
        out: list[str] = []
        got = picker.run_menu(es, lambda _p: next(answers), out.append)
        self.assertEqual(got.title, "Alpha")
        self.assertEqual(sum("Not a valid" in o for o in out), 2)

    def test_quit_and_eof(self):
        es = picker.discover([self.make()])
        self.assertIsNone(picker.run_menu(es, lambda _p: "q", lambda _t: None))
        def eof(_p): raise EOFError
        self.assertIsNone(picker.run_menu(es, eof, lambda _t: None))

    def test_empty(self):
        out: list[str] = []
        self.assertIsNone(picker.run_menu([], lambda _p: "1", out.append))
        self.assertEqual(out, ["No adventures found."])

    def test_cli_list(self):
        self.assertEqual(picker.main(["--list", str(self.make())]), 0)

if __name__ == "__main__":
    unittest.main()
