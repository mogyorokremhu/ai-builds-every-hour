import unittest

from advent.scripthooks import ScriptHooks
from advent.verbs import registry, Context
from advent import verbs_take, verbs_go, verbs_look  # noqa: F401
from test_player import make

SRC = '''on take lamp:
    say "The lamp hums."
    inc grabs
on drop lamp:
    say "Clunk."
on enter b:
    say "Room B welcomes you."
on exit a:
    say "Goodbye, A."
on take:
    score 1
'''


class HookTests(unittest.TestCase):
    def setUp(self):
        self.w, self.p = make()
        self.ctx = Context(self.w, self.p)
        self.ctx.script = ScriptHooks(self.ctx, SRC)
        self.ctx.script.store.set("grabs", 0)

    def test_take_fires_noun_and_generic_rules(self):
        out = registry.run_line(self.ctx, "take lamp")
        self.assertIn("The lamp hums.", out)
        self.assertEqual(self.p.score, 1)
        self.assertEqual(self.ctx.script.store.get("grabs"), 1)

    def test_drop_fires(self):
        registry.run_line(self.ctx, "take lamp")
        out = registry.run_line(self.ctx, "drop lamp")
        self.assertIn("Clunk.", out)

    def test_no_rules_no_change(self):
        self.ctx.script = ScriptHooks(self.ctx, "")
        self.assertNotIn("hums", registry.run_line(self.ctx, "take lamp"))

    def test_win_ends_game(self):
        self.ctx.script = ScriptHooks(self.ctx, "on take lamp:\n    end win\n")
        out = registry.run_line(self.ctx, "take lamp")
        self.assertIn("won", out)
        self.assertTrue(self.ctx.quit_requested)

    def test_failed_take_fires_nothing(self):
        out = registry.run_line(self.ctx, "take rock")
        self.assertNotIn("hums", out)
        self.assertEqual(self.ctx.script.fired, [])


if __name__ == "__main__":
    unittest.main()
