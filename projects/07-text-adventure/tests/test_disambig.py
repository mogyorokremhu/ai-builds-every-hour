import unittest

from advent.items import Item
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_look  # noqa: F401
from advent import disambig
from tests.test_verbs import make_ctx


class DisambigTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        w = self.ctx.world
        w.items.pop("key")  # the fixture's own brass key
        w.item_location.pop("key")
        w.add_item(Item("k1", "old brass key", "A brass key."), self.ctx.player.location)
        w.add_item(Item("k2", "iron key", "An iron key."), self.ctx.player.location)
        w.add_item(Item("lantern", "oil lantern", "A lantern."), self.ctx.player.location)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_question_two(self):
        self.assertEqual(self.run_("take key"), "Which do you mean, the old brass key or the iron key?")

    def test_question_three(self):
        self.ctx.world.add_item(Item("k3", "silver key", "A key."), self.ctx.player.location)
        self.assertIn("the iron key, or the silver key?", self.run_("take key"))

    def test_unique_phrase_no_question(self):
        self.assertTrue(self.run_("take brass key").startswith("Taken"))
        self.assertTrue(self.run_("take lantern").startswith("Taken"))

    def test_answer_by_adjective(self):
        self.run_("take key")
        self.assertEqual(self.run_("iron"), "Taken: iron key.")
        self.assertTrue(self.ctx.player.carrying("k2"))
        self.assertIsNone(self.ctx.pending_disambig)

    def test_answer_with_filler_words(self):
        self.run_("examine key")
        self.assertEqual(self.run_("the brass one"), "A brass key.")

    def test_answer_by_ordinal(self):
        self.run_("take key")
        self.assertEqual(self.run_("second"), "Taken: iron key.")

    def test_other_input_cancels(self):
        self.run_("take key")
        self.run_("take lantern")
        self.assertIsNone(self.ctx.pending_disambig)
        self.assertTrue(self.ctx.player.carrying("lantern"))
        self.assertFalse(self.ctx.player.carrying("k1"))

    def test_unclear_answer_cancels(self):
        self.run_("take key")
        self.assertNotIn("Taken", self.run_("banana"))
        self.assertIsNone(self.ctx.pending_disambig)

    def test_take_all_not_ambiguous(self):
        self.assertIn("old brass key: Taken", self.run_("take all"))

    def test_choose_out_of_range(self):
        self.run_("take key")
        self.assertIsNone(disambig.choose(self.ctx, "third"))

    def test_again_repeats_resolved_line(self):
        self.run_("take key")
        self.run_("iron")
        self.assertEqual(self.ctx.last_line, "take iron key")


if __name__ == "__main__":
    unittest.main()
