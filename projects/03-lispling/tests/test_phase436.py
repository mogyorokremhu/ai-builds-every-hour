"""Phase 436: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase436(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninety-fourth '(" + " ".join(str(i) for i in range(1, 295)) + "))", 294)
        self.check("(list-two-hundred-ninety-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eighty-first-powers '(1 -1 2))", 1 - 1 + 2**281)
        self.check("(list-sum-two-hundred-eighty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-ninth '(279 558 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-ninth '(279 558 100))", 837)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-eighth '(278 556 5))", 278 * 556)
        self.check("(list-product-multiples-of-two-hundred-seventy-eighth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
