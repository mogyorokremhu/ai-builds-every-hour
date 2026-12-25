"""Checks that the Lighthouse Keeper design map is consistent."""
import re
import unittest
from pathlib import Path

DOC = Path(__file__).resolve().parent.parent / "worlds" / "lighthouse" / "DESIGN.md"
OPP = {"n": "s", "s": "n", "e": "w", "w": "e", "u": "d", "d": "u"}


def load_rooms() -> dict[str, dict[str, str]]:
    rooms: dict[str, dict[str, str]] = {}
    for line in DOC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (\w+) \| [^|]+ \| ([^|]+) \|$", line)
        if m and m.group(1) not in ("id",):
            rooms[m.group(1)] = dict(p.split(":") for p in m.group(2).split())
    return rooms


class DesignMapTests(unittest.TestCase):
    def test_room_count(self) -> None:
        self.assertEqual(len(load_rooms()), 12)

    def test_exits_target_known_rooms(self) -> None:
        rooms = load_rooms()
        for rid, exits in rooms.items():
            for d, target in exits.items():
                self.assertIn(target, rooms, f"{rid}.{d}")

    def test_exits_are_reversible(self) -> None:
        rooms = load_rooms()
        for rid, exits in rooms.items():
            for d, target in exits.items():
                self.assertEqual(rooms[target].get(OPP[d]), rid, f"{rid} {d}->{target}")

    def test_all_rooms_reachable(self) -> None:
        rooms = load_rooms()
        seen, todo = set(), ["shingle"]
        while todo:
            r = todo.pop()
            if r not in seen:
                seen.add(r)
                todo.extend(rooms[r].values())
        self.assertEqual(seen, set(rooms))


if __name__ == "__main__":
    unittest.main()
