import unittest

from advent.actors import Actor, add_actor, move_actor
from advent.dialogue_trees import add_tree, flag_set, in_conversation
from advent.verbs import registry
from tests.test_verbs import make_ctx

TREE = {
    "start": {"text": "Mara: \"Need something?\"",
              "choices": [("Who are you?", "who"), ("The vault.", "vault"), ("Nothing.", None)]},
    "who": {"text": "Mara: \"The archivist.\"", "choices": [("Back.", "start")]},
    "vault": {"text": "Mara: \"Bring the old key.\"", "sets": ["knows_vault"], "choices": []},
}


class TreeTests(unittest.TestCase):
    def setUp(self):
        import advent.game  # noqa: F401
        self.ctx = make_ctx()
        self.w = self.ctx.world
        add_actor(self.w, Actor("mara", "Mara Vell", "An archivist."), "hall")
        add_tree(self.w, "mara", TREE)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_talk_opens_tree(self):
        out = self.run_("talk to mara")
        self.assertIn("1. Who are you?", out)
        self.assertIn("3. Nothing.", out)
        self.assertTrue(in_conversation(self.w))

    def test_choose_branch_and_back(self):
        self.run_("talk to mara")
        self.assertIn("archivist", self.run_("choose 1"))
        self.assertIn("Need something", self.run_("choose 1"))

    def test_flag_and_terminal_node(self):
        self.run_("talk to mara")
        out = self.run_("choose 2")
        self.assertIn("old key", out)
        self.assertTrue(flag_set(self.w, "knows_vault"))
        self.assertFalse(in_conversation(self.w))

    def test_goodbye_choice_ends(self):
        self.run_("talk to mara")
        self.assertIn("conversation ends", self.run_("choose 3"))
        self.assertFalse(in_conversation(self.w))

    def test_bad_number_and_no_conversation(self):
        self.assertIn("aren't in a conversation", self.run_("choose 1"))
        self.run_("talk to mara")
        self.assertIn("1 to 3", self.run_("choose 9"))
        self.assertIn("1 to 3", self.run_("choose"))

    def test_leave_and_walk_away(self):
        self.run_("talk to mara")
        self.assertIn("end the conversation", self.run_("leave"))
        self.run_("talk to mara")
        move_actor(self.w, "mara", "lib")
        self.assertIn("no longer here", self.run_("choose 1"))

    def test_bad_tree_rejected(self):
        with self.assertRaises(ValueError):
            add_tree(self.w, "mara", {"start": {"text": "x", "choices": [("a", "nope")]}})
        with self.assertRaises(ValueError):
            add_tree(self.w, "mara", {"a": {"text": "x"}})


if __name__ == "__main__":
    unittest.main()
