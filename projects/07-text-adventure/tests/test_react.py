import unittest

from advent import Item
from advent.actors import Actor, add_actor
from advent.gifts import flags_set
from advent.react import clear_reactions, mentions_item, react_to, same_verb, set_reaction
from tests.test_verbs import make_ctx
from advent.verbs import registry


class ReactTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.w = self.ctx.world
        self.w.add_item(Item("vase", "vase", "A vase.", aliases=("urn",)), "hall")
        add_actor(self.w, Actor("mara", "Mara", "An archivist."), "hall")

    def test_verb_alias_and_item(self):
        set_reaction(self.w, "mara", "take", "Careful with that!", item_id="vase")
        self.assertEqual(react_to(self.w, "hall", "get the urn"), ["Mara: Careful with that!"])
        self.assertEqual(react_to(self.w, "hall", "take lamp"), [])

    def test_absent_actor_silent(self):
        set_reaction(self.w, "mara", "look", "Hm.")
        self.assertEqual(react_to(self.w, "lib", "look"), [])

    def test_once_flag_and_one_line_per_actor(self):
        set_reaction(self.w, "mara", "look", "First.", flag="seen", once=True)
        set_reaction(self.w, "mara", "look", "Second.")
        self.assertEqual(react_to(self.w, "hall", "look"), ["Mara: First."])
        self.assertIn("seen", flags_set(self.w))
        self.assertEqual(react_to(self.w, "hall", "look"), ["Mara: Second."])

    def test_errors_and_clear(self):
        with self.assertRaises(ValueError):
            set_reaction(self.w, "mara", "zorkmid", "?")
        set_reaction(self.w, "mara", "look", "Hm.")
        clear_reactions(self.w, "mara")
        self.assertEqual(react_to(self.w, "hall", "look"), [])
        self.assertEqual(react_to(self.w, "hall", ""), [])
        self.assertTrue(same_verb("look", "look"))
        self.assertTrue(mentions_item(self.w, "vase", "the vase"))


if __name__ == "__main__":
    unittest.main()


class GameHookTests(unittest.TestCase):
    def test_game_prints_reaction(self):
        from advent.game import Game
        ctx = make_ctx()
        add_actor(ctx.world, Actor("mara", "Mara", "An archivist."), ctx.player.location)
        set_reaction(ctx.world, "mara", "look", "Nosy, aren't you?")
        g = Game(ctx.world, ctx.player)
        self.assertIn("Mara: Nosy, aren't you?", g.submit("look"))
        self.assertNotIn("Mara:", g.submit("inventory"))


if __name__ == "__main__":
    unittest.main()
