"""Round-trip tests for the save system (task 9.6): snapshot -> JSON -> fresh world -> snapshot."""
import json
import unittest

from advent.savestate import dumps, loads, restore_state, snapshot
from advent.verbs import registry
import advent.verbs_go, advent.verbs_take, advent.verbs_look, advent.verbs_save, advent.verbs_undo  # noqa: F401
from tests.test_verbs import make_ctx


def play(ctx, *lines):
    for line in lines:
        registry.run_line(ctx, line)


class RoundTripTests(unittest.TestCase):
    def roundtrip(self, ctx):
        fresh = make_ctx()
        loads(fresh.world, fresh.player, dumps(ctx.world, ctx.player))
        return fresh

    def test_fresh_game_roundtrips(self):
        ctx = make_ctx()
        fresh = self.roundtrip(ctx)
        self.assertEqual(snapshot(ctx.world, ctx.player), snapshot(fresh.world, fresh.player))

    def test_played_game_roundtrips(self):
        ctx = make_ctx()
        play(ctx, "take key", "east", "look")
        fresh = self.roundtrip(ctx)
        self.assertEqual(snapshot(ctx.world, ctx.player), snapshot(fresh.world, fresh.player))
        self.assertEqual(fresh.player.location, "lib")
        self.assertIn("key", fresh.player.inventory)
        self.assertTrue(fresh.world.room("lib").visited)

    def test_dumps_is_valid_and_stable_json(self):
        ctx = make_ctx()
        play(ctx, "take key")
        a, b = dumps(ctx.world, ctx.player), dumps(ctx.world, ctx.player)
        self.assertEqual(a, b)
        self.assertEqual(json.loads(a)["player"]["location"], "hall")

    def test_double_roundtrip_is_idempotent(self):
        ctx = make_ctx()
        play(ctx, "take key", "east")
        once = self.roundtrip(ctx)
        twice = self.roundtrip(once)
        self.assertEqual(dumps(once.world, once.player), dumps(twice.world, twice.player))

    def test_item_locations_survive(self):
        ctx = make_ctx()
        play(ctx, "take key", "east", "drop key")
        fresh = self.roundtrip(ctx)
        self.assertEqual(fresh.world.item_location["key"], "lib")
        self.assertNotIn("key", fresh.player.inventory)

    def test_restore_over_dirty_world(self):
        ctx = make_ctx()
        text = dumps(ctx.world, ctx.player)
        play(ctx, "take key", "east")
        loads(ctx.world, ctx.player, text)
        self.assertEqual(ctx.player.location, "hall")
        self.assertEqual(ctx.world.item_location["key"], "hall")

    def test_counters_survive(self):
        ctx = make_ctx()
        ctx.player.score, ctx.player.moves = 7, 42
        fresh = self.roundtrip(ctx)
        self.assertEqual((fresh.player.score, fresh.player.moves), (7, 42))


class BadDataTests(unittest.TestCase):
    def test_unknown_room_rejected(self):
        ctx = make_ctx()
        data = snapshot(ctx.world, ctx.player)
        data["player"]["location"] = "nowhere"
        with self.assertRaises(Exception):
            restore_state(make_ctx().world, make_ctx().player, data)

    def test_garbage_text_rejected(self):
        ctx = make_ctx()
        with self.assertRaises(Exception):
            loads(ctx.world, ctx.player, "{not json")

    def test_newer_format_rejected(self):
        ctx = make_ctx()
        data = snapshot(ctx.world, ctx.player)
        data["format"] = 999
        with self.assertRaises(ValueError):
            restore_state(ctx.world, ctx.player, data)


class VerbRoundTripTests(unittest.TestCase):
    def test_save_restore_then_undo(self):
        ctx = make_ctx()
        play(ctx, "save", "take key", "east")
        play(ctx, "restore")
        self.assertEqual(ctx.player.location, "hall")
        self.assertNotIn("key", ctx.player.inventory)

    def test_saved_text_is_loadable_json(self):
        ctx = make_ctx()
        play(ctx, "take key", "save")
        fresh = make_ctx()
        loads(fresh.world, fresh.player, ctx.saved)
        self.assertIn("key", fresh.player.inventory)


if __name__ == "__main__":
    unittest.main()
