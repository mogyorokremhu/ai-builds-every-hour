import unittest

from tests.test_verbs import make_ctx
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_meta  # noqa: F401


class MetaTests(unittest.TestCase):
    def test_wait_counts_move(self):
        ctx = make_ctx()
        self.assertEqual(registry.run_line(ctx, "z"), "Time passes.")
        self.assertEqual(ctx.player.moves, 1)

    def test_again_repeats_last(self):
        ctx = make_ctx()
        self.assertIn("nothing to repeat", registry.run_line(ctx, "g"))
        registry.run_line(ctx, "take key")
        self.assertTrue(ctx.player.carrying("key"))
        registry.run_line(ctx, "drop key")
        out = registry.run_line(ctx, "again")
        self.assertIn("aren't carrying", out)  # repeated 'drop key' on a dropped key
        self.assertEqual(ctx.last_line, "drop key")

    def test_quit_sets_flag(self):
        ctx = make_ctx()
        out = registry.run_line(ctx, "quit")
        self.assertTrue(ctx.quit_requested)
        self.assertIn("Goodbye", out)

    def test_help_lists_verbs(self):
        out = registry.run_line(make_ctx(), "help")
        self.assertIn("inventory", out)
        self.assertIn("take", out)


if __name__ == "__main__":
    unittest.main()
