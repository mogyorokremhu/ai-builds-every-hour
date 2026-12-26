"""Sanity checks for the Sunken Library design doc map (task 17.1)."""
import re
import unittest
from collections import deque
from pathlib import Path

DOC = Path(__file__).resolve().parent.parent / "worlds" / "library" / "DESIGN.md"
OPPOSITE = {"n": "s", "s": "n", "e": "w", "w": "e", "u": "d", "d": "u"}


def parse_rooms() -> dict[str, dict[str, str]]:
    rooms: dict[str, dict[str, str]] = {}
    for line in DOC.read_text().splitlines():
        m = re.match(r"\|\s*(\w+)\s*\|\s*([^|]+?)\s*\|\s*((?:[nsewud]:\w+\s*)+)\|", line)
        if m:
            rooms[m.group(1)] = dict(p.split(":") for p in m.group(3).split())
    return rooms


class LibraryDesignTest(unittest.TestCase):
    def test_room_count(self) -> None:
        self.assertEqual(len(parse_rooms()), 14)

    def test_exits_are_reciprocal(self) -> None:
        rooms = parse_rooms()
        for rid, exits in rooms.items():
            for d, dest in exits.items():
                self.assertIn(dest, rooms, f"{rid} exits to unknown {dest}")
                self.assertEqual(rooms[dest].get(OPPOSITE[d]), rid, f"{rid}-{d}->{dest}")

    def test_all_rooms_reachable_from_shore(self) -> None:
        rooms = parse_rooms()
        seen, q = {"shore"}, deque(["shore"])
        while q:
            for dest in rooms[q.popleft()].values():
                if dest not in seen:
                    seen.add(dest)
                    q.append(dest)
        self.assertEqual(seen, set(rooms))

    def test_dark_rooms_exist(self) -> None:
        text = DOC.read_text()
        rooms = parse_rooms()
        m = re.search(r"Dark rooms: (.+?)\.", text)
        assert m
        for rid in re.findall(r"`(\w+)`", m.group(1)):
            self.assertIn(rid, rooms)


if __name__ == "__main__":
    unittest.main()
