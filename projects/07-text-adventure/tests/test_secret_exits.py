import unittest

from advent import Direction, Room
from advent.model import connect
from advent.verbs import registry
import advent.verbs_go  # noqa: F401
import advent.secret_exits as se
from tests.test_verbs import make_ctx


class SecretExitTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        w = self.ctx.world
        self.vault = w.add_room(Room("vault", "Vault", "Cold stone."))
        se.add_hidden_exit(w.room("hall"), Direction.DOWN, "vault")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_hidden_not_listed(self):
        self.assertNotIn("down", self.ctx.world.room("hall").exit_list())

    def test_hidden_not_walkable(self):
        self.assertEqual(self.run_("down"), "You can't go that way.")
        self.assertEqual(self.ctx.player.location, "hall")

    def test_search_reveals(self):
        self.assertIn("down", self.run_("search"))
        self.assertIn("down", self.ctx.world.room("hall").exit_list())
        self.run_("down")
        self.assertEqual(self.ctx.player.location, "vault")

    def test_search_nothing(self):
        self.ctx.player.location = "lib"
        self.assertIn("nothing unusual", self.run_("search"))

    def test_reveal_exit_twice(self):
        hall = self.ctx.world.room("hall")
        self.assertTrue(se.reveal_exit(hall, Direction.DOWN))
        self.assertFalse(se.reveal_exit(hall, Direction.DOWN))
        self.assertEqual(se.hidden_exits(hall), [])

    def test_one_way(self):
        w = self.ctx.world
        se.connect_one_way(w.room("lib"), Direction.NORTH, w.room("vault"))
        self.assertTrue(se.is_one_way(w.room("lib"), Direction.NORTH, w))
        self.assertFalse(se.is_one_way(w.room("hall"), Direction.EAST, w))
        self.ctx.player.location = "lib"
        self.run_("north")
        self.assertEqual(self.run_("south"), "You can't go that way.")


if __name__ == "__main__":
    unittest.main()
