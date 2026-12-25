"""Tests for the Clockwork Manor puzzle chain (task 16.3)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "clockwork"))
import cw_puzzles as puzzles  # noqa: E402

TO_LIBRARY = ["n", "w"]
TO_CELLAR = ["n", "e", "d"]
TO_BELFRY = ["n", "u", "u", "u", "u"]


def play(*chunks):
    g = puzzles.build_game()
    return g, g.run_script([x for c in chunks for x in c])


class BookcaseTests(unittest.TestCase):
    def test_workshop_hidden_at_first(self):
        g, out = play(TO_LIBRARY, ["n"])
        self.assertEqual(g.ctx.player.location, "library")

    def test_right_order_opens_bookcase(self):
        g, out = play(TO_LIBRARY, ["pull green book", "pull red book", "pull blue book", "n"])
        self.assertIn("slides aside", out)
        self.assertEqual(g.ctx.player.location, "workshop")
        self.assertEqual(g.ctx.player.score, 10)

    def test_wrong_order_resets(self):
        g, out = play(TO_LIBRARY, ["pull red book"])
        self.assertIn("springs back", out)
        self.assertEqual(puzzles._pulled(g.ctx.world), [])

    def test_reset_then_correct_still_works(self):
        g, out = play(TO_LIBRARY, ["pull blue book", "pull 1893", "pull 1907", "pull 1921", "n"])
        self.assertEqual(g.ctx.player.location, "workshop")

    def test_repeat_pull_after_open(self):
        g, out = play(TO_LIBRARY, ["pull 1893", "pull 1907", "pull 1921", "pull 1893"])
        self.assertIn("already slid aside", out)


class GearLeverTests(unittest.TestCase):
    def test_levers_start_down(self):
        g, out = play(TO_CELLAR, ["levers"])
        self.assertEqual(out.count("lever: down"), 3)

    def test_linked_levers_move_together(self):
        g, out = play(TO_CELLAR, ["pull left lever"])
        w = g.ctx.world
        states = [w.levers[i].state for i in ("lever_a", "lever_b", "lever_c")]
        self.assertEqual(states, [1, 1, 1])

    def test_solution_unlocks_hatch(self):
        # a pulls a,b,c up; pulling b then moves b,c down; c finally set up again
        g, out = play(TO_CELLAR, ["pull left lever", "pull middle lever", "pull right lever"])
        w = g.ctx.world
        states = [w.levers[i].state for i in ("lever_a", "lever_b", "lever_c")]
        self.assertEqual(states, [1, 0, 1])
        self.assertFalse(w.items["drive_hatch"].locked)
        self.assertEqual(g.ctx.player.score, 15)

    def test_breaking_pattern_relocks(self):
        g, out = play(TO_CELLAR, ["pull left lever", "pull middle lever", "pull right lever", "pull right lever"])
        self.assertTrue(g.ctx.world.items["drive_hatch"].locked)

    def test_hatch_blocks_until_engaged(self):
        g, out = play(["n", "u", "u", "u", "u", "u"])
        self.assertEqual(g.ctx.player.location, "belfry")


if __name__ == "__main__":
    unittest.main()
