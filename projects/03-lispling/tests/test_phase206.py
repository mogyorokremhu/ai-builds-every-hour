"""Phase 206: list-sixty-fourth, list-sum-fifty-first-powers, list-count/sum-multiples-of-forty-nine, list-product-multiples-of-forty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase206(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-fourth '(" + " ".join(str(i) for i in range(1, 70)) + "))", 64)
        self.check("(list-sixty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-first-powers '(1 2 3))", 1 + 2**51 + 3**51)
        self.check("(list-sum-fifty-first-powers '())", 0)
        self.check("(list-sum-fifty-first-powers '(-2))", -(2**51))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-forty-nine '(49 50 98 147 100))", 3)
        self.check("(list-count-multiples-of-forty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-forty-nine '(49 50 98 147 100))", 294)
        self.check("(list-sum-multiples-of-forty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-forty-eight '(48 49 96))", 4608)
        self.check("(list-product-multiples-of-forty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
