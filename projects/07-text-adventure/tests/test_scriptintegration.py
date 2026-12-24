"""End-to-end script tests (task 12.6): a whole script driven through real verbs."""
import unittest

from advent.scripthooks import ScriptHooks
from advent.scriptvm import Limits, run_source, Interpreter, VarStore
from advent.scriptvm import ScriptLimitError
from advent.verbs import registry, Context
from advent import verbs_take, verbs_go, verbs_look  # noqa: F401
from test_player import make

QUEST = '''on take lamp:
    say "You pocket the lamp."
    set lit = 1
    score 5
on enter b:
    if lit:
        say "The lamp lights room B."
    else:
        say "Room B is dim."
on exit a:
    inc exits
on after look:
    inc looks
'''


class Base(unittest.TestCase):
    def start(self, src):
        self.w, self.p = make()
        self.ctx = Context(self.w, self.p)
        self.ctx.script = ScriptHooks(self.ctx, src)
        return self.ctx.script

    def do(self, line):
        return registry.run_line(self.ctx, line)


class QuestFlow(Base):
    def test_full_playthrough(self):
        s = self.start(QUEST)
        s.store.set("exits", 0)
        s.store.set("looks", 0)
        self.assertIn("You pocket the lamp.", self.do("take lamp"))
        self.assertEqual(self.p.score, 5)
        self.assertIn("The lamp lights room B.", self.do("north"))
        self.do("look")
        self.assertEqual(s.store.get("exits"), 1)
        self.assertEqual(s.store.get("looks"), 1)

    def test_else_branch_without_lamp(self):
        self.start(QUEST)
        self.assertIn("Room B is dim.", self.do("north"))

    def test_rule_order_is_stable(self):
        s = self.start('on take lamp:\n    say "one"\non take lamp:\n    say "two"\n')
        out = self.do("take lamp")
        self.assertLess(out.index("one"), out.index("two"))
        self.assertEqual(len(s.fired), 2)

    def test_state_persists_between_commands(self):
        s = self.start('on take lamp:\n    inc n\non drop lamp:\n    inc n\n')
        s.store.set("n", 0)
        for line in ("take lamp", "drop lamp", "take lamp"):
            self.do(line)
        self.assertEqual(s.store.get("n"), 3)

    def test_snapshot_restore_roundtrip(self):
        s = self.start(QUEST)
        self.do("take lamp")
        snap = s.store.snapshot()
        s.store.set("lit", 0)
        s.store.restore(snap)
        self.assertEqual(s.store.get("lit"), 1)


class Control(Base):
    def test_instead_blocks_take(self):
        self.start('on instead take lamp:\n    say "Too hot."\n')
        out = self.do("take lamp")
        self.assertIn("Too hot.", out)
        self.assertFalse(self.p.carrying("lamp"))

    def test_lose_ends_game(self):
        self.start('on enter b:\n    end lose\n')
        out = self.do("north")
        self.assertIn("lost", out)
        self.assertTrue(self.ctx.quit_requested)

    def test_runaway_script_is_caught(self):
        with self.assertRaises(ScriptLimitError):
            run_source("set a = 1\n" * 50, Interpreter(limits=Limits(max_steps=20)))


if __name__ == "__main__":
    unittest.main()
