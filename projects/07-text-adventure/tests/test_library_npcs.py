"""Tests for Ysolde's dialogue and the overdue-book gift (task 17.4)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "library"))
import lib_npcs as ln  # noqa: E402
from advent import dialogue_trees, gifts  # noqa: E402


def at_hall(*cmds, carry=()):
    g = ln.build_game()
    g.start()
    g.ctx.player.location = "reading_hall"
    for iid in carry:
        g.ctx.world.item_location[iid] = None
        g.ctx.player.inventory.append(iid)
    out = [g.submit(c) for c in cmds]
    return g, "\n".join(out)


class TreeTests(unittest.TestCase):
    def test_tree_valid(self):
        g = ln.build_game()
        self.assertTrue(dialogue_trees.has_tree(g.ctx.world, "ysolde"))

    def test_greets_with_choices(self):
        g, out = at_hall("talk to ysolde")
        self.assertIn("1. What happened", out)

    def test_flood_branch(self):
        g, out = at_hall("talk to ysolde", "choose 1")
        self.assertIn("river rose", out)
        self.assertTrue(dialogue_trees.flag_set(g.ctx.world, "ysolde_flood"))

    def test_last_day_reveals_book(self):
        g, out = at_hall("talk to ysolde", "choose 1", "choose 1")
        self.assertIn("1923", out)
        self.assertTrue(dialogue_trees.flag_set(g.ctx.world, "ysolde_book_known"))

    def test_book_hint_points_to_bindery(self):
        g, out = at_hall("talk to ysolde", "choose 1", "choose 1", "choose 1")
        self.assertIn("bindery", out)

    def test_vault_branch_can_end(self):
        g, out = at_hall("talk to ysolde", "choose 3", "choose 2")
        self.assertIn("conversation ends", out)
        self.assertFalse(dialogue_trees.in_conversation(g.ctx.world))

    def test_every_node_reachable(self):
        seen, todo = set(), ["start"]
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            todo += [t for _, t in ln.YSOLDE_TREE[n]["choices"] if t]
        self.assertEqual(seen, set(ln.YSOLDE_TREE))


class TopicTests(unittest.TestCase):
    def test_ask_about_codex(self):
        g, out = at_hall("ask ysolde about codex")
        self.assertIn("Bronze clasps", out)

    def test_ask_about_overdue(self):
        g, out = at_hall("ask ysolde about overdue")
        self.assertIn("overdue", out)


class GiftTests(unittest.TestCase):
    def test_give_book_sets_rest(self):
        g, out = at_hall("give overdue book to ysolde", carry=["overdue_book"])
        self.assertIn("fine is forgiven", out)
        self.assertIn("ysolde_rest", gifts.flags_set(g.ctx.world))

    def test_give_book_hands_over_key(self):
        g, out = at_hall("give overdue book to ysolde", carry=["overdue_book"])
        self.assertIn("green fish-shaped key", out)
        self.assertTrue(g.ctx.player.carrying("pool_key"))

    def test_key_given_only_once(self):
        g, out = at_hall("give overdue book to ysolde", "drop key", "wait", carry=["overdue_book"])
        self.assertEqual(out.count("green fish-shaped key"), 1)
        self.assertFalse(g.ctx.player.carrying("pool_key"))

    def test_key_not_duplicated_if_held(self):
        g, out = at_hall("give book to ysolde", carry=["overdue_book", "pool_key"])
        self.assertNotIn("slips a green", out)
        self.assertEqual(g.ctx.player.inventory.count("pool_key"), 1)

    def test_show_book_is_refused_politely(self):
        g, out = at_hall("show overdue book to ysolde", carry=["overdue_book"])
        self.assertIn("Give it", out)
        self.assertNotIn("ysolde_rest", gifts.flags_set(g.ctx.world))

    def test_show_codex_sets_flag(self):
        g, out = at_hall("show codex to ysolde", carry=["codex"])
        self.assertIn("ysolde_saw_codex", gifts.flags_set(g.ctx.world))

    def test_other_gift_declined(self):
        g, out = at_hall("give matchbook to ysolde", carry=["matchbook"])
        self.assertIn("declines", out)
        self.assertTrue(g.ctx.player.carrying("matchbook"))


if __name__ == "__main__":
    unittest.main()
