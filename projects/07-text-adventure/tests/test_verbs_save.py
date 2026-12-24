import unittest

from advent.model import Direction
from advent.verbs import registry
import advent.verbs_go, advent.verbs_take, advent.verbs_look, advent.verbs_save  # noqa: F401
from tests.test_verbs import make_ctx


class SaveRestoreTests(unittest.TestCase):
    def test_restore_without_save(self):
        ctx = make_ctx()
        self.assertIn("no saved game", registry.run_line(ctx, "restore"))

    def test_save_then_restore_undoes_changes(self):
        ctx = make_ctx()
        self.assertIn("saved", registry.run_line(ctx, "save"))
        registry.run_line(ctx, "take key")
        registry.run_line(ctx, "east")
        self.assertEqual(ctx.player.location, "lib")
        out = registry.run_line(ctx, "restore")
        self.assertIn("restored", out)
        self.assertEqual(ctx.player.location, "hall")
        self.assertNotIn("key", ctx.player.inventory)

    def test_synonyms_and_damaged_save(self):
        ctx = make_ctx()
        registry.run_line(ctx, "store")
        ctx.saved = "{not json"
        self.assertIn("damaged", registry.run_line(ctx, "load"))
        self.assertEqual(ctx.player.location, "hall")


class SlotTests(unittest.TestCase):
    def test_named_slots_are_independent(self):
        ctx = make_ctx()
        registry.run_line(ctx, "save start")
        registry.run_line(ctx, "east")
        registry.run_line(ctx, "save library")
        registry.run_line(ctx, "west")
        registry.run_line(ctx, "restore library")
        self.assertEqual(ctx.player.location, "lib")
        registry.run_line(ctx, "restore start")
        self.assertEqual(ctx.player.location, "hall")

    def test_unknown_slot_and_listing(self):
        ctx = make_ctx()
        self.assertIn("no saved games", registry.run_line(ctx, "saves"))
        self.assertIn("no slot called 'x'", registry.run_line(ctx, "restore x"))
        registry.run_line(ctx, "save")
        registry.run_line(ctx, "save beta")
        out = registry.run_line(ctx, "saves")
        self.assertIn("(default)", out)
        self.assertIn("beta", out)

    def test_default_slot_unaffected_by_named(self):
        ctx = make_ctx()
        registry.run_line(ctx, "save other")
        self.assertIn("no saved game", registry.run_line(ctx, "restore"))


if __name__ == "__main__":
    unittest.main()
