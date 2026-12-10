import os
import tempfile
import unittest
from pathlib import Path

from chatbot import (Bot, FakeGateway, HotReloader, Plugin, PluginError,
                     load_ordered, resolve_order, unload_tree)

SRC = '''
from chatbot import Plugin
from chatbot.plugins import command

class Echo(Plugin):
    name = "echo"
    @command("say")
    def say(self, ctx, word: str = "x"):
        return "%s:" + word
'''


def mk(name, requires=()):
    return type(name, (Plugin,), {"name": name, "requires": tuple(requires)})


class ReloadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "echo.py"
        self.path.write_text(SRC % "v1")
        self.bot = Bot(FakeGateway())
        self.rl = HotReloader(self.bot.plugins)
        self.rl.load_file(self.path)

    def tearDown(self):
        self.tmp.cleanup()

    def cb(self):
        return self.bot.registry.get("say").callback

    def test_reload_swaps_code(self):
        self.assertEqual(self.cb()(None, "a"), "v1:a")
        self.path.write_text(SRC % "v2")
        self.rl.reload(self.path)
        self.assertEqual(self.cb()(None, "a"), "v2:a")
        self.assertEqual(self.bot.plugins.names(), ["echo"])

    def test_syntax_error_keeps_old(self):
        self.path.write_text("def (:")
        with self.assertRaises(PluginError):
            self.rl.reload(self.path)
        self.assertEqual(self.cb()(None, "a"), "v1:a")

    def test_failing_on_load_rolls_back(self):
        self.path.write_text(SRC % "v3" + "    def on_load(self, bot):\n        raise RuntimeError('no')\n")
        with self.assertRaises(PluginError):
            self.rl.reload(self.path)
        self.assertEqual(self.cb()(None, "a"), "v1:a")

    def test_changed_detection(self):
        self.assertEqual(self.rl.changed(), [])
        self.path.write_text(SRC % "v2")
        os.utime(self.path, ns=(1, self.path.stat().st_mtime_ns + 10**9))
        self.assertEqual(self.rl.changed(), [self.path.resolve()])
        done, errors = self.rl.reload_changed()
        self.assertEqual((len(done), errors), (1, {}))
        self.assertEqual(self.rl.changed(), [])

    def test_untracked(self):
        with self.assertRaises(PluginError):
            self.rl.reload(Path(self.tmp.name) / "nope.py")


class DepTests(unittest.TestCase):
    def test_order(self):
        a, b, c = mk("a"), mk("b", ["a"]), mk("c", ["b", "a"])
        names = [x.name for x in resolve_order([c, b, a])]
        self.assertEqual(names, ["a", "b", "c"])

    def test_cycle_and_missing(self):
        with self.assertRaisesRegex(PluginError, "cycle"):
            resolve_order([mk("x", ["y"]), mk("y", ["x"])])
        with self.assertRaisesRegex(PluginError, "missing"):
            resolve_order([mk("x", ["zzz"])])
        self.assertEqual(len(resolve_order([mk("x", ["zzz"])], {"zzz"})), 1)

    def test_manager_enforces(self):
        bot = Bot(FakeGateway())
        with self.assertRaisesRegex(PluginError, "missing required"):
            bot.plugins.load(mk("b", ["a"]))
        load_ordered(bot.plugins, [mk("b", ["a"]), mk("a")])
        self.assertEqual(bot.plugins.dependents("a"), ["b"])
        with self.assertRaisesRegex(PluginError, "required by b"):
            bot.plugins.unload("a")

    def test_unload_tree(self):
        bot = Bot(FakeGateway())
        load_ordered(bot.plugins, [mk("a"), mk("b", ["a"]), mk("c", ["b"]), mk("d")])
        self.assertEqual(unload_tree(bot.plugins, "a"), ["c", "b", "a"])
        self.assertEqual(bot.plugins.names(), ["d"])

    def test_load_ordered_rollback(self):
        bot = Bot(FakeGateway())
        bad = mk("bad", ["a"])
        bad.on_load = lambda self, bot: (_ for _ in ()).throw(RuntimeError("x"))
        with self.assertRaises(PluginError):
            load_ordered(bot.plugins, [mk("a"), bad])
        self.assertEqual(bot.plugins.names(), [])


if __name__ == "__main__":
    unittest.main()
