import unittest

from tests.test_verbs import make_ctx
from advent import Direction
from advent.verbs import registry
import advent.verbs_go  # noqa: F401


class GoTests(unittest.TestCase):
    def test_move_and_brief_revisit(self):
        ctx = make_ctx()
        out = registry.run_line(ctx, "go east")
        self.assertIn("Old books", out)
        self.assertEqual(ctx.player.location, "lib")
        self.assertEqual(ctx.player.moves, 1)
        registry.run_line(ctx, "w")
        self.assertEqual(ctx.player.location, "hall")
        registry.run_line(ctx, "e")
        registry.run_line(ctx, "w")
        again = registry.run_line(ctx, "e")
        self.assertNotIn("Old books", again)
        self.assertIn("Library", again)

    def test_no_exit(self):
        ctx = make_ctx()
        self.assertEqual(registry.run_line(ctx, "north"), "You can't go that way.")
        self.assertEqual(ctx.player.moves, 0)

    def test_blocked_exit_message_and_unblock(self):
        ctx = make_ctx()
        ctx.world.block_exit("hall", Direction.EAST, "A heavy curtain of cobwebs bars the way.")
        self.assertIn("cobwebs", registry.run_line(ctx, "e"))
        self.assertEqual(ctx.player.location, "hall")
        ctx.world.unblock_exit("hall", Direction.EAST)
        registry.run_line(ctx, "e")
        self.assertEqual(ctx.player.location, "lib")

    def test_bad_noun(self):
        out = registry.run_line(make_ctx(), "go banana")
        self.assertTrue(out)
        self.assertEqual(make_ctx().player.location, "hall")


if __name__ == "__main__":
    unittest.main()
