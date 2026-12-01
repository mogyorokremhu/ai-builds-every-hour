"""Phase 276: list-hundred-thirty-fourth, list-sum-hundred-twenty-first-powers, list-count/sum-multiples-of-hundred-nineteen, list-product-multiples-of-hundred-eighteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase276(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-fourth '(" + " ".join(str(i) for i in range(1, 140)) + "))", 134)
        self.check("(list-hundred-thirty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-first-powers '(1 2 3))", 1 + 2**121 + 3**121)
        self.check("(list-sum-hundred-twenty-first-powers '())", 0)
        self.check("(list-sum-hundred-twenty-first-powers '(-2))", -(2**121))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-nineteen '(119 120 238 357 118))", 3)
        self.check("(list-count-multiples-of-hundred-nineteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-nineteen '(119 120 238 357 118))", 714)
        self.check("(list-sum-multiples-of-hundred-nineteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighteen '(118 119 236))", 118 * 236)
        self.check("(list-product-multiples-of-hundred-eighteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
