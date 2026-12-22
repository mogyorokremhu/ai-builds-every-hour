import unittest

from tests.test_verbs import make_ctx
from advent import Item
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_containers  # noqa: F401
import advent.verbs_supporters  # noqa: F401
from advent.containers import Container
from advent.supporters import Supporter
from advent.weight import remaining_capacity, weight_refusal


class WeightTests(unittest.TestCase):
    def test_unlimited_by_default(self):
        ctx = make_ctx()
        self.assertIsNone(remaining_capacity(ctx))
        ctx.world.add_item(Item("anvil", "iron anvil", "Heavy.", weight=500), "hall")
        self.assertIn("Taken", registry.run_line(ctx, "take anvil"))

    def test_capacity_left(self):
        ctx = make_ctx()
        ctx.player.max_weight = 5
        self.assertEqual(remaining_capacity(ctx), 4)  # lamp weighs 1

    def test_too_heavy_alone(self):
        ctx = make_ctx()
        ctx.player.max_weight = 5
        ctx.world.add_item(Item("anvil", "iron anvil", "Heavy.", weight=9), "hall")
        self.assertIn("far too heavy", registry.run_line(ctx, "take anvil"))
        self.assertFalse(ctx.player.carrying("anvil"))

    def test_too_heavy_with_load(self):
        ctx = make_ctx()
        ctx.player.max_weight = 5
        ctx.world.add_item(Item("sack", "grain sack", "Full.", weight=5), "hall")
        out = registry.run_line(ctx, "take sack")
        self.assertIn("take 4 more", weight_refusal(ctx, ctx.world.item("sack")))
        self.assertIn("loaded down", out)
        registry.run_line(ctx, "drop lamp")
        self.assertIn("Taken", registry.run_line(ctx, "take sack"))

    def test_take_all_stops_at_limit(self):
        ctx = make_ctx()
        ctx.player.max_weight = 2
        ctx.world.add_item(Item("rock", "grey rock", "A rock.", weight=3), "hall")
        out = registry.run_line(ctx, "take all")
        self.assertIn("too heavy", out)
        self.assertTrue(ctx.player.carrying("key"))
        self.assertFalse(ctx.player.carrying("rock"))

    def test_take_from_container_and_supporter(self):
        ctx = make_ctx()
        ctx.player.max_weight = 2
        box = Container("chest", "oak chest", "A chest.", portable=False, capacity=20)
        ctx.world.add_item(box, "hall")
        shelf = Supporter("shelf", "wall shelf", "A shelf.", portable=False, capacity=20)
        ctx.world.add_item(shelf, "hall")
        ctx.world.add_item(Item("ingot", "gold ingot", "Shiny.", weight=5), None)
        ctx.world.add_item(Item("bar", "iron bar", "Dull.", weight=5), None)
        box.is_open = True
        box.add("ingot")
        shelf.add("bar")
        self.assertIn("too heavy", registry.run_line(ctx, "take ingot from chest"))
        self.assertIn("too heavy", registry.run_line(ctx, "take bar from shelf"))
        self.assertIn("ingot", box.contents)


if __name__ == "__main__":
    unittest.main()
