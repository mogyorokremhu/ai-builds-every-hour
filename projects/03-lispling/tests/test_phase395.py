"""Phase 395: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase395(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-third '(" + " ".join(str(i) for i in range(1, 254)) + "))", 253)
        self.check("(list-two-hundred-fifty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fortieth-powers '(1 -1 2))", 2 + 2**240)
        self.check("(list-sum-two-hundred-fortieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-eight '(238 476 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-eight '(238 476 100))", 714)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-seven '(237 474 5))", 237 * 474)
        self.check("(list-product-multiples-of-two-hundred-thirty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
