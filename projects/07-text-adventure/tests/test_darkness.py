import unittest

from advent.darkness import DARK_TEXT, can_see, is_dark_room, set_dark
from advent.light import add_light_source
from advent.verbs import registry
from tests.test_verbs import make_ctx


class DarknessTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        add_light_source(self.ctx.world, "lamp", fuel=5)
        set_dark(self.ctx.world, "hall")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_flag(self):
        self.assertTrue(is_dark_room(self.ctx.world, "hall"))
        self.assertFalse(is_dark_room(self.ctx.world, "lib"))
        set_dark(self.ctx.world, "hall", False)
        self.assertFalse(is_dark_room(self.ctx.world, "hall"))

    def test_unknown_room(self):
        with self.assertRaises(KeyError):
            set_dark(self.ctx.world, "nowhere")

    def test_look_in_dark(self):
        self.assertFalse(can_see(self.ctx.world, self.ctx.player))
        self.assertEqual(self.run_("look"), DARK_TEXT)

    def test_look_with_light(self):
        self.run_("light lamp")
        out = self.run_("look")
        self.assertIn("A dusty hall.", out)
        self.assertIn("brass key", out)

    def test_room_items_hidden_but_inventory_ok(self):
        self.assertIn("dented lamp", self.run_("examine lamp"))
        self.assertNotEqual(self.run_("examine key"), "A small brass key.")
        self.run_("light lamp")
        self.assertEqual(self.run_("examine key"), "A small brass key.")

    def test_lamp_on_floor_still_lights_room(self):
        self.run_("light lamp")
        self.ctx.player.inventory.remove("lamp")
        self.ctx.world.move_item("lamp", "hall") if hasattr(self.ctx.world, "move_item") else None
        if "lamp" not in self.ctx.player.inventory and not hasattr(self.ctx.world, "move_item"):
            self.skipTest("no move_item")
        self.assertTrue(can_see(self.ctx.world, self.ctx.player))

    def test_extinguish_returns_darkness(self):
        self.run_("light lamp")
        self.run_("extinguish lamp")
        self.assertEqual(self.run_("look"), DARK_TEXT)

    def test_lit_room_unaffected(self):
        self.ctx.player.location = "lib"
        self.assertIn("Old books.", self.run_("look"))


if __name__ == "__main__":
    unittest.main()
