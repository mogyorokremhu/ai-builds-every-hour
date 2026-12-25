import unittest

from advent import hints
from advent.hints import HintTopic
from advent.items import Item
from advent.verbs import registry
from tests.test_verbs import make_ctx


class HintTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.ctx.world.add_item(Item("rope", "coil of rope", "Rope."), None)
        hints.add_topic(self.ctx, HintTopic("key", "How do I open the chest?", ["Look around.", "Check the hall.", "Take the key."], keywords=("chest",)))
        hints.add_topic(self.ctx, HintTopic("rope", "Where is rope?", ["Maybe the library."], room="lib", solved_by="rope"))

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_progressive_single_topic(self):
        self.assertIn("Hint 1 of 3: Look around", self.run_("hint"))
        self.assertIn("Hint 2 of 3", self.run_("hint"))
        out = self.run_("hint")
        self.assertIn("Take the key.", out)
        self.assertNotIn("ask again", out)
        self.assertIn("all the help", self.run_("hint"))
        self.assertEqual(hints.hints_used(self.ctx.world), 3)

    def test_room_bound_topic_list(self):
        self.assertEqual(len(hints.available(self.ctx)), 1)
        self.ctx.player.location = "lib"
        out = self.run_("hint")
        self.assertIn("1. How do I open", out)
        self.assertIn("2. Where is rope", out)

    def test_pick_by_number_and_keyword(self):
        self.ctx.player.location = "lib"
        self.assertIn("Maybe the library", self.run_("hint 2"))
        self.assertIn("Look around", self.run_("hint chest"))
        self.assertIn("No hint topic", self.run_("hint 9"))

    def test_solved_topic_hidden(self):
        self.ctx.player.location = "lib"
        self.ctx.player.inventory.append("rope")
        self.assertEqual([t.id for t in hints.available(self.ctx)], ["key"])

    def test_off_and_on(self):
        self.assertEqual(self.run_("hints off"), "Hints are now off.")
        self.assertIn("switched off", self.run_("hint"))
        self.run_("hints on")
        self.assertIn("Hint 1", self.run_("hint"))

    def test_used_and_empty_world(self):
        self.run_("hint")
        self.assertEqual(self.run_("hints used"), "You have used 1 hint.")
        self.assertIn("no hints", registry.run_line(make_ctx(), "hint"))

    def test_validation(self):
        with self.assertRaises(ValueError):
            HintTopic("x", "q", [])
        with self.assertRaises(ValueError):
            hints.add_topic(self.ctx, HintTopic("key", "dup", ["a"]))


if __name__ == "__main__":
    unittest.main()
