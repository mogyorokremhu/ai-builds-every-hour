import unittest

from advent import Direction
from advent.doors import Door, attach_door
from advent.items import Item
from advent.verbs import registry
import advent.verbs_containers  # noqa: F401
import advent.verbs_go  # noqa: F401
import advent.verbs_locks  # noqa: F401
from tests.test_verbs import make_ctx


class LockTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.door = Door("oakdoor", "oak door", "A stout oak door.", locked=True, key_id="brasskey")
        attach_door(self.ctx.world, "hall", Direction.EAST, self.door)
        for iid, name in (("brasskey", "brass key"), ("ironkey", "iron key")):
            self.ctx.world.add_item(Item(iid, name, "A key."), None)
            self.ctx.player.inventory.append(iid)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_unlock_right_key(self):
        self.assertEqual(self.run_("unlock door with brass key"),
                         "You unlock the oak door with the brass key.")
        self.assertFalse(self.door.locked)
        self.assertEqual(self.run_("open door"), "You open the oak door.")

    def test_wrong_key(self):
        self.assertEqual(self.run_("unlock door with iron key"),
                         "The iron key doesn't fit the oak door.")
        self.assertTrue(self.door.locked)

    def test_needs_key(self):
        self.assertIn("with?", self.run_("unlock door"))

    def test_not_carrying(self):
        self.assertEqual(self.run_("unlock door with spoon"), "You aren't carrying any spoon.")

    def test_already_unlocked_and_lock_again(self):
        self.run_("unlock door with brass key")
        self.assertEqual(self.run_("unlock door with brass key"), "The oak door is already unlocked.")
        self.assertEqual(self.run_("lock door with brass key"), "You lock the oak door with the brass key.")
        self.assertEqual(self.run_("lock door with brass key"), "The oak door is already locked.")

    def test_lock_open_door_refused(self):
        self.run_("unlock door with brass key")
        self.run_("open door")
        self.assertEqual(self.run_("lock door with brass key"), "You'll have to close the oak door first.")

    def test_door_without_lock(self):
        plain = Door("plain", "plain door", "x")
        attach_door(self.ctx.world, "hall", Direction.NORTH, plain) if self.ctx.world.room("hall").exit_toward(Direction.NORTH) else None
        self.door.key_id = None
        self.door.locked = False
        self.assertEqual(self.run_("lock door with brass key"), "The oak door has no lock.")

    def test_unlock_from_other_side(self):
        self.ctx.player.location = "lib"
        self.assertIn("You unlock", self.run_("unlock door with brass key"))


if __name__ == "__main__":
    unittest.main()
