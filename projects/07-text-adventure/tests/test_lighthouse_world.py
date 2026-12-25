"""Tests for the Lighthouse Keeper world files (task 15.2)."""
import re
import unittest
from pathlib import Path

from advent.adverrors import load_report, load_world_file

DIR = Path(__file__).resolve().parent.parent / "worlds" / "lighthouse"
OPP = {"north": "south", "south": "north", "east": "west", "west": "east", "up": "down", "down": "up"}


class LighthouseWorldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.built = load_world_file(DIR / "main.adv")

    def test_loads_without_issues(self) -> None:
        world, report = load_report(DIR / "main.adv")
        self.assertIsNotNone(world, report)

    def test_metadata(self) -> None:
        self.assertEqual(self.built.title, "The Lighthouse Keeper")
        self.assertEqual(self.built.start, "shingle")

    def test_room_ids_match_design(self) -> None:
        doc = (DIR / "DESIGN.md").read_text(encoding="utf-8")
        ids = set(re.findall(r"^\| (\w+) \| [^|]+ \| [^|]+ \|$", doc, re.M)) - {"id"}
        self.assertEqual(ids, set(self.built.world.rooms))

    def test_counts(self) -> None:
        self.assertGreaterEqual(len(self.built.world.items), 22)
        self.assertEqual(len(self.built.world.actors), 2)

    def test_exits_symmetric(self) -> None:
        secret = {"sea_cave", "roof_gallery"}  # reached by hidden exits added in puzzles.py
        for rid, room in self.built.world.rooms.items():
            if rid in secret:
                continue
            for ex in room.exits.values():
                back = self.built.world.rooms[ex.target].exits
                self.assertTrue(any(e.target == rid for e in back.values()), f"{rid}->{ex.target}")

    def test_key_puzzle_items_present(self) -> None:
        for iid in ("rusty_key", "crowbar", "wick", "oil_can", "crank", "hand_lantern", "oilskin"):
            self.assertIn(iid, self.built.world.items)

    def test_oil_store_dark_and_pending_locations(self) -> None:
        self.assertEqual(self.built.pending_locations["rusty_key"], "driftwood")
        self.assertEqual(self.built.pending_locations["crank"], "drawer")


if __name__ == "__main__":
    unittest.main()
