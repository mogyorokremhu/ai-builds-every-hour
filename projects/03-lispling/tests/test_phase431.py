"""Phase 431: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase431(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-ninth '(" + " ".join(str(i) for i in range(1, 290)) + "))", 289)
        self.check("(list-two-hundred-eighty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-sixth-powers '(1 -1 2))", 1 + 1 + 2**276)
        self.check("(list-sum-two-hundred-seventy-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-fourth '(274 548 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-fourth '(274 548 100))", 822)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-third '(273 546 5))", 273 * 546)
        self.check("(list-product-multiples-of-two-hundred-seventy-third '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
