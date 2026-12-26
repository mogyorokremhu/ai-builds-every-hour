"""Tests for the Sunken Library endings (task 17.5)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "worlds" / "library"))
import lib_endings as le  # noqa: E402


def game_at(room, carry=(), flags=()):
    g = le.build_game()
    g.start()
    g.ctx.player.location = room
    for iid in carry:
        g.ctx.world.item_location[iid] = None
        g.ctx.player.inventory.append(iid)
    g.ctx.world.__dict__.setdefault("flags_set", set()).update(flags)
    return g


def run(g, *cmds):
    return "\n".join(g.submit(c) for c in cmds)


class EndingTests(unittest.TestCase):
    def test_max_score_is_100(self):
        self.assertEqual(game_at("shore").ctx.player.max_score, 100)

    def test_keeper_of_tides(self):
        g = game_at("shore", carry=["codex"], flags=["ysolde_rest"])
        out = run(g, "give codex to ferryman")
        self.assertIn("KEEPER OF TIDES", out)
        self.assertEqual(le.ending_of(g.ctx.world), "keeper_of_tides")
        self.assertTrue(g.finished)

    def test_salvager_without_rest(self):
        g = game_at("shore", carry=["codex"])
        out = run(g, "give codex to ferryman")
        self.assertIn("SALVAGER", out)
        self.assertEqual(le.ending_of(g.ctx.world), "salvager")

    def test_keeper_scores_more_than_salvager(self):
        a = game_at("shore", carry=["codex"], flags=["ysolde_rest"])
        b = game_at("shore", carry=["codex"])
        run(a, "give codex to ferryman")
        run(b, "give codex to ferryman")
        self.assertGreater(a.ctx.player.score, b.ctx.player.score)

    def test_ferryman_ignores_other_gifts(self):
        g = game_at("shore", carry=["brass_tag"])
        out = run(g, "give tag to ferryman")
        self.assertIn("declines", out)
        self.assertFalse(g.finished)

    def test_taking_codex_pays_once(self):
        g = game_at("shore", carry=["codex"])
        run(g, "look")
        s = g.ctx.player.score
        run(g, "look")
        self.assertEqual(g.ctx.player.score, s)
        self.assertGreaterEqual(s, 20)


class TideTests(unittest.TestCase):
    def test_tide_counts_only_in_lower_rooms(self):
        g = game_at("atrium")
        run(g, "look", "look")
        self.assertEqual(le.tide_turns(g.ctx.world), 0)
        g.ctx.player.location = "stacks_lower"
        run(g, "look")
        self.assertEqual(le.tide_turns(g.ctx.world), 1)

    def test_drowned_at_limit(self):
        g = game_at("stacks_lower")
        out = run(g, *["wait"] * le.BASE_LIMIT)
        self.assertIn("DROWNED", out)
        self.assertEqual(le.ending_of(g.ctx.world), "drowned")
        self.assertTrue(g.finished)
        self.assertLessEqual(g.ctx.player.score, 5)

    def test_warning_before_drowning(self):
        g = game_at("stacks_lower")
        out = run(g, *["wait"] * (le.BASE_LIMIT - le.WARNING_LEAD))
        self.assertIn("pour down the stairwell", out)
        self.assertFalse(g.finished)

    def test_bell_extends_limit_and_scores(self):
        g = game_at("belltower")
        out = run(g, "ring bell")
        self.assertIn("tolls", out)
        self.assertEqual(le.tide_limit(g.ctx.world), le.BASE_LIMIT + le.BELL_BONUS)
        self.assertEqual(g.ctx.player.score, 10)

    def test_bell_only_once(self):
        g = game_at("belltower")
        run(g, "ring bell")
        out = run(g, "ring bell")
        self.assertIn("heard it already", out)
        self.assertEqual(le.tide_limit(g.ctx.world), le.BASE_LIMIT + le.BELL_BONUS)

    def test_ring_elsewhere(self):
        g = game_at("atrium")
        self.assertIn("no bell", run(g, "ring bell"))

    def test_bell_survives_longer(self):
        g = game_at("belltower")
        run(g, "ring bell")
        g.ctx.player.location = "stacks_lower"
        run(g, *["wait"] * le.BASE_LIMIT)
        self.assertFalse(g.finished)

    def test_no_more_input_after_ending(self):
        g = game_at("shore", carry=["codex"])
        run(g, "give codex to ferryman")
        self.assertEqual(g.submit("look"), "")

    def test_texts_cover_endings(self):
        for e in ("keeper_of_tides", "salvager", "drowned"):
            self.assertIn(e, le.TEXTS)


if __name__ == "__main__":
    unittest.main()
