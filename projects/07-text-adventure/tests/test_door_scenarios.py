"""Task 5.6: end-to-end door/lock scenarios that combine open, close, lock,
unlock, autoopen and secret exits in one playthrough."""
import unittest

from advent import Direction
from advent.doors import Door, attach_door, door_of, passage_block
from advent.items import Item
from advent.verbs import registry
import advent.verbs_go  # noqa: F401
import advent.verbs_locks  # noqa: F401
from tests.test_verbs import make_ctx


class DoorScenarioTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.door = Door("vault", "iron door", "A heavy iron door.", locked=True, key_id="irkey")
        attach_door(self.ctx.world, "hall", Direction.EAST, self.door)
        self.ctx.world.add_item(Item("irkey", "iron key", "A cold key."), None)
        self.ctx.player.inventory.append("irkey")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_full_journey(self):
        self.assertEqual(self.run_("east"), "The iron door is locked.")
        self.run_("unlock door with iron key")
        self.assertEqual(self.run_("east"), "The iron door is closed.")
        self.run_("open door")
        self.run_("east")
        self.assertEqual(self.ctx.player.location, "lib")
        self.run_("west")
        self.assertEqual(self.ctx.player.location, "hall")

    def test_lock_cycle_returns_to_start_state(self):
        self.run_("unlock door with iron key")
        self.run_("open door")
        self.run_("close door")
        self.run_("lock door with iron key")
        self.assertTrue(self.door.locked)
        self.assertFalse(self.door.is_open)
        self.assertEqual(self.door.state, "closed and locked")

    def test_cannot_open_locked_door(self):
        out = self.run_("open door")
        self.assertIn("locked", out)
        self.assertFalse(self.door.is_open)

    def test_open_locked_invariant_rejected(self):
        with self.assertRaises(ValueError):
            Door("bad", "bad door", "x", is_open=True, locked=True)

    def test_door_visible_from_both_sides(self):
        self.assertIs(door_of(self.ctx.world, "hall", Direction.EAST), self.door)
        self.assertIs(door_of(self.ctx.world, "lib", Direction.WEST), self.door)

    def test_passage_block_tracks_state(self):
        self.assertIsNotNone(passage_block(self.ctx.world, "hall", Direction.EAST))
        self.door.locked = False
        self.door.is_open = True
        self.assertIsNone(passage_block(self.ctx.world, "hall", Direction.EAST))

    def test_autoopen_full_flow_with_key(self):
        self.run_("autoopen on")
        self.assertEqual(self.run_("east"), "The iron door is locked.")
        self.run_("unlock door with iron key")
        self.assertIn("opening", self.run_("east"))
        self.assertEqual(self.ctx.player.location, "lib")

    def test_dropped_key_cannot_unlock(self):
        self.run_("drop iron key")
        self.assertIn("aren't carrying", self.run_("unlock door with iron key"))
        self.assertTrue(self.door.locked)

    def test_lock_from_far_side(self):
        self.run_("unlock door with iron key")
        self.run_("open door")
        self.run_("east")
        self.run_("close door")
        self.assertEqual(self.run_("lock door with iron key"),
                         "You lock the iron door with the iron key.")
        self.assertEqual(self.run_("west"), "The iron door is locked.")

    def test_examine_reports_state(self):
        self.assertIn("closed and locked", self.door.examine())
        self.door.locked = False
        self.assertIn("It is closed.", self.door.examine())


if __name__ == "__main__":
    unittest.main()
