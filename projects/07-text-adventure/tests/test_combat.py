import unittest

from advent import combat
from advent.combat import Foe, Hazard
from advent.items import Item
from advent.scoring import declare
from advent.verbs import registry
from tests.test_verbs import make_ctx


class CombatTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        w = self.ctx.world
        w.add_item(Item("sword", "iron sword", "A sword."), None)
        w.add_item(Item("coin", "gold coin", "A coin."), None)
        w.add_item(Item("cloth", "wet cloth", "A damp cloth."), None)
        w.add_item(Item("bandage", "clean bandage", "Linen."), None)
        combat.seed(self.ctx, 1)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def goblin(self, **kw):
        args = dict(id="gob", name="goblin", room="hall", hp=3, damage=2, accuracy=100, loot="coin")
        args.update(kw)
        return combat.add_foe(self.ctx, Foe(**args))

    def test_bare_hands_vs_weapon(self):
        self.goblin()
        self.assertIn("bare hands for 1", self.run_("attack goblin"))
        self.ctx.player.inventory.append("sword")
        combat.add_weapon(self.ctx, "sword", 3)
        self.assertIn("iron sword for 3", self.run_("hit goblin"))

    def test_defeat_drops_loot_and_award(self):
        declare(self.ctx, "gob", 5, "slew the goblin")
        self.goblin(hp=1, award_id="gob")
        out = self.run_("kill goblin")
        self.assertIn("collapses", out)
        self.assertIn("gold coin", out)
        self.assertEqual(self.ctx.player.score, 5)
        self.assertEqual(self.ctx.world.item_location["coin"], "hall")
        self.assertIn("nothing like that", self.run_("attack goblin"))

    def test_foe_strikes_back_and_player_can_die(self):
        self.goblin(hp=50, damage=6)
        self.run_("attack goblin")
        self.assertEqual(combat.state(self.ctx.world).hp, 4)
        out = self.run_("attack goblin")
        self.assertIn("You have died", out)
        self.assertTrue(self.ctx.quit_requested)
        self.assertTrue(self.ctx.world.__dict__["player_dead"])

    def test_accuracy_zero_always_misses(self):
        self.goblin(hp=50, accuracy=0)
        for _ in range(5):
            self.assertIn("misses", self.run_("fight goblin"))
        self.assertEqual(combat.state(self.ctx.world).hp, 10)

    def test_seeded_rng_is_repeatable(self):
        runs = []
        for _ in range(2):
            self.setUp()
            self.goblin(hp=99, accuracy=50)
            runs.append([self.run_("attack goblin") for _ in range(4)])
        self.assertEqual(runs[0], runs[1])

    def test_unusable_weapon_and_missing_weapon(self):
        self.goblin()
        self.ctx.player.inventory.append("cloth")
        self.assertIn("no good as a weapon", self.run_("attack goblin with cloth"))
        self.assertIn("aren't carrying any", self.run_("attack goblin with axe"))

    def test_hazard_hurts_unless_protected(self):
        combat.add_hazard(self.ctx, Hazard("lib", 3, "Choking gas fills the room.", "cloth", "The cloth filters the gas."))
        out = self.run_("east")
        self.assertIn("Choking gas", out)
        self.assertEqual(combat.state(self.ctx.world).hp, 7)
        self.run_("west")
        self.ctx.player.inventory.append("cloth")
        out = self.run_("east")
        self.assertIn("cloth filters", out)
        self.assertEqual(combat.state(self.ctx.world).hp, 7)

    def test_lethal_hazard(self):
        combat.set_max_hp(self.ctx, 2)
        combat.add_hazard(self.ctx, Hazard("lib", 5, "The floor collapses."))
        self.assertIn("You have died", self.run_("east"))

    def test_healing_and_condition(self):
        combat.add_healer(self.ctx, "bandage", 4)
        self.assertIn("perfect health", self.run_("health"))
        combat.hurt(self.ctx, 6)
        self.assertIn("badly hurt", self.run_("hp"))
        self.assertIn("nothing to heal", self.run_("bandage"))
        self.ctx.player.inventory.append("bandage")
        self.assertIn("recover 4", self.run_("bandage"))
        self.assertNotIn("bandage", self.ctx.player.inventory)
        self.assertEqual(combat.state(self.ctx.world).hp, 8)

    def test_arrival_warns_about_foe(self):
        self.goblin(room="lib")
        self.assertIn("goblin snarls", self.run_("east"))

    def test_validation(self):
        with self.assertRaises(ValueError):
            combat.add_weapon(self.ctx, "sword", 0)
        self.goblin()
        with self.assertRaises(ValueError):
            self.goblin()


if __name__ == "__main__":
    unittest.main()
