import unittest

from advent import Direction, Room
from advent.darkness import set_dark
from advent.grue import DEATH, WARNING, enable_grue, is_dead
from advent.model import connect
from advent.verbs import registry
from tests.test_verbs import make_ctx


class GrueTests(unittest.TestCase):
    def setUp(self):
        import advent.game  # noqa: F401
        self.ctx = make_ctx()
        w = self.ctx.world
        w.add_room(Room("cave", "Cave", "Damp."))
        w.add_room(Room("pit", "Pit", "Deep."))
        connect(w.room("lib"), Direction.EAST, w.room("cave"))
        w.room("lib").add_exit(Direction.EAST, "cave", "East.")
        connect(w.room("cave"), Direction.EAST, w.room("pit"))
        w.room("cave").add_exit(Direction.EAST, "pit", "East.")
        set_dark(w, "cave")
        set_dark(w, "pit")
        self.ctx.player.inventory.clear()  # no lamp
        enable_grue(w)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_warning_then_death(self):
        self.run_("east")
        out = self.run_("east")
        self.assertIn(WARNING, out)
        self.assertFalse(is_dead(self.ctx.world))
        self.assertEqual(self.run_("east"), DEATH)
        self.assertTrue(is_dead(self.ctx.world))
        self.assertTrue(self.ctx.quit_requested)

    def test_retreat_resets(self):
        self.run_("east"); self.run_("east")
        self.run_("west")
        self.assertFalse(self.ctx.quit_requested)

    def test_disabled_by_default(self):
        enable_grue(self.ctx.world, False)
        self.run_("east"); self.run_("east")
        self.assertNotIn(WARNING, self.run_("east"))
