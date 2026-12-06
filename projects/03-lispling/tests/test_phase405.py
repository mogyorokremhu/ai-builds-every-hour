"""Phase 405: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase405(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-third '(" + " ".join(str(i) for i in range(1, 264)) + "))", 263)
        self.check("(list-two-hundred-sixty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fiftieth-powers '(1 -1 2))", 1 + 1 + 2**250)
        self.check("(list-sum-two-hundred-fiftieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-eight '(248 496 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-eight '(248 496 100))", 744)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-seven '(247 494 5))", 247 * 494)
        self.check("(list-product-multiples-of-two-hundred-forty-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
