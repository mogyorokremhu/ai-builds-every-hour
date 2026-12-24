import unittest

from advent.scriptvm import Interpreter, Limits, ScriptLimitError, ScriptRuntimeError, run_source


class LimitTests(unittest.TestCase):
    def test_is_runtime_error(self):
        self.assertTrue(issubclass(ScriptLimitError, ScriptRuntimeError))

    def test_step_limit(self):
        i = Interpreter(limits=Limits(max_steps=10))
        with self.assertRaises(ScriptLimitError):
            run_source("set a = 1\n" * 20, i)

    def test_steps_reset_each_run(self):
        i = Interpreter(limits=Limits(max_steps=20))
        for _ in range(5):
            run_source("set a = 1 + 2\n", i)
        self.assertLessEqual(i.steps, 20)

    def test_output_limit(self):
        with self.assertRaises(ScriptLimitError):
            run_source('say "x"\n' * 5, Interpreter(limits=Limits(max_output_lines=3)))

    def test_string_growth_limit(self):
        src = 'set s = "abcdefgh"\n' + "set s = s + s\n" * 10
        with self.assertRaises(ScriptLimitError):
            run_source(src, Interpreter(limits=Limits(max_string_len=100)))

    def test_nesting_limit(self):
        src = ""
        for d in range(6):
            src += "    " * d + "if true:\n"
        src += "    " * 6 + "say 1\n"
        with self.assertRaises(ScriptLimitError):
            run_source(src, Interpreter(limits=Limits(max_depth=3)))

    def test_variable_limit(self):
        src = "".join(f"set v{n} = {n}\n" for n in range(5))
        with self.assertRaises(ScriptLimitError):
            run_source(src, Interpreter(limits=Limits(max_vars=3)))

    def test_existing_var_update_allowed_at_cap(self):
        i = Interpreter(limits=Limits(max_vars=1))
        run_source("set a = 1\nset a = 2\ninc a\n", i)
        self.assertEqual(i.store.get("a"), 3)

    def test_defaults_allow_normal_scripts(self):
        self.assertEqual(run_source('say 1 + 1\n').output, ["2"])


if __name__ == "__main__":
    unittest.main()
