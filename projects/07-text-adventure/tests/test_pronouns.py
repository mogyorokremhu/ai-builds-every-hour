import unittest

from advent.items import Item
from advent.parser import Command
from advent.verbs import registry
import advent.verbs_take  # noqa: F401
import advent.verbs_look  # noqa: F401
from advent import pronouns
from tests.test_verbs import make_ctx


class PronounTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.ctx.world.add_item(Item("coin", "gold coin", "A coin."), self.ctx.player.location)

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_take_then_drop_it(self):
        self.run_("take brass key")
        self.assertTrue(self.ctx.player.carrying("key"))
        self.run_("drop it")
        self.assertFalse(self.ctx.player.carrying("key"))

    def test_examine_it(self):
        self.run_("examine coin")
        self.assertEqual(self.run_("examine it"), "A coin.")

    def test_no_referent(self):
        self.assertEqual(self.run_("take it"), "I'm not sure what 'it' refers to.")

    def test_referent_updates(self):
        self.run_("take coin")
        self.run_("take brass key")
        self.run_("drop it")
        self.assertTrue(self.ctx.player.carrying("coin"))
        self.assertFalse(self.ctx.player.carrying("key"))

    def test_them_with_many(self):
        self.ctx.last_things = ["key", "coin"]
        out = self.run_("take them")
        self.assertTrue(self.ctx.player.carrying("key"))
        self.assertTrue(self.ctx.player.carrying("coin"))
        self.assertIn("brass key: Taken", out)

    def test_them_single(self):
        self.run_("examine coin")
        self.assertEqual(self.run_("take them"), "Taken: gold coin.")

    def test_pronoun_not_remembered(self):
        self.run_("examine coin")
        self.run_("examine it")
        self.assertEqual(self.ctx.last_things, ["coin"])

    def test_expand_plain(self):
        cmd = Command("take", "coin")
        self.assertEqual(pronouns.expand(self.ctx, cmd), [cmd])

    def test_uses_pronoun(self):
        self.assertTrue(pronouns.uses_pronoun(Command("put", "key", "in", "it")))
        self.assertFalse(pronouns.uses_pronoun(Command("put", "key", "in", "box")))

    def test_indirect_pronoun(self):
        self.ctx.last_things = ["coin"]
        cmds = pronouns.expand(self.ctx, Command("give", "key", "to", "it"))
        self.assertEqual(cmds[0].indirect, "gold coin")


if __name__ == "__main__":
    unittest.main()
