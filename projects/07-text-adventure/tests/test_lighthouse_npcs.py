"""Tests for the Lighthouse Keeper NPCs (task 15.4)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "lighthouse"))
import puzzles  # noqa: E402
from advent import dialogue_trees  # noqa: E402

TO_TOWER = ["n", "n"]


def at_tower(*cmds):
    g = puzzles.build_game()
    g.start()
    g.ctx.player.location = "bell_tower"
    out = [g.submit(c) for c in cmds]
    return g, "\n".join(out)


class MarenTests(unittest.TestCase):
    def test_tree_installed_and_valid(self):
        g = puzzles.build_game()
        self.assertTrue(dialogue_trees.has_tree(g.ctx.world, "maren"))

    def test_story_branch_sets_flag(self):
        g, out = at_tower("talk to maren", "choose 1")
        self.assertIn("broken", out)
        self.assertTrue(dialogue_trees.flag_set(g.ctx.world, "maren_story"))

    def test_lamp_then_oil_branch(self):
        g, out = at_tower("talk to maren", "choose 2", "choose 1")
        self.assertIn("oil store", out)
        self.assertTrue(dialogue_trees.flag_set(g.ctx.world, "maren_oil_tip"))

    def test_conversation_can_end(self):
        g, out = at_tower("talk to maren", "choose 4")
        self.assertIn("conversation ends", out)
        self.assertFalse(dialogue_trees.in_conversation(g.ctx.world))

    def test_ask_topic(self):
        g, out = at_tower("ask maren about the flare")
        self.assertIn("roost", out)

    def test_gift_oilskin_warms_her(self):
        g = puzzles.build_game()
        g.start()
        g.ctx.player.inventory.append("oilskin")
        g.ctx.world.item_location["oilskin"] = None
        g.ctx.player.location = "bell_tower"
        out = g.submit("give oilskin to maren")
        self.assertIn("steadier", out)
        self.assertIn("maren_warm", g.ctx.world.flags_set)


class PipTests(unittest.TestCase):
    def give_player(self, g, *ids):
        for i in ids:
            g.ctx.player.inventory.append(i)
            g.ctx.world.item_location[i] = None

    def test_no_theft_without_shiny(self):
        g = puzzles.build_game()
        g.start()
        out = g.submit("look") + g.submit("look") + g.submit("look")
        self.assertNotIn("snatches", out)

    def test_steals_on_second_turn(self):
        g = puzzles.build_game()
        g.start()
        self.give_player(g, "wick")
        first = g.submit("look")
        self.assertIn("edges closer", first)
        second = g.submit("look")
        self.assertIn("snatches your brass lamp wick", second)
        self.assertFalse(g.ctx.player.carrying("wick"))
        self.assertEqual(g.ctx.world.item_location["wick"], "bell_tower")

    def test_leaving_resets_watch(self):
        g = puzzles.build_game()
        g.start()
        self.give_player(g, "wick")
        g.submit("look")
        g.submit("n")
        self.assertTrue(g.ctx.player.carrying("wick"))

    def test_lifebuoy_makes_friend(self):
        g = puzzles.build_game()
        g.start()
        self.give_player(g, "lifebuoy", "wick")
        out = g.submit("give lifebuoy to pip")
        self.assertIn("friend", out)
        out = g.submit("look") + g.submit("look") + g.submit("look")
        self.assertNotIn("snatches", out)
        self.assertTrue(g.ctx.player.carrying("wick"))

    def test_pip_refuses_to_keep_wick(self):
        g = puzzles.build_game()
        g.start()
        self.give_player(g, "wick")
        out = g.submit("give wick to pip")
        self.assertIn("snatch it back", out)
        self.assertTrue(g.ctx.player.carrying("wick"))


if __name__ == "__main__":
    unittest.main()
