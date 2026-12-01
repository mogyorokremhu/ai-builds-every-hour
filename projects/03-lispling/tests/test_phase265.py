"""Phase 265: list-hundred-twenty-third, list-sum-hundred-tenth-powers, list-count/sum-multiples-of-hundred-eight, list-product-multiples-of-hundred-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase265(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-third '(" + " ".join(str(i) for i in range(1, 125)) + "))", 123)
        self.check("(list-hundred-twenty-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-tenth-powers '(1 2 3))", 1 + 2**110 + 3**110)
        self.check("(list-sum-hundred-tenth-powers '())", 0)
        self.check("(list-sum-hundred-tenth-powers '(-2))", 2**110)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eight '(108 109 216 324 100))", 3)
        self.check("(list-count-multiples-of-hundred-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eight '(108 109 216 324 100))", 648)
        self.check("(list-sum-multiples-of-hundred-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seven '(107 108 214))", 107 * 214)
        self.check("(list-product-multiples-of-hundred-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
