"""Phase 266: list-hundred-twenty-fourth, list-sum-hundred-eleventh-powers, list-count/sum-multiples-of-hundred-nine, list-product-multiples-of-hundred-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase266(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-fourth '(" + " ".join(str(i) for i in range(1, 126)) + "))", 124)
        self.check("(list-hundred-twenty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eleventh-powers '(1 2 3))", 1 + 2**111 + 3**111)
        self.check("(list-sum-hundred-eleventh-powers '())", 0)
        self.check("(list-sum-hundred-eleventh-powers '(-2))", -(2**111))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-nine '(109 110 218 327 100))", 3)
        self.check("(list-count-multiples-of-hundred-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-nine '(109 110 218 327 100))", 654)
        self.check("(list-sum-multiples-of-hundred-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eight '(108 109 216))", 108 * 216)
        self.check("(list-product-multiples-of-hundred-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
