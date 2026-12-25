import unittest

from advent import typo
from advent.verbs import registry
import advent.verbs_take, advent.verbs_go  # noqa: F401
from tests.test_verbs import make_ctx


class ClosestTests(unittest.TestCase):
    def test_transposition(self):
        self.assertEqual(typo.closest("tkae", ["take", "drop"]), "take")

    def test_missing_letter(self):
        self.assertEqual(typo.closest("inventry", ["inventory", "go"]), "inventory")

    def test_nothing_close(self):
        self.assertIsNone(typo.closest("xylophone", ["take", "drop"]))

    def test_too_short(self):
        self.assertIsNone(typo.closest("ta", ["take"]))

    def test_transposed_helper(self):
        self.assertTrue(typo._transposed("abcd", "abdc"))
        self.assertFalse(typo._transposed("abcd", "abcd"))
        self.assertFalse(typo._transposed("abcd", "dcba"))

    def test_case_insensitive(self):
        self.assertEqual(typo.closest("TKAE", ["take"]), "take")


class HintTests(unittest.TestCase):
    def test_verb_hint(self):
        self.assertIn("Did you mean 'take'?", typo.verb_hint("tkae", ["take"]))

    def test_verb_hint_synonym(self):
        self.assertEqual(typo.suggest_verb("gran", []), "grab")

    def test_no_hint(self):
        self.assertEqual(typo.verb_hint("zzzzzz", ["take"]), "")

    def test_noun_suggest(self):
        self.assertEqual(typo.suggest_noun(make_ctx(), "lmap"), "lamp")

    def test_noun_hint_none(self):
        self.assertEqual(typo.noun_hint(make_ctx(), "dragon"), "")


class IntegrationTests(unittest.TestCase):
    def test_typo_verb_in_game(self):
        out = registry.run_line(make_ctx(), "tkae key")
        self.assertIn("Did you mean 'take'?", out)

    def test_typo_noun_in_game(self):
        out = registry.run_line(make_ctx(), "take kye")
        self.assertIn("Did you mean 'key'?", out)

    def test_plain_unknown_verb_unchanged(self):
        out = registry.run_line(make_ctx(), "dance")
        self.assertNotIn("Did you mean", out)


if __name__ == "__main__":
    unittest.main()
