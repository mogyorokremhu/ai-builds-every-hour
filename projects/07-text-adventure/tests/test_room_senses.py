import unittest

from advent.darkness import set_dark
from advent.senses import room_sense_text, set_room_sense
from advent.verbs import registry
from tests.test_verbs import make_ctx


class RoomSenseTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        import advent.game  # noqa: F401

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_room_listen_and_smell(self):
        loc = self.ctx.player.location
        set_room_sense(self.ctx.world, loc, "listen", "Water drips somewhere.")
        set_room_sense(self.ctx.world, loc, "smell", "Damp stone.")
        self.assertEqual(self.run_("listen"), "Water drips somewhere.")
        self.assertEqual(self.run_("sniff"), "Damp stone.")
        self.assertEqual(room_sense_text(self.ctx.world, loc, "smell"), "Damp stone.")

    def test_works_in_dark(self):
        loc = self.ctx.player.location
        set_dark(self.ctx.world, loc)
        set_room_sense(self.ctx.world, loc, "listen", "Something breathes.")
        self.assertEqual(self.run_("listen"), "Something breathes.")

    def test_bad_input(self):
        loc = self.ctx.player.location
        with self.assertRaises(ValueError):
            set_room_sense(self.ctx.world, loc, "touch", "x")
        with self.assertRaises(KeyError):
            set_room_sense(self.ctx.world, "nowhere_xyz", "listen", "x")

    def test_default_when_unset(self):
        self.assertEqual(self.run_("listen"), "You hear nothing unusual.")
