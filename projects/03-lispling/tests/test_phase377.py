"""Phase 377: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase377(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-fifth '(" + " ".join(str(i) for i in range(1, 236)) + "))", 235)
        self.check("(list-two-hundred-thirty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-second-powers '(1 2 -3))", 1 + 2**222 + 3**222)
        self.check("(list-sum-two-hundred-twenty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty '(219 220 440 660 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty '(219 220 440 660 211))", 1320)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-nineteen '(218 219 438))", 219 * 438)
        self.check("(list-product-multiples-of-two-hundred-nineteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
