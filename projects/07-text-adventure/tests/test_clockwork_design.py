"""Checks that the Clockwork Manor design map is consistent."""
import re
import unittest
from pathlib import Path

DOC = Path(__file__).resolve().parent.parent / "worlds" / "clockwork" / "DESIGN.md"
OPP = {"n": "s", "s": "n", "e": "w", "w": "e", "u": "d", "d": "u"}


def load_rooms() -> dict[str, dict[str, str]]:
    rooms: dict[str, dict[str, str]] = {}
    for line in DOC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (\w+) \| [^|]+ \| ([^|]+) \|$", line)
        if m and m.group(1) != "id":
            rooms[m.group(1)] = dict(p.split(":") for p in m.group(2).split())
    return rooms


class ClockworkDesignTests(unittest.TestCase):
    def test_room_count(self) -> None:
        self.assertEqual(len(load_rooms()), 14)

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

    def test_all_rooms_reachable_from_gate(self) -> None:
        rooms = load_rooms()
        seen, todo = set(), ["gate"]
        while todo:
            r = todo.pop()
            if r not in seen:
                seen.add(r)
                todo.extend(rooms[r].values())
        self.assertEqual(seen, set(rooms))

    def test_three_endings_documented(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        for name in ("Heir of Time", "Caretaker", "Seized"):
            self.assertIn(name, text)

    def test_ending_scores_descend(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        scores = [int(s) for s in re.findall(r"\((?:best, )?(\d+)(?: points)?\)", text)]
        self.assertEqual(scores, sorted(scores, reverse=True))


if __name__ == "__main__":
    unittest.main()
