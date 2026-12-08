"""Phase 432: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase432(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninetieth '(" + " ".join(str(i) for i in range(1, 291)) + "))", 290)
        self.check("(list-two-hundred-ninetieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-seventh-powers '(1 -1 2))", 1 - 1 + 2**277)
        self.check("(list-sum-two-hundred-seventy-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-fifth '(275 550 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-fifth '(275 550 100))", 825)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-fourth '(274 548 5))", 274 * 548)
        self.check("(list-product-multiples-of-two-hundred-seventy-fourth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
