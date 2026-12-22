import unittest

from advent import Direction, Item, Room, World
from advent.model import connect
from advent.player import Player
from advent.verbs import Context, Registry, registry
import advent.verbs_look  # noqa: F401  (registers look/examine)


def make_ctx() -> Context:
    w = World()
    hall = w.add_room(Room("hall", "Hall", "A dusty hall."))
    lib = w.add_room(Room("lib", "Library", "Old books."))
    connect(hall, Direction.EAST, lib)
    hall.add_exit(Direction.EAST, "lib", "A doorway leads to the library.")
    w.add_item(Item("key", "brass key", "A small brass key.", aliases=("trinket",)), "hall")
    w.add_item(Item("lamp", "oil lamp", "A dented lamp."), None)
    p = Player("hall")
    p.inventory.append("lamp")
    return Context(w, p)


class RegistryTests(unittest.TestCase):
    def test_register_and_dispatch(self):
        r = Registry()
        r.register("ping")(lambda ctx, cmd: "pong")
        self.assertTrue(r.has("ping"))
        self.assertEqual(r.run_line(make_ctx(), "ping"), "pong")

    def test_duplicate_registration(self):
        r = Registry()
        r.register("a")(lambda c, m: "")
        with self.assertRaises(ValueError):
            r.register("a")(lambda c, m: "")

    def test_unknown_verb(self):
        self.assertIn("dance", registry.run_line(make_ctx(), "dance"))

    def test_known_but_unhandled_verb(self):
        r = Registry()
        self.assertIn("take", r.run_line(make_ctx(), "take key"))

    def test_empty_line(self):
        self.assertEqual(registry.run_line(make_ctx(), ""), "Say something!")


class LookTests(unittest.TestCase):
    def test_look_room(self):
        out = registry.run_line(make_ctx(), "look")
        self.assertIn("Hall", out)
        self.assertIn("a brass key", out)
        self.assertNotIn("oil lamp", out)  # carried, not loose

    def test_look_direction(self):
        self.assertIn("library", registry.run_line(make_ctx(), "look east"))
        self.assertIn("nothing special", registry.run_line(make_ctx(), "look north"))

    def test_examine_room_item_and_carried(self):
        ctx = make_ctx()
        self.assertEqual(registry.run_line(ctx, "x key"), "A small brass key.")
        self.assertEqual(registry.run_line(ctx, "examine the lamp"), "A dented lamp.")
        self.assertEqual(registry.run_line(ctx, "look at trinket"), "A small brass key.")

    def test_examine_missing(self):
        self.assertEqual(registry.run_line(make_ctx(), "examine sword"),
                         "You can't see any sword here.")

    def test_examine_needs_noun(self):
        self.assertEqual(registry.run_line(make_ctx(), "examine"), "What do you want to examine?")


if __name__ == "__main__":
    unittest.main()
