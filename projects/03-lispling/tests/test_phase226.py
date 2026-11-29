"""Phase 226: list-eighty-fourth, list-sum-seventy-first-powers, list-count/sum-multiples-of-sixty-nine, list-product-multiples-of-sixty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase226(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-fourth '(" + " ".join(str(i) for i in range(1, 86)) + "))", 84)
        self.check("(list-eighty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-first-powers '(1 2 3))", 1 + 2**71 + 3**71)
        self.check("(list-sum-seventy-first-powers '())", 0)
        self.check("(list-sum-seventy-first-powers '(-2))", -(2**71))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-nine '(69 70 138 207 99))", 3)
        self.check("(list-count-multiples-of-sixty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-nine '(69 70 138 207 99))", 414)
        self.check("(list-sum-multiples-of-sixty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-eight '(68 69 136))", 9248)
        self.check("(list-product-multiples-of-sixty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
