import unittest

from advent import Item
from advent.containers import Container
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_containers  # noqa: F401
from tests.test_verbs import make_ctx


def ctx_with_box(**kw):
    ctx = make_ctx()
    ctx.world.add_item(Container("box", "wooden box", "A box.", capacity=1, **kw), "hall")
    return ctx


class PutTakeTests(unittest.TestCase):
    def test_open_close_verbs(self):
        ctx = ctx_with_box()
        self.assertIn("You open", registry.run_line(ctx, "open box"))
        self.assertIn("You close", registry.run_line(ctx, "shut box"))
        self.assertIn("can't open", registry.run_line(ctx, "open key"))

    def test_put_into_closed_fails(self):
        ctx = ctx_with_box()
        self.assertIn("closed", registry.run_line(ctx, "put lamp in box"))
        self.assertTrue(ctx.player.carrying("lamp"))

    def test_put_and_take_roundtrip(self):
        ctx = ctx_with_box()
        registry.run_line(ctx, "open box")
        self.assertIn("You put the oil lamp in the wooden box", registry.run_line(ctx, "put lamp in box"))
        self.assertFalse(ctx.player.carrying("lamp"))
        self.assertEqual(ctx.world.item("box").contents, ["lamp"])
        self.assertIn("You take the oil lamp", registry.run_line(ctx, "take lamp from box"))
        self.assertTrue(ctx.player.carrying("lamp"))
        self.assertEqual(ctx.world.item("box").contents, [])

    def test_capacity_and_implicit_take(self):
        ctx = ctx_with_box()
        registry.run_line(ctx, "open box")
        registry.run_line(ctx, "put key in box")  # key lies in the room
        self.assertEqual(ctx.world.item("box").contents, ["key"])
        self.assertIn("full", registry.run_line(ctx, "put lamp in box"))

    def test_take_from_closed_and_missing(self):
        ctx = ctx_with_box()
        self.assertIn("closed", registry.run_line(ctx, "take key from box"))
        registry.run_line(ctx, "open box")
        self.assertIn("no key", registry.run_line(ctx, "take key from box"))

    def test_non_container_and_self(self):
        ctx = ctx_with_box(openable=False)
        self.assertIn("can't hold", registry.run_line(ctx, "put lamp in key"))
        self.assertIn("itself", registry.run_line(ctx, "put box in box"))

    def test_transparent_closed_allows_taking_view_only(self):
        ctx = ctx_with_box(transparent=True)
        ctx.world.item("box").contents.append("key")
        self.assertIn("closed", registry.run_line(ctx, "take key from box"))


if __name__ == "__main__":
    unittest.main()
