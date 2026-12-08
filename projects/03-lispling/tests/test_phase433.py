"""Phase 433: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase433(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-ninety-first '(" + " ".join(str(i) for i in range(1, 292)) + "))", 291)
        self.check("(list-two-hundred-ninety-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-eighth-powers '(1 -1 2))", 1 + 1 + 2**278)
        self.check("(list-sum-two-hundred-seventy-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-sixth '(276 552 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-sixth '(276 552 100))", 828)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-fifth '(275 550 5))", 275 * 550)
        self.check("(list-product-multiples-of-two-hundred-seventy-fifth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
