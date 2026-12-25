import unittest

from advent import codelocks, scoring
from advent.codelocks import CodeLock
from advent import Direction
from advent.doors import Door, attach_door
from advent.verbs import registry
from tests.test_verbs import make_ctx


class CodeLockTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.door = Door("vault", "iron door", "A heavy iron door.", locked=True)
        attach_door(self.ctx.world, "hall", Direction.EAST, self.door)
        codelocks.add_lock(self.ctx, CodeLock("keypad", "brass keypad", "hall", "314", door="iron door"))

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_spaced_digits_solve_and_unlock(self):
        out = self.run_("dial 3 1 4 on keypad")
        self.assertIn("springs open", out)
        self.assertFalse(self.door.locked)

    def test_with_form(self):
        self.assertIn("springs open", self.run_("dial keypad with 314"))

    def test_wrong_code_feedback(self):
        out = self.run_("dial 3 9 9 on keypad")
        self.assertIn("1 digit feels right", out)
        self.assertTrue(self.door.locked)

    def test_wrong_length(self):
        self.assertIn("exactly 3 digits", self.run_("dial 31 on keypad"))

    def test_jam_after_max_tries(self):
        for _ in range(4):
            self.run_("dial 000 on keypad")
        self.assertIn("jams", self.run_("dial 000 on keypad"))
        self.assertIn("jammed", self.run_("dial 314 on keypad"))
        self.ctx.player.moves += 3
        self.assertIn("springs open", self.run_("dial 314 on keypad"))

    def test_already_solved(self):
        self.run_("dial 314 on keypad")
        self.assertIn("already open", self.run_("dial 314 on keypad"))

    def test_single_lock_needs_no_target(self):
        self.assertIn("springs open", self.run_("dial 314"))

    def test_missing_target_and_noun(self):
        self.assertIn("see no", self.run_("dial 314 on safe"))
        self.assertIn("What do you want to dial", self.run_("dial"))
        self.assertIn("What code", self.run_("dial keypad"))

    def test_award_on_solve(self):
        scoring.declare(self.ctx, "keypad", 15, "cracked the keypad")
        self.assertIn("up by 15", self.run_("dial 314 on keypad"))
        self.assertEqual(self.ctx.player.score, 15)

    def test_validation(self):
        with self.assertRaises(ValueError):
            CodeLock("x", "x", "hall", "ab")
        with self.assertRaises(ValueError):
            codelocks.add_lock(self.ctx, CodeLock("keypad", "k", "hall", "1"))

    def test_no_feedback_mode(self):
        codelocks.add_lock(self.ctx, CodeLock("dial2", "steel dial", "hall", "99", feedback=False))
        self.assertNotIn("feel", self.run_("dial 11 on steel dial"))

    def test_extract_digits(self):
        self.assertEqual(codelocks.extract_digits("3-1 4"), "314")


if __name__ == "__main__":
    unittest.main()
