import tempfile
import unittest
from pathlib import Path

from advent.advinclude import build_file, load_file

SPLIT = Path(__file__).resolve().parent.parent / "worlds" / "split" / "main.adv"


def write(root: Path, name: str, text: str) -> Path:
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


class IncludeTests(unittest.TestCase):
    def test_split_sample_merges(self):
        spec = load_file(SPLIT)
        self.assertEqual(spec.issues, [])
        self.assertEqual([r.id for r in spec.rooms], ["cellar", "hall"])
        self.assertEqual([i.id for i in spec.items], ["lamp"])
        self.assertEqual(spec.world.props["title"], "Split Cellar")

    def test_build_file(self):
        built = build_file(SPLIT)
        self.assertEqual(built.start, "cellar")
        self.assertIn("hall", built.world.rooms)

    def test_cycle_detected(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "a.adv", "@include b.adv\n@room x\nname: X\n")
            write(root, "b.adv", "@include a.adv\n@room y\nname: Y\n")
            spec = load_file(root / "a.adv")
            msgs = [i.message for i in spec.issues]
            self.assertTrue(any("include cycle" in m for m in msgs))
            self.assertEqual({r.id for r in spec.rooms}, {"x", "y"})

    def test_self_include(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(Path(d), "a.adv", "@include a.adv\n")
            self.assertIn("include cycle", load_file(p).issues[0].message)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = write(Path(d), "a.adv", "@include nope.adv\n")
            self.assertIn("file not found", load_file(p).issues[0].message)

    def test_relative_to_including_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "main.adv", "@include sub/one.adv\n")
            write(root, "sub/one.adv", "@include two.adv\n")
            write(root, "sub/two.adv", "@room r\nname: R\n")
            self.assertEqual([r.id for r in load_file(root / "main.adv").rooms], ["r"])

    def test_duplicate_id_across_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "main.adv", "@include o.adv\n@room r\nname: R\n")
            write(root, "o.adv", "@room r\nname: Other\n")
            spec = load_file(root / "main.adv")
            self.assertTrue(any("duplicate id 'r'" in i.message for i in spec.issues))

    def test_issue_source_names_file(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "main.adv", "@include bad.adv\n")
            write(root, "bad.adv", "@room r\nbogus: 1\n")
            issue = load_file(root / "main.adv").issues[0]
            self.assertEqual((issue.source, issue.line), ("bad.adv", 2))
            with self.assertRaises(ValueError) as cm:
                build_file(root / "main.adv")
            self.assertIn("bad.adv:2", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
