import unittest

from advent import Direction
from advent.doors import Door, attach_door
from advent.verbs import registry
import advent.verbs_go  # noqa: F401
import advent.verbs_locks  # noqa: F401
from tests.test_verbs import make_ctx


class AutoOpenTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.door = Door("oakdoor", "oak door", "A stout oak door.")
        attach_door(self.ctx.world, "hall", Direction.EAST, self.door)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_off_by_default(self):
        self.assertEqual(self.run_("east"), "The oak door is closed.")
        self.assertEqual(self.ctx.player.location, "hall")

    def test_on_opens_and_moves(self):
        self.run_("autoopen on")
        out = self.run_("east")
        self.assertIn("first opening the oak door", out)
        self.assertEqual(self.ctx.player.location, "lib")
        self.assertTrue(self.door.is_open)

    def test_locked_still_blocks(self):
        self.door.locked = True
        self.run_("autoopen on")
        self.assertEqual(self.run_("east"), "The oak door is locked.")
        self.assertFalse(self.door.is_open)

    def test_toggle_messages(self):
        self.assertEqual(self.run_("autoopen on"), "Doors will open automatically as you walk.")
        self.assertEqual(self.run_("autoopen off"), "Doors stay shut until you open them.")
        self.assertEqual(self.run_("autoopen maybe"), "Say 'autoopen on' or 'autoopen off'.")
        self.assertEqual(self.run_("autoopen"), "Doors stay shut until you open them.")

    def test_open_door_not_reopened(self):
        self.door.is_open = True
        self.run_("autoopen on")
        self.assertNotIn("opening", self.run_("east"))


if __name__ == "__main__":
    unittest.main()
