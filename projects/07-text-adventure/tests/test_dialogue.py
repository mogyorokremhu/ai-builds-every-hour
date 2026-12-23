import unittest

from advent.actors import Actor, add_actor, move_actor
from advent.darkness import set_dark
from advent.dialogue import answer, set_topic, topics_of
from advent.verbs import registry
from tests.test_verbs import make_ctx


class DialogueTests(unittest.TestCase):
    def setUp(self):
        import advent.game  # noqa: F401
        self.ctx = make_ctx()
        self.w = self.ctx.world
        self.mara = add_actor(self.w, Actor("mara", "Mara Vell", "An archivist.", ("archivist",),
                                            greeting="Mara looks up from her ledger."), "hall")
        set_topic(self.w, "mara", "key", "\"The key? Ask the cellar.\"")
        set_topic(self.w, "mara", "old key", "\"The old key opens the vault.\"")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_talk_greeting_then_listens(self):
        out = self.run_("talk to mara")
        self.assertIn("looks up from her ledger", out)
        self.assertIn("key, old key", out)
        self.assertIn("listens", self.run_("talk to mara"))

    def test_ask_about_topic(self):
        self.assertIn("Ask the cellar", self.run_("ask mara about the key"))

    def test_longest_topic_wins(self):
        self.assertIn("opens the vault", self.run_("ask mara about the old key"))

    def test_unknown_topic_shrug(self):
        self.assertIn("shrugs", self.run_("ask mara about dragons"))

    def test_missing_pieces(self):
        self.assertIn("talk to", self.run_("talk").lower())
        self.assertTrue(self.run_("ask"))
        self.assertIn("about what", self.run_("ask mara"))
        self.assertIn("don't see anyone", self.run_("talk to tom"))

    def test_absent_actor_and_dark(self):
        move_actor(self.w, "mara", "lib")
        self.assertIn("don't see anyone", self.run_("ask mara about key"))
        move_actor(self.w, "mara", "hall")
        set_dark(self.w, "hall")
        self.assertIn("too dark", self.run_("talk to mara"))

    def test_helpers(self):
        self.assertEqual(topics_of(self.w, "mara"), ["key", "old key"])
        self.assertEqual(topics_of(self.w, "nobody"), [])
        self.assertIn("shrugs", answer(self.w, self.mara, ""))


if __name__ == "__main__":
    unittest.main()
