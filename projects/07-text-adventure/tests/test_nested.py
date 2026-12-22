import unittest

from advent.containers import Container
from advent.nested import count_nested, examine_nested, nested_phrase
from advent.supporters import Supporter
from advent.verbs import registry
import advent.verbs_look  # noqa: F401
import advent.verbs_containers  # noqa: F401
from tests.test_verbs import make_ctx


def build():
    ctx = make_ctx()
    w = ctx.world
    w.add_item(Container("box", "wooden box", "A box.", capacity=3, is_open=True), "hall")
    w.add_item(Container("pouch", "leather pouch", "A pouch.", capacity=2, is_open=True), "hall")
    w.item("box").contents.append("pouch")
    w.item("pouch").contents.append("key")
    return ctx


class NestedTests(unittest.TestCase):
    def test_nested_phrase(self):
        ctx = build()
        text = nested_phrase(ctx.world.item("pouch"), ctx.world.item)
        self.assertIn("leather pouch (containing a", text)

    def test_examine_recurses(self):
        ctx = build()
        text = examine_nested(ctx.world.item("box"), ctx.world.item)
        self.assertIn("It contains a leather pouch (containing", text)
        self.assertIn("key", text)

    def test_closed_inner_hides(self):
        ctx = build()
        ctx.world.item("pouch").is_open = False
        text = examine_nested(ctx.world.item("box"), ctx.world.item)
        self.assertNotIn("key", text)

    def test_count_and_cycle(self):
        ctx = build()
        w = ctx.world
        self.assertEqual(count_nested(w.item("box"), w.item), 2)
        w.item("pouch").contents.append("box")  # corrupt cycle must not hang
        self.assertGreaterEqual(count_nested(w.item("box"), w.item), 2)
        examine_nested(w.item("box"), w.item)

    def test_supporter_and_verb(self):
        ctx = build()
        w = ctx.world
        w.add_item(Supporter("shelf", "shelf", "A shelf.", capacity=2), "hall")
        w.item("shelf").contents.append("box")
        out = registry.run_line(ctx, "examine shelf")
        self.assertIn("On it you see a wooden box (containing", out.replace("\n", " "))


if __name__ == "__main__":
    unittest.main()
