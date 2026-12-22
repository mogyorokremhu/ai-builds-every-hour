import unittest

from advent.model import Direction, Exit, Room, connect


class DirectionTests(unittest.TestCase):
    def test_parse_full_and_short(self):
        self.assertIs(Direction.parse("N"), Direction.NORTH)
        self.assertIs(Direction.parse(" Northwest "), Direction.NORTHWEST)
        self.assertIs(Direction.parse("u"), Direction.UP)
        self.assertIs(Direction.parse("sw"), Direction.SOUTHWEST)

    def test_parse_unknown(self):
        with self.assertRaises(ValueError):
            Direction.parse("sideways")
        self.assertFalse(Direction.is_direction("take"))

    def test_opposites_are_involutions(self):
        for d in Direction:
            self.assertIs(d.opposite.opposite, d)
            self.assertIsNot(d.opposite, d)

    def test_short_names_unique(self):
        shorts = [d.short for d in Direction]
        self.assertEqual(len(shorts), len(set(shorts)))


class RoomTests(unittest.TestCase):
    def test_exit_list_formats(self):
        r = Room("r", "R", "d")
        self.assertEqual(r.exit_list(), "none")
        r.add_exit(Direction.EAST, "x")
        self.assertEqual(r.exit_list(), "east")
        r.add_exit(Direction.NORTH, "y")
        r.add_exit(Direction.UP, "z")
        self.assertEqual(r.exit_list(), "north, east and up")

    def test_connect_is_two_way(self):
        a, b = Room("a", "A", "da"), Room("b", "B", "db")
        connect(a, Direction.WEST, b)
        self.assertEqual(a.exit_toward(Direction.WEST), Exit(Direction.WEST, "b"))
        self.assertEqual(b.exit_toward(Direction.EAST).target, "a")
        self.assertIsNone(a.exit_toward(Direction.EAST))

    def test_describe_brief(self):
        r = Room("r", "Hall", "Big.")
        r.add_exit(Direction.SOUTH, "s")
        self.assertEqual(r.describe(), "Hall\nBig.\nExits: south.")
        self.assertEqual(r.describe(brief=True), "Hall\nExits: south.")

    def test_exit_replaced(self):
        r = Room("r", "R", "d")
        r.add_exit(Direction.UP, "a")
        r.add_exit(Direction.UP, "b")
        self.assertEqual(r.exit_toward(Direction.UP).target, "b")


if __name__ == "__main__":
    unittest.main()
