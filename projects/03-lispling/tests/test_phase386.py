"""Phase 386: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase386(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-fourth '(" + " ".join(str(i) for i in range(1, 245)) + "))", 244)
        self.check("(list-two-hundred-forty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-first-powers '(1 -1 2))", 2**231)
        self.check("(list-sum-two-hundred-thirty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-nine '(229 458 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-nine '(229 458 100))", 687)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-eight '(228 456 5))", 228 * 456)
        self.check("(list-product-multiples-of-two-hundred-twenty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
