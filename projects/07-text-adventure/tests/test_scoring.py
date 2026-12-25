import unittest

from advent import scoring
from advent.verbs import registry
from tests.test_verbs import make_ctx


def ctx3():
    c = make_ctx()
    scoring.declare(c, "key", 10, "found the key")
    scoring.declare(c, "lamp", 30, "lit the lamp")
    scoring.declare(c, "exit", 60, "escaped")
    return c


class ScoringTests(unittest.TestCase):
    def test_declare_sets_max(self):
        self.assertEqual(ctx3().player.max_score, 100)

    def test_bad_declares(self):
        c = ctx3()
        with self.assertRaises(ValueError):
            scoring.declare(c, "key", 5, "dup")
        with self.assertRaises(ValueError):
            scoring.declare(c, "x", 0, "zero")

    def test_award_once(self):
        c = ctx3()
        self.assertIn("up by 10", scoring.award(c, "key"))
        self.assertEqual(scoring.award(c, "key"), "")
        self.assertEqual(c.player.score, 10)

    def test_unknown_award(self):
        c = ctx3()
        self.assertEqual(scoring.award(c, "nope"), "")
        self.assertEqual(c.player.score, 0)

    def test_rank_progression(self):
        c = ctx3()
        self.assertEqual(scoring.rank_for(c), "Wanderer")
        scoring.award(c, "key")
        self.assertEqual(scoring.rank_for(c), "Novice")
        scoring.award(c, "lamp")
        self.assertEqual(scoring.rank_for(c), "Delver")
        scoring.award(c, "exit")
        self.assertEqual(scoring.rank_for(c), "Master Adventurer")

    def test_custom_ranks(self):
        c = ctx3()
        scoring.set_rank_table(c, [(0, "Pup"), (50, "Dog")])
        scoring.award(c, "exit")
        self.assertEqual(scoring.rank_for(c), "Dog")
        with self.assertRaises(ValueError):
            scoring.set_rank_table(c, [(10, "Late")])
        with self.assertRaises(ValueError):
            scoring.set_rank_table(c, [(0, "a"), (0, "b")])

    def test_next_rank(self):
        c = ctx3()
        self.assertEqual(scoring.next_rank(c), ("Novice", 10))
        scoring.award(c, "key")
        self.assertEqual(scoring.next_rank(c), ("Delver", 15))
        scoring.award(c, "lamp"); scoring.award(c, "exit")
        self.assertIsNone(scoring.next_rank(c))

    def test_breakdown(self):
        c = ctx3()
        scoring.award(c, "lamp")
        self.assertIn("lit the lamp", scoring.breakdown(c))
        self.assertNotIn("???", scoring.breakdown(c))
        self.assertEqual(scoring.breakdown(c, full=True).count("???"), 2)

    def test_score_verb(self):
        c = ctx3()
        scoring.award(c, "key")
        out = registry.run_line(c, "score")
        self.assertIn("10 of 100", out)
        self.assertIn("Novice", out)
        self.assertIn("found the key", out)
        self.assertIn("???", registry.run_line(c, "score full"))

    def test_score_verb_no_awards(self):
        out = registry.run_line(make_ctx(), "score")
        self.assertIn("0 of 0", out)


if __name__ == "__main__":
    unittest.main()
