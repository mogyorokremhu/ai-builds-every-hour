"""Tests for the big-world benchmark (task 19.4)."""
import io
import unittest
from contextlib import redirect_stdout

from advent import bench


class BenchTests(unittest.TestCase):
    def test_row_counts_commands(self):
        r = bench.bench_size(8, turns=40)
        self.assertEqual(r.rooms, 8)
        self.assertGreater(r.chars, 100)
        self.assertGreater(r.commands, 0)
        self.assertLessEqual(r.commands, 40)

    def test_big_world_within_budget(self):
        r = bench.bench_size(300, turns=100)
        self.assertLess(r.parse, 10.0)
        self.assertLess(r.per_command_ms, 200.0)

    def test_table_has_row_per_size(self):
        t = bench.table(bench.run([5, 6], turns=10))
        self.assertEqual(len(t.splitlines()), 3)

    def test_main_ok_and_slow(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(bench.main(["--rooms", "6", "--turns", "10"]), 0)
            self.assertEqual(bench.main(["--rooms", "6", "--turns", "10", "--budget", "0"]), 1)
        self.assertIn("SLOW", buf.getvalue())

    def test_deterministic_sizes(self):
        a = bench.bench_size(12, 20, seed=2)
        b = bench.bench_size(12, 20, seed=2)
        self.assertEqual((a.chars, a.commands), (b.chars, b.commands))


if __name__ == "__main__":
    unittest.main()
