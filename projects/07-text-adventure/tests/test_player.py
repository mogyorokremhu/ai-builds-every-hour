import unittest

from advent.items import Item
from advent.model import Direction, Room, connect
from advent.player import Player
from advent.textwrap_utils import banner, bullet_list, sentence_list, wrap
from advent.world import World


def make():
    w = World()
    a, b = Room("a", "A", "x"), Room("b", "B", "y")
    connect(a, Direction.NORTH, b)
    w.add_room(a); w.add_room(b)
    w.add_item(Item("lamp", "brass lamp", "A lamp.", weight=3), "a")
    w.add_item(Item("rock", "boulder", "Huge.", portable=False), "a")
    return w, Player("a")


class PlayerTests(unittest.TestCase):
    def test_pick_up_and_drop(self):
        w, p = make()
        p.pick_up(w, "lamp")
        self.assertTrue(p.carrying("lamp"))
        self.assertEqual(p.carried_weight(w), 3)
        p.move_to("b"); p.drop(w, "lamp")
        self.assertEqual([i.id for i in w.items_in("b")], ["lamp"])
        self.assertEqual(p.moves, 1)

    def test_errors(self):
        w, p = make()
        with self.assertRaises(ValueError):
            p.pick_up(w, "rock")
        with self.assertRaises(ValueError):
            p.drop(w, "lamp")

    def test_rank(self):
        p = Player("a", max_score=100)
        self.assertEqual(p.rank(), "Wanderer")
        p.add_score(50); self.assertEqual(p.rank(), "Delver")
        p.add_score(50); self.assertEqual(p.rank(), "Master Adventurer")
        self.assertIn("Score: 100", p.status_line())


class WrapTests(unittest.TestCase):
    def test_wrap_paragraphs(self):
        out = wrap("word " * 30 + "\n\nsecond", 40)
        self.assertTrue(all(len(l) <= 40 for l in out.splitlines()))
        self.assertIn("\n\nsecond", out)

    def test_lists(self):
        self.assertEqual(sentence_list(["a", "b", "c"]), "a, b and c")
        self.assertEqual(sentence_list(["a"]), "a")
        b = bullet_list(["long " * 10], 20)
        self.assertTrue(b.splitlines()[1].startswith("  "))

    def test_banner(self):
        self.assertEqual(len(banner("Hi", 10).splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
