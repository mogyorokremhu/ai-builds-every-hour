import unittest

from advent.scriptvm import Host, Interpreter, ScriptRuntimeError, VarStore, run_source


class VmTests(unittest.TestCase):
    def test_say_and_arithmetic(self):
        o = run_source('say 2 + 3 * 4\nsay "a" + "b"\nsay 7 % 4 - -1\n')
        self.assertEqual(o.output, ["14", "ab", "4"])

    def test_variables_default_zero(self):
        i = Interpreter()
        run_source("inc n\ninc n\nset m = n * 5\ndec n\n", i)
        self.assertEqual((i.store.get("n"), i.store.get("m"), i.store.get("zzz")), (1, 10, 0))

    def test_if_else_and_logic(self):
        o = run_source('set a = 3\nif a > 2 and not a == 5:\n    say "big"\nelse:\n    say "small"\n')
        self.assertEqual(o.output, ["big"])

    def test_end_stops_execution(self):
        o = run_source('say "x"\nif true:\n    end win\nsay "never"\n')
        self.assertEqual((o.output, o.ended), (["x"], "win"))

    def test_host_builtins_and_move(self):
        h = Host(inventory={"lamp"}, room="cellar", flags={"open"})
        i = Interpreter(host=h)
        o = run_source('if has lamp and at cellar and flag open:\n    say "ok"\nmove lamp to attic\nsay has lamp\n', i)
        self.assertEqual(o.output, ["ok", "false"])
        self.assertEqual(h.items_at["lamp"], "attic")

    def test_errors(self):
        for src in ("say 1 / 0\n", 'say "a" < 1\n', 'say -"a"\n', 'set s = "x"\ninc s\n'):
            with self.assertRaises(ScriptRuntimeError):
                run_source(src)

    def test_string_equality_is_typed(self):
        self.assertEqual(run_source('say "1" == 1\nsay "a" == "a"\n').output, ["false", "true"])

    def test_store_snapshot_restore(self):
        s = VarStore({"a": 1})
        snap = s.snapshot()
        s.set("a", 9)
        s.restore(snap)
        self.assertEqual(s.get("a"), 1)
        self.assertIn("a", s)


if __name__ == "__main__":
    unittest.main()
