import unittest

from tests.test_verbs import make_ctx
from advent import Item
from advent.verbs import registry
import advent.verbs_take  # noqa: F401


class TakeDropTests(unittest.TestCase):
    def test_take_and_drop(self):
        ctx = make_ctx()
        self.assertIn("Taken", registry.run_line(ctx, "get key"))
        self.assertTrue(ctx.player.carrying("key"))
        self.assertIn("already", registry.run_line(ctx, "take key"))
        self.assertIn("Dropped", registry.run_line(ctx, "drop key"))
        self.assertEqual(ctx.world.items_in("hall")[0].id, "key")

    def test_fixed_item(self):
        ctx = make_ctx()
        ctx.world.add_item(Item("statue", "stone statue", "Heavy.", portable=False), "hall")
        self.assertIn("fixed", registry.run_line(ctx, "take statue"))

    def test_take_all_drop_all(self):
        ctx = make_ctx()
        self.assertIn("Taken", registry.run_line(ctx, "take all"))
        self.assertEqual(sorted(ctx.player.inventory), ["key", "lamp"])
        registry.run_line(ctx, "drop everything")
        self.assertEqual(ctx.player.inventory, [])
        ctx.player.location = "lib"
        self.assertIn("nothing here", registry.run_line(ctx, "take all"))

    def test_drop_not_carried(self):
        self.assertIn("aren't carrying", registry.run_line(make_ctx(), "drop key"))

    def test_inventory(self):
        ctx = make_ctx()
        out = registry.run_line(ctx, "i")
        self.assertIn("lamp", out)
        self.assertIn("total weight", out)
        ctx.player.drop(ctx.world, "lamp")
        self.assertEqual(registry.run_line(ctx, "inventory"), "You are empty-handed.")


if __name__ == "__main__":
    unittest.main()
