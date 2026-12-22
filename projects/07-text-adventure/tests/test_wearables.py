import unittest

from advent.verbs import registry
from advent.wearables import Wearable, worn_summary
import advent.verbs_take  # noqa: F401
import advent.wearables  # noqa: F401
from tests.test_verbs import make_ctx


def ctx_with_clothes():
    ctx = make_ctx()
    ctx.world.add_item(Wearable("cloak", "grey cloak", "Warm.", slot="back"), "hall")
    ctx.world.add_item(Wearable("cape", "red cape", "Showy.", slot="back"), "hall")
    return ctx


class WearTests(unittest.TestCase):
    def test_wear_from_room_and_remove(self):
        ctx = ctx_with_clothes()
        self.assertIn("put on the grey cloak", registry.run_line(ctx, "wear cloak"))
        self.assertTrue(ctx.player.carrying("cloak"))
        self.assertIn("wearing: grey cloak", worn_summary(ctx))
        self.assertIn("take off the grey cloak", registry.run_line(ctx, "remove cloak"))
        self.assertEqual(ctx.player.worn, [])

    def test_slot_conflict(self):
        ctx = ctx_with_clothes()
        registry.run_line(ctx, "wear cloak")
        self.assertIn("already wearing the grey cloak on your back", registry.run_line(ctx, "wear cape"))

    def test_not_wearable_and_not_worn(self):
        ctx = ctx_with_clothes()
        self.assertIn("can't wear", registry.run_line(ctx, "wear lamp"))
        self.assertIn("aren't wearing", registry.run_line(ctx, "remove cloak"))

    def test_drop_blocked_while_worn_and_inventory_tag(self):
        ctx = ctx_with_clothes()
        registry.run_line(ctx, "wear cloak")
        self.assertIn("take it off first", registry.run_line(ctx, "drop cloak"))
        self.assertIn("(worn)", registry.run_line(ctx, "inventory"))
        registry.run_line(ctx, "drop all")
        self.assertEqual(ctx.player.inventory, ["cloak"])

    def test_remove_all_and_bad_slot(self):
        ctx = ctx_with_clothes()
        registry.run_line(ctx, "wear cloak")
        self.assertIn("take off: grey cloak", registry.run_line(ctx, "remove all"))
        with self.assertRaises(ValueError):
            Wearable("x", "x", "x", slot="elbow")

if __name__ == "__main__":
    unittest.main()
