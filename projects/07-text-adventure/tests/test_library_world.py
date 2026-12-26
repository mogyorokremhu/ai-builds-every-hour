"""Tests for the Sunken Library world files (task 17.2)."""
import re
import unittest
from pathlib import Path

from advent.adverrors import load_report, load_world_file

DIR = Path(__file__).resolve().parent.parent / "worlds" / "library"
DARK = {"stacks_upper", "stacks_lower", "archive", "reading_pool", "sunken_vault"}


class LibraryWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.built = load_world_file(DIR / "main.adv")

    def test_loads_without_issues(self) -> None:
        world, report = load_report(DIR / "main.adv")
        self.assertIsNotNone(world, report)

    def test_metadata(self) -> None:
        self.assertEqual(self.built.title, "The Sunken Library")
        self.assertEqual(self.built.start, "shore")

    def test_counts(self) -> None:
        self.assertEqual(len(self.built.world.rooms), 14)
        self.assertEqual(len(self.built.world.items), 22)
        self.assertEqual(len(self.built.world.actors), 2)

    def test_room_ids_match_design(self) -> None:
        doc = (DIR / "DESIGN.md").read_text(encoding="utf-8")
        ids = set(re.findall(r"^\| (\w+) \| [^|]+ \| [^|]+ \|$", doc, re.M)) - {"id"}
        self.assertEqual(ids, set(self.built.world.rooms))

    def test_dark_rooms(self) -> None:
        text = (DIR / "rooms.adv").read_text(encoding="utf-8")
        blocks = re.split(r"^@room ", text, flags=re.M)[1:]
        dark = {b.split("\n", 1)[0] for b in blocks if "\ndark: yes" in b}
        self.assertEqual(dark, DARK)

    def test_exits_match_design_table(self) -> None:
        doc = (DIR / "DESIGN.md").read_text(encoding="utf-8")
        names = {"n": "north", "s": "south", "e": "east", "w": "west", "u": "up", "d": "down"}
        for m in re.finditer(r"^\| (\w+) \| [^|]+ \| ([^|]+) \|$", doc, re.M):
            rid = m.group(1)
            if rid == "id":
                continue
            want = {names[p.split(":")[0]]: p.split(":")[1] for p in m.group(2).split()}
            got = {d.value if hasattr(d, "value") else str(d): e.target
                   for d, e in self.built.world.rooms[rid].exits.items()}
            want.pop("south" if rid == "stacks_lower" else "", None)  # hidden until puzzled
            self.assertEqual(got, want, rid)

    def test_key_items(self) -> None:
        for iid in ("matchbook", "brass_tag", "lantern_wick", "oil_lantern", "codex",
                    "pool_key", "overdue_book", "lichen_jar"):
            self.assertIn(iid, self.built.world.items)


if __name__ == "__main__":
    unittest.main()
