import unittest

from advent.verbs import registry
import advent.verbs_go, advent.verbs_take, advent.verbs_look, advent.verbs_save, advent.verbs_undo  # noqa: F401
from tests.test_verbs import make_ctx


class UndoTests(unittest.TestCase):
    def test_nothing_to_undo(self):
        self.assertIn("nothing to undo", registry.run_line(make_ctx(), "undo"))

    def test_undo_a_move(self):
        ctx = make_ctx()
        registry.run_line(ctx, "east")
        self.assertEqual(ctx.player.location, "lib")
        self.assertIn("Undone", registry.run_line(ctx, "undo"))
        self.assertEqual(ctx.player.location, "hall")

    def test_undo_a_take(self):
        ctx = make_ctx()
        registry.run_line(ctx, "take key")
        self.assertIn("key", ctx.player.inventory)
        registry.run_line(ctx, "undo")
        self.assertNotIn("key", ctx.player.inventory)

    def test_only_one_step(self):
        ctx = make_ctx()
        registry.run_line(ctx, "take key")
        registry.run_line(ctx, "east")
        registry.run_line(ctx, "undo")
        self.assertEqual(ctx.player.location, "hall")
        self.assertIn("key", ctx.player.inventory)
        self.assertIn("nothing to undo", registry.run_line(ctx, "undo"))

    def test_harmless_commands_keep_the_step(self):
        ctx = make_ctx()
        registry.run_line(ctx, "east")
        registry.run_line(ctx, "look")
        registry.run_line(ctx, "inventory")
        registry.run_line(ctx, "undo")
        self.assertEqual(ctx.player.location, "hall")

    def test_save_does_not_overwrite_undo(self):
        ctx = make_ctx()
        registry.run_line(ctx, "east")
        registry.run_line(ctx, "save")
        registry.run_line(ctx, "undo")
        self.assertEqual(ctx.player.location, "hall")


if __name__ == "__main__":
    unittest.main()
