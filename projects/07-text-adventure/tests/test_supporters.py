import unittest

from advent.supporters import Supporter
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_containers  # noqa: F401
from tests.test_verbs import make_ctx


def ctx_with_table(cap=1):
    ctx = make_ctx()
    ctx.world.add_item(Supporter("table", "oak table", "A sturdy table.", capacity=cap), "hall")
    return ctx


class SupporterTests(unittest.TestCase):
    def test_put_on_and_take_from(self):
        ctx = ctx_with_table()
        self.assertIn("You put the oil lamp on the oak table", registry.run_line(ctx, "put lamp on table"))
        self.assertEqual(ctx.world.item("table").contents, ["lamp"])
        self.assertFalse(ctx.player.carrying("lamp"))
        self.assertIn("You take the oil lamp from the oak table", registry.run_line(ctx, "take lamp from table"))
        self.assertTrue(ctx.player.carrying("lamp"))

    def test_capacity(self):
        ctx = ctx_with_table()
        registry.run_line(ctx, "put lamp on table")
        self.assertIn("no room", registry.run_line(ctx, "put key on table"))

    def test_implicit_take_and_not_a_surface(self):
        ctx = ctx_with_table()
        self.assertIn("can't put things on", registry.run_line(ctx, "put lamp on key"))
        registry.run_line(ctx, "put key on table")
        self.assertEqual(ctx.world.item("table").contents, ["key"])

    def test_missing_item_and_examine(self):
        ctx = ctx_with_table(2)
        self.assertIn("no gem on", registry.run_line(ctx, "take gem from table"))
        registry.run_line(ctx, "put lamp on table")
        text = ctx.world.item("table").examine(ctx.world.item)
        self.assertIn("On it you see", text)
        self.assertIn("oil lamp", text)

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            Supporter("s", "shelf", "x", capacity=-1)


if __name__ == "__main__":
    unittest.main()
