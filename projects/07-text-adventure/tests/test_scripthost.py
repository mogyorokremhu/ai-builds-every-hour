import random
import unittest

from advent.scripthost import GameHost
from advent.scriptvm import Interpreter, run_source
from advent.scriptstmt import parse_statements, dump
from test_player import make


class GameHostTests(unittest.TestCase):
    def setUp(self):
        self.w, self.p = make()
        self.host = GameHost(self.w, self.p, random.Random(1))
        self.interp = Interpreter(host=self.host)

    def test_give_and_has(self):
        o = run_source('say has lamp\ngive lamp\nsay has lamp\n', self.interp)
        self.assertEqual(o.output, ["false", "true"])
        self.assertEqual(self.w.item_location["lamp"], None)
        self.assertIn("lamp", self.p.inventory)

    def test_move_from_inventory_and_nowhere(self):
        run_source("give lamp\nmove lamp to b\n", self.interp)
        self.assertNotIn("lamp", self.p.inventory)
        self.assertEqual(self.w.item_location["lamp"], "b")
        run_source("move lamp to nowhere\n", self.interp)
        self.assertIsNone(self.w.item_location["lamp"])

    def test_score_and_at(self):
        o = run_source('score 5\nscore 2 * 3\nif at a:\n    say "home"\n', self.interp)
        self.assertEqual(self.p.score, 11)
        self.assertEqual(o.output, ["home"])

    def test_flag_reads_world_sets(self):
        self.w.__dict__.setdefault("flags_set", set()).add("open")
        o = run_source("say flag open\nsay flag shut\n", self.interp)
        self.assertEqual(o.output, ["true", "false"])

    def test_random_is_seeded_and_bounded(self):
        vals = {self.host.random(6) for _ in range(60)}
        self.assertTrue(vals <= set(range(6)) and len(vals) > 3)
        self.assertEqual(self.host.random(1), 0)

    def test_dump_new_statements(self):
        self.assertEqual(dump(parse_statements("give lamp\nscore 3\n")), "give lamp\nscore 3")


if __name__ == "__main__":
    unittest.main()
