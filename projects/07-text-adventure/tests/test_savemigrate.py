import json
import unittest

from advent.savemigrate import CURRENT_FORMAT, describe_version, migrate, needs_migration
from advent.savestate import dumps
from advent.verbs import registry
import advent.verbs_go, advent.verbs_take, advent.verbs_look, advent.verbs_save  # noqa: F401
from tests.test_verbs import make_ctx


class MigrateTests(unittest.TestCase):
    def test_current_save_is_stamped(self):
        ctx = make_ctx()
        data = json.loads(dumps(ctx.world, ctx.player))
        self.assertEqual(data["format"], CURRENT_FORMAT)
        self.assertEqual(data["meta"]["engine"], "advent")
        self.assertFalse(needs_migration(data))

    def test_v1_save_is_upgraded_without_mutation(self):
        ctx = make_ctx()
        old = json.loads(dumps(ctx.world, ctx.player))
        old["format"] = 1
        del old["meta"]
        new = migrate(old)
        self.assertEqual(old["format"], 1)
        self.assertEqual(new["format"], CURRENT_FORMAT)
        self.assertEqual(new["meta"]["migrated_from"], 1)
        self.assertEqual(describe_version(old), "format 1 (needs upgrade)")

    def test_old_save_restores(self):
        ctx = make_ctx()
        old = json.loads(dumps(ctx.world, ctx.player))
        old["format"] = 1
        del old["meta"]
        registry.run_line(ctx, "take key")
        ctx.saved = json.dumps(old)
        self.assertIn("restored", registry.run_line(ctx, "restore"))
        self.assertNotIn("key", ctx.player.inventory)

    def test_bad_versions_rejected(self):
        for bad in ({}, {"format": "2"}, {"format": 0}, {"format": CURRENT_FORMAT + 1}, [1]):
            with self.assertRaises(ValueError):
                migrate(bad)
        ctx = make_ctx()
        ctx.saved = json.dumps({"format": 99})
        self.assertIn("damaged", registry.run_line(ctx, "restore"))

    def test_saves_listing_flags_old_format(self):
        ctx = make_ctx()
        old = json.loads(dumps(ctx.world, ctx.player))
        old["format"] = 1
        ctx.slots["oldie"] = json.dumps(old)
        self.assertIn("format 1 (needs upgrade)", registry.run_line(ctx, "saves"))


if __name__ == "__main__":
    unittest.main()
