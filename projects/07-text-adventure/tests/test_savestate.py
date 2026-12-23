import json
import unittest

from advent.clock import advance, turn_count
from advent.daemons import add_daemon
from advent.events import schedule_in
from advent.light import add_light_source
from advent.model import Direction
from advent.savestate import dumps, loads, restore_state, snapshot
from tests.test_verbs import make_ctx


class SaveStateTests(unittest.TestCase):
    def test_snapshot_is_json_safe(self):
        ctx = make_ctx()
        ctx.world.__dict__["flags_set"] = {"b", "a"}
        text = dumps(ctx.world, ctx.player)
        data = json.loads(text)
        self.assertEqual(data["extras"]["flags_set"], ["a", "b"])
        self.assertEqual(data["player"]["inventory"], ["lamp"])

    def test_roundtrip_player_items_rooms(self):
        a = make_ctx()
        a.world.move_item("key", "lib")
        a.world.room("lib").visited = True
        a.player.location, a.player.score, a.player.moves = "lib", 7, 3
        a.world.block_exit("hall", Direction.EAST, "Stuck.")
        text = dumps(a.world, a.player)
        b = make_ctx()
        loads(b.world, b.player, text)
        self.assertEqual(b.player.location, "lib")
        self.assertEqual((b.player.score, b.player.moves), (7, 3))
        self.assertEqual(b.world.item_location["key"], "lib")
        self.assertTrue(b.world.room("lib").visited)
        self.assertEqual(b.world.blocked[("hall", Direction.EAST)], "Stuck.")

    def test_roundtrip_clock_events_light(self):
        a = make_ctx()
        advance(a.world, 4)
        schedule_in(a.world, 3, "Boom.", flag="boom")
        add_light_source(a.world, "lamp", fuel=10, lit=True)
        add_daemon(a.world, 2, lambda w, t: "tick", name="d")
        b = make_ctx()
        add_light_source(b.world, "lamp", fuel=99)
        add_daemon(b.world, 2, lambda w, t: "tick", name="d")
        loads(b.world, b.player, dumps(a.world, a.player))
        self.assertEqual(turn_count(b.world), 4)
        self.assertEqual(b.world.__dict__["scheduled_events"][0]["text"], "Boom.")
        self.assertEqual(b.world.__dict__["light_sources"]["lamp"].fuel, 10)
        self.assertTrue(callable(b.world.__dict__["daemons"][0]["text"]))

    def test_bad_data_rejected(self):
        b = make_ctx()
        with self.assertRaises(ValueError):
            loads(b.world, b.player, "{not json")
        with self.assertRaises(ValueError):
            restore_state(b.world, b.player, {"format": 99})

    def test_unknown_item_in_save_rejected(self):
        a = make_ctx()
        data = snapshot(a.world, a.player)
        data["player"]["inventory"] = ["ghost"]
        with self.assertRaises(KeyError):
            restore_state(make_ctx().world, make_ctx().player, data)


if __name__ == "__main__":
    unittest.main()
