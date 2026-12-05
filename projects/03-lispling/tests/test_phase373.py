"""Phase 373: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase373(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-first '(" + " ".join(str(i) for i in range(1, 232)) + "))", 231)
        self.check("(list-two-hundred-thirty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eighteenth-powers '(1 2 -3))", 1 + 2**218 + 3**218)
        self.check("(list-sum-two-hundred-eighteenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixteen '(215 216 432 648 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-sixteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixteen '(215 216 432 648 211))", 1296)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifteen '(214 215 430))", 215 * 430)
        self.check("(list-product-multiples-of-two-hundred-fifteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
