import unittest

from advent.items import Item
from advent.model import Room
from advent.world import World


def make() -> World:
    w = World()
    w.add_room(Room("hall", "Hall", "A hall."))
    w.add_room(Room("cellar", "Cellar", "Dark."))
    w.add_item(Item("key", "brass key", "Small and tarnished.", aliases=("Key", "keyring")), "hall")
    w.add_item(Item("anvil", "iron anvil", "Heavy.", portable=False, weight=50), "cellar")
    return w


class ItemTests(unittest.TestCase):
    def test_matches_and_listing(self):
        k = Item("key", "brass key", "x", aliases=("Keyring",))
        self.assertTrue(k.matches("KEY"))
        self.assertTrue(k.matches("brass key"))
        self.assertTrue(k.matches("keyring"))
        self.assertFalse(k.matches("brass lamp"))
        self.assertEqual(k.listing(), "a brass key")
        self.assertEqual(Item("a", "apple", "x").listing(), "an apple")

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            Item("x", "x", "x", weight=-1)


class WorldTests(unittest.TestCase):
    def test_lookup_and_items_in(self):
        w = make()
        self.assertEqual(w.room("hall").name, "Hall")
        self.assertEqual([i.id for i in w.items_in("hall")], ["key"])
        self.assertIs(w.find_item_in("hall", "keyring"), w.item("key"))
        self.assertIsNone(w.find_item_in("hall", "anvil"))

    def test_duplicates_and_unknown(self):
        w = make()
        with self.assertRaises(ValueError):
            w.add_room(Room("hall", "x", "x"))
        with self.assertRaises(ValueError):
            w.add_item(Item("key", "k", "k"))
        with self.assertRaises(KeyError):
            w.add_item(Item("z", "z", "z"), "nowhere")
        with self.assertRaises(KeyError):
            w.room("nowhere")
        with self.assertRaises(KeyError):
            w.item("nothing")

    def test_move_item(self):
        w = make()
        w.move_item("key", "cellar")
        self.assertEqual({i.id for i in w.items_in("cellar")}, {"key", "anvil"})
        w.move_item("key", None)
        self.assertEqual(w.items_in("hall"), [])
        with self.assertRaises(KeyError):
            w.move_item("key", "nowhere")


if __name__ == "__main__":
    unittest.main()
