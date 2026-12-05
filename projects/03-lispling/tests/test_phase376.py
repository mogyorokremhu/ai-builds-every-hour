"""Phase 376: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase376(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-fourth '(" + " ".join(str(i) for i in range(1, 235)) + "))", 234)
        self.check("(list-two-hundred-thirty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-first-powers '(1 2 -3))", 1 + 2**221 - 3**221)
        self.check("(list-sum-two-hundred-twenty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-nineteen '(218 219 438 657 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-nineteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-nineteen '(218 219 438 657 211))", 1314)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-eighteen '(217 218 436))", 218 * 436)
        self.check("(list-product-multiples-of-two-hundred-eighteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
