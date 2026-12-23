import unittest

from advent.game import Game
from advent.light import add_light_source, burn_fuel, source_of
from tests.test_verbs import make_ctx


class FuelBurnTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.src = add_light_source(self.ctx.world, "lamp", fuel=5, lit=True)

    def burn(self):
        return burn_fuel(self.ctx.world, self.ctx.player)

    def test_burns_one_per_turn_and_warns_once(self):
        self.assertEqual(self.burn(), [])  # 4 left
        msgs = self.burn()  # 3 left
        self.assertEqual(msgs, ["The oil lamp is burning low."])
        self.assertEqual(self.burn(), [])  # 2 left

    def test_goes_out_at_zero(self):
        for _ in range(4):
            self.burn()
        msgs = self.burn()
        self.assertIn("goes out", msgs[0])
        self.assertFalse(self.src.lit)
        self.assertEqual(self.src.fuel, 0)
        self.assertEqual(self.burn(), [])

    def test_unlit_and_unlimited_do_not_burn(self):
        self.src.lit = False
        self.burn()
        self.assertEqual(self.src.fuel, 5)
        self.src.lit, self.src.fuel = True, None
        self.burn()
        self.assertIsNone(self.src.fuel)

    def test_unseen_lamp_burns_silently(self):
        self.ctx.player.inventory.remove("lamp")
        self.ctx.world.items_in(self.ctx.player.location)
        for _ in range(5):
            msgs = self.burn()
        self.assertEqual(msgs, [])
        self.assertEqual(self.src.fuel, 0)

    def test_game_submit_burns(self):
        g = Game(self.ctx.world, self.ctx.player)
        g.ctx = self.ctx
        for _ in range(2):
            g.submit("wait")
        self.assertEqual(source_of(self.ctx.world, "lamp").fuel, 3)
        self.assertIn("burning low", g.flush())


if __name__ == "__main__":
    unittest.main()
