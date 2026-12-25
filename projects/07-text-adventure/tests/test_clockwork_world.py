"""Tests for the Clockwork Manor world files (task 16.2)."""
import re
import unittest
from pathlib import Path

from advent.adverrors import load_report, load_world_file

DIR = Path(__file__).resolve().parent.parent / "worlds" / "clockwork"


class ClockworkWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.built = load_world_file(DIR / "main.adv")

    def test_loads_without_issues(self) -> None:
        world, report = load_report(DIR / "main.adv")
        self.assertIsNotNone(world, report)

    def test_metadata(self) -> None:
        self.assertEqual(self.built.title, "Clockwork Manor")
        self.assertEqual(self.built.start, "gate")

    def test_room_ids_match_design(self) -> None:
        doc = (DIR / "DESIGN.md").read_text(encoding="utf-8")
        ids = set(re.findall(r"^\| (\w+) \| [^|]+ \| [^|]+ \|$", doc, re.M)) - {"id"}
        self.assertEqual(ids, set(self.built.world.rooms))

    def test_counts(self) -> None:
        self.assertEqual(len(self.built.world.items), 24)
        self.assertEqual(len(self.built.world.actors), 2)

    def test_exits_match_design_table(self) -> None:
        doc = (DIR / "DESIGN.md").read_text(encoding="utf-8")
        hidden = {"library": ("north",), "belfry": ("up",)}
        names = {"n": "north", "s": "south", "e": "east", "w": "west", "u": "up", "d": "down"}
        for m in re.finditer(r"^\| (\w+) \| [^|]+ \| ([^|]+) \|$", doc, re.M):
            rid = m.group(1)
            if rid == "id":
                continue
            want = {names[p.split(":")[0]]: p.split(":")[1] for p in m.group(2).split()}
            got = {d.value if hasattr(d, "value") else str(d): e.target
                   for d, e in self.built.world.rooms[rid].exits.items()}
            for hidden_dir in hidden.get(rid, ()):  # added by puzzles.py later
                want.pop(hidden_dir)
            self.assertEqual(got, want, rid)

    def test_puzzle_items_present(self) -> None:
        for iid in ("winding_key", "pin_cylinder", "match", "coal", "escapement",
                    "spring_steel", "mainspring", "pendulum_bob", "oil_can"):
            self.assertIn(iid, self.built.world.items)

    def test_pending_locations(self) -> None:
        self.assertEqual(self.built.pending_locations["winding_key"], "music_box")
        self.assertEqual(self.built.pending_locations["pendulum_bob"], "orrery_drawer")


if __name__ == "__main__":
    unittest.main()
