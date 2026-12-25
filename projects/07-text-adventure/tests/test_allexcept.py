import unittest

from advent import allexcept
from advent.items import Item
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
from tests.test_verbs import make_ctx


class ParseTests(unittest.TestCase):
    def test_plain_all(self):
        self.assertEqual(allexcept.parse_all("all"), [])
        self.assertEqual(allexcept.parse_all("everything"), [])

    def test_except_words(self):
        self.assertEqual(allexcept.parse_all("all except lamp"), ["lamp"])
        self.assertEqual(allexcept.parse_all("everything but key and coin"), ["key", "coin"])
        self.assertEqual(allexcept.parse_all("all apart from key, coin"), ["key", "coin"])

    def test_not_all(self):
        self.assertIsNone(allexcept.parse_all("allspice"))
        self.assertIsNone(allexcept.parse_all("brass key"))


class VerbTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        w = self.ctx.world
        w.add_item(Item("coin", "gold coin", "A coin."), "hall")
        w.add_item(Item("pen", "red pen", "A pen."), "hall")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_take_all_except(self):
        self.run_("take all except coin")
        p = self.ctx.player
        self.assertTrue(p.carrying("key") and p.carrying("pen"))
        self.assertFalse(p.carrying("coin"))

    def test_take_all_but_multiple(self):
        out = self.run_("take all but the gold coin and pen")
        self.assertTrue(self.ctx.player.carrying("key"))
        self.assertFalse(self.ctx.player.carrying("pen"))
        self.assertNotIn("Ignoring", out)

    def test_take_everything_excluded(self):
        out = self.run_("take all except key, coin, pen")
        self.assertEqual(out, "There is nothing here you can take.")

    def test_unknown_exclusion_noted(self):
        out = self.run_("take all except dragon")
        self.assertIn("Ignoring: dragon", out)
        self.assertTrue(self.ctx.player.carrying("coin"))

    def test_drop_all_except(self):
        self.run_("take all")
        self.run_("drop all except lamp")
        p = self.ctx.player
        self.assertTrue(p.carrying("lamp"))
        self.assertFalse(p.carrying("key"))
        self.assertFalse(p.carrying("coin"))

    def test_drop_nothing_left(self):
        self.assertEqual(self.run_("drop everything but lamp"),
                         "You aren't carrying anything you can drop.")


if __name__ == "__main__":
    unittest.main()
