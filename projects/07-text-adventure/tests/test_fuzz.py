"""Tests for the random-command fuzzer (task 19.3)."""
import io
import random
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent import fuzz as fz

WORLD = Path(__file__).resolve().parent.parent / "worlds" / "cellar.adv"
SRC = WORLD.read_text(encoding="utf-8")


class FuzzTests(unittest.TestCase):
    def test_vocabulary_words(self):
        v = fz.vocabulary("The Brass key, a door! ok")
        self.assertIn("brass", v)
        self.assertNotIn("ok", v)
        self.assertEqual(v, sorted(v))

    def test_random_command_deterministic(self):
        a = [fz.random_command(random.Random(5), ["lamp"]) for _ in range(1)]
        b = [fz.random_command(random.Random(5), ["lamp"]) for _ in range(1)]
        self.assertEqual(a, b)

    def test_commands_are_strings(self):
        rng = random.Random(1)
        words = fz.vocabulary(SRC)
        for _ in range(300):
            self.assertIsInstance(fz.random_command(rng, words), str)

    def test_cellar_survives_fuzzing(self):
        res = fz.fuzz(WORLD, runs=12, turns=120, seed=100)
        self.assertTrue(res.ok, res.report())
        self.assertEqual(res.runs, 12)
        self.assertGreater(res.commands, 100)

    def test_same_seed_same_outcome(self):
        a = fz.fuzz_once(WORLD, 7, 80)
        b = fz.fuzz_once(WORLD, 7, 80)
        self.assertEqual(a[1:], b[1:])

    def test_crash_is_reported(self):
        orig = fz.Game.submit
        def boom(self, line):
            raise ValueError("kaboom")
        fz.Game.submit = boom
        try:
            res = fz.fuzz(WORLD, runs=2, turns=5)
        finally:
            fz.Game.submit = orig
        self.assertFalse(res.ok)
        self.assertIn("kaboom", res.report())
        self.assertEqual(len(res.crashes), 2)

    def test_multifile_world(self):
        lib = WORLD.parent / "library" / "main.adv"
        res = fz.fuzz(lib, runs=4, turns=60, seed=3)
        self.assertTrue(res.ok, res.report())
        self.assertIn("lamp", fz.world_text(lib))

    def test_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = fz.main([str(WORLD), "--runs", "3", "--turns", "40"])
        self.assertEqual(code, 0)
        self.assertIn("OK: 3 run(s)", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
