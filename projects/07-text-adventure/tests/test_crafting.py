import unittest

from advent import crafting
from advent.crafting import Recipe
from advent.items import Item
from advent.scoring import declare
from advent.verbs import registry
from tests.test_verbs import make_ctx


class CraftingTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        w = self.ctx.world
        for iid, name in (("herb", "green herb"), ("water", "flask of water"), ("pestle", "stone pestle"),
                          ("tonic", "healing tonic")):
            w.add_item(Item(iid, name, name), None)
        self.ctx.player.inventory.extend(["herb", "water"])
        self.recipe = Recipe("tonic", ["herb", "water"], "tonic")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_mix_with(self):
        crafting.add_recipe(self.ctx, self.recipe)
        out = self.run_("mix herb with water")
        self.assertIn("healing tonic", out)
        self.assertEqual(sorted(self.ctx.player.inventory), ["lamp", "tonic"])

    def test_order_and_and(self):
        crafting.add_recipe(self.ctx, self.recipe)
        self.assertIn("healing tonic", self.run_("combine water and herb"))

    def test_not_carrying(self):
        crafting.add_recipe(self.ctx, self.recipe)
        self.assertIn("aren't carrying any pestle", self.run_("mix herb with pestle"))

    def test_wrong_combo(self):
        crafting.add_recipe(self.ctx, self.recipe)
        self.ctx.player.inventory.append("pestle")
        self.assertIn("nothing useful", self.run_("mix herb with pestle"))

    def test_station_required(self):
        crafting.add_recipe(self.ctx, Recipe("tonic", ["herb", "water"], "tonic", station="lib"))
        self.assertIn("right place", self.run_("mix herb with water"))
        self.ctx.player.move_to("lib")
        self.assertIn("healing tonic", self.run_("mix herb with water"))

    def test_tool_kept(self):
        crafting.add_recipe(self.ctx, Recipe("tonic", ["herb", "water"], "tonic", tool="pestle"))
        self.assertIn("would need the stone pestle", self.run_("mix herb with water"))
        self.ctx.player.inventory.append("pestle")
        self.run_("mix herb with water")
        self.assertIn("pestle", self.ctx.player.inventory)

    def test_duplicate_ingredient(self):
        crafting.add_recipe(self.ctx, Recipe("x", ["herb", "herb"], "tonic"))
        self.assertIn("only have one", self.run_("mix herb with herb"))

    def test_recipes_list(self):
        self.assertIn("not made anything", self.run_("recipes"))
        crafting.add_recipe(self.ctx, self.recipe)
        self.run_("mix herb with water")
        self.assertIn("green herb + flask of water = healing tonic", self.run_("recipes"))

    def test_bad_recipe(self):
        with self.assertRaises(ValueError):
            Recipe("r", ["herb"], "tonic")
        with self.assertRaises(KeyError):
            crafting.add_recipe(self.ctx, Recipe("r", ["herb", "ghost"], "tonic"))

    def test_award(self):
        declare(self.ctx, "brewed", 5, "You brewed a tonic.")
        crafting.add_recipe(self.ctx, Recipe("tonic", ["herb", "water"], "tonic", award_id="brewed"))
        self.assertIn("score has gone up by 5", self.run_("mix herb with water"))
