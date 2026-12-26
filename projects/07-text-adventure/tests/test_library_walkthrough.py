"""Full winning playthrough of The Sunken Library to the Keeper of Tides ending (task 17.6)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "library"))
import lib_endings as le  # noqa: E402

TO_COAT = ["take matchbook", "n", "w", "take wick from coat", "e", "e"]
TO_BOOK = ["e", "take ledger", "d", "take book", "u", "w"]
GHOST = ["give book to ysolde"]
BELL = ["u", "ring bell", "d"]
TO_STACKS = ["w", "light match", "d", "d", "search"]
LANTERN = ["s", "take lantern", "say fathom", "fit wick", "fill lantern", "light lantern"]
DIVE = ["n", "w", "d", "take codex from case"]
HOME = ["u", "e", "u", "u", "s", "give codex to ferryman"]

WALKTHROUGH = TO_COAT + TO_BOOK + GHOST + BELL + TO_STACKS + LANTERN + DIVE + HOME


def play(script):
    g = le.build_game()
    g.start()
    out = "\n".join(g.submit(c) for c in script)
    return g, out


class WalkthroughTests(unittest.TestCase):
    def test_full_walkthrough_is_keeper_of_tides_with_100_points(self):
        g, out = play(WALKTHROUGH)
        self.assertIn("KEEPER OF TIDES", out)
        self.assertEqual(le.ending_of(g.ctx.world), "keeper_of_tides")
        self.assertTrue(g.finished)
        self.assertEqual(g.ctx.player.score, 100)

    def test_walkthrough_beats_the_tide(self):
        g, out = play(WALKTHROUGH)
        self.assertNotIn("DROWNED", out)
        self.assertLess(len(WALKTHROUGH), le.BASE_LIMIT + le.BELL_BONUS + 20)

    def test_skipping_the_ghost_gives_salvager_for_less(self):
        script = [c for c in WALKTHROUGH if c not in ("give book to ysolde",)]
        g, out = play(script)
        self.assertIn("SALVAGER", out)
        self.assertEqual(g.ctx.player.score, 100 - 15)

    def test_dive_needs_the_lit_lantern(self):
        g, out = play(TO_COAT + TO_STACKS + ["w", "d"])
        self.assertIn("diving blind", out)
        self.assertNotEqual(g.ctx.player.location, "sunken_vault")

    def test_no_ending_before_codex_reaches_ferryman(self):
        g, _ = play(WALKTHROUGH[:-1])
        self.assertFalse(g.finished)
        self.assertIn("codex", g.ctx.player.inventory)

    def test_walkthrough_visits_all_three_puzzle_areas(self):
        seen = set()
        g = le.build_game()
        g.start()
        for c in WALKTHROUGH:
            g.submit(c)
            seen.add(g.ctx.player.location)
        for room in ("bindery", "lamp_vault", "sunken_vault", "belltower", "reading_hall"):
            self.assertIn(room, seen)


if __name__ == "__main__":
    unittest.main()
