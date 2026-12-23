import unittest

from advent.items import Item
from advent.light import add_light_source, has_light, lit_items, source_of
from advent.verbs import registry
from tests.test_verbs import make_ctx


class LightTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()  # player carries "oil lamp" (id lamp)
        self.src = add_light_source(self.ctx.world, "lamp", fuel=3)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_light_and_extinguish(self):
        self.assertFalse(has_light(self.ctx.world, self.ctx.player))
        self.assertIn("You light the oil lamp", self.run_("light lamp"))
        self.assertTrue(has_light(self.ctx.world, self.ctx.player))
        self.assertEqual(self.run_("extinguish lamp"), "You put out the oil lamp.")
        self.assertFalse(has_light(self.ctx.world, self.ctx.player))

    def test_already_lit_and_not_lit(self):
        self.run_("light lamp")
        self.assertEqual(self.run_("light lamp"), "The oil lamp is already lit.")
        self.run_("douse lamp")
        self.assertEqual(self.run_("snuff lamp"), "The oil lamp isn't lit.")

    def test_not_a_light_source(self):
        self.ctx.world.add_item(Item("rock", "rock", "A rock."), None)
        self.ctx.player.inventory.append("rock")
        self.assertEqual(self.run_("light rock"), "You can't light the rock.")

    def test_no_fuel(self):
        self.src.fuel = 0
        self.assertEqual(self.run_("light lamp"), "The oil lamp has no fuel left.")
        self.assertFalse(self.src.lit)

    def test_unlimited_fuel_never_empty(self):
        s = add_light_source(self.ctx.world, "key", fuel=None)
        self.assertFalse(s.empty)

    def test_must_carry_it(self):
        self.ctx.player.inventory.remove("lamp")
        self.assertNotIn("light the", self.run_("light lamp"))

    def test_missing_noun(self):
        self.assertEqual(self.run_("light"), "What do you want to light?")

    def test_lit_item_in_room_gives_light(self):
        self.run_("light lamp")
        self.ctx.player.inventory.remove("lamp")
        self.ctx.world.move_item("lamp", "hall")
        self.assertEqual([i.id for i in lit_items(self.ctx.world, self.ctx.player)], ["lamp"])

    def test_bad_setup(self):
        with self.assertRaises(KeyError):
            add_light_source(self.ctx.world, "nope")
        with self.assertRaises(ValueError):
            add_light_source(self.ctx.world, "lamp", fuel=-1)
        self.assertIsNone(source_of(self.ctx.world, "key"))

    def test_lit_with_zero_fuel_stays_off(self):
        self.assertFalse(add_light_source(self.ctx.world, "lamp", fuel=0, lit=True).lit)


if __name__ == "__main__":
    unittest.main()
