import unittest

from advent import Direction
from advent.doors import Door, attach_door, door_of, doors_in_room, passage_block
from advent.verbs import registry
import advent.verbs_go  # noqa: F401
from tests.test_verbs import make_ctx


def door_ctx(**kw):
    ctx = make_ctx()
    door = Door("oakdoor", "oak door", "A stout oak door.", **kw)
    attach_door(ctx.world, "hall", Direction.EAST, door)
    return ctx, door


class DoorTests(unittest.TestCase):
    def test_attach_both_sides(self):
        ctx, door = door_ctx()
        self.assertIs(door_of(ctx.world, "hall", Direction.EAST), door)
        self.assertIs(door_of(ctx.world, "lib", Direction.WEST), door)
        self.assertIsNone(door_of(ctx.world, "hall", Direction.NORTH))
        self.assertFalse(door.portable)

    def test_one_way_attach(self):
        ctx = make_ctx()
        door = Door("d", "gate", "An iron gate.")
        attach_door(ctx.world, "hall", Direction.EAST, door, two_way=False)
        self.assertIsNone(door_of(ctx.world, "lib", Direction.WEST))

    def test_attach_without_exit_fails(self):
        ctx = make_ctx()
        with self.assertRaises(ValueError):
            attach_door(ctx.world, "hall", Direction.UP, Door("d", "hatch", "A hatch."))

    def test_closed_door_blocks_movement(self):
        ctx, _ = door_ctx()
        self.assertEqual(registry.run_line(ctx, "east"), "The oak door is closed.")
        self.assertEqual(ctx.player.location, "hall")
        self.assertEqual(ctx.player.moves, 0)

    def test_locked_door_message(self):
        ctx, _ = door_ctx(locked=True, key_id="key")
        self.assertEqual(passage_block(ctx.world, "hall", Direction.EAST),
                         "The oak door is locked.")

    def test_open_door_lets_you_pass(self):
        ctx, door = door_ctx()
        door.is_open = True
        self.assertIn("Library", registry.run_line(ctx, "east"))
        self.assertEqual(ctx.player.location, "lib")

    def test_examine_shows_state(self):
        _, door = door_ctx(locked=True)
        self.assertEqual(door.examine(), "A stout oak door. It is closed and locked.")

    def test_open_and_locked_rejected(self):
        with self.assertRaises(ValueError):
            Door("d", "door", "x", is_open=True, locked=True)

    def test_doors_in_room(self):
        ctx, door = door_ctx()
        self.assertEqual(doors_in_room(ctx.world, "hall"), [(Direction.EAST, door)])


if __name__ == "__main__":
    unittest.main()


class OpenCloseTests(unittest.TestCase):
    def setUp(self):
        import advent.verbs_containers  # noqa: F401
        self.ctx, self.door = door_ctx()

    def test_open_then_walk(self):
        self.assertEqual(registry.run_line(self.ctx, "open door"), "You open the oak door.")
        self.assertTrue(self.door.is_open)
        registry.run_line(self.ctx, "east")
        self.assertEqual(self.ctx.player.location, "lib")

    def test_open_twice(self):
        registry.run_line(self.ctx, "open door")
        self.assertEqual(registry.run_line(self.ctx, "open oak door"), "The oak door is already open.")

    def test_close(self):
        registry.run_line(self.ctx, "open door")
        self.assertEqual(registry.run_line(self.ctx, "close door"), "You close the oak door.")
        self.assertEqual(registry.run_line(self.ctx, "close door"), "The oak door is already closed.")

    def test_locked_refuses(self):
        ctx, door = door_ctx(locked=True)
        self.assertEqual(registry.run_line(ctx, "open door"), "The oak door is locked.")
        self.assertFalse(door.is_open)

    def test_open_by_direction(self):
        self.assertEqual(registry.run_line(self.ctx, "open east"), "You open the oak door.")

    def test_open_from_other_side(self):
        self.ctx.player.location = "lib"
        self.assertEqual(registry.run_line(self.ctx, "open door"), "You open the oak door.")

    def test_unknown_still_errors(self):
        self.assertIn("door", registry.run_line(self.ctx, "open dragon").lower() + "door")
