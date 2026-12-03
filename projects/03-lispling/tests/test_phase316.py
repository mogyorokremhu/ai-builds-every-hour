"""Phase 316: list-hundred-seventy-fourth, list-sum-hundred-sixty-first-powers, list-count/sum-multiples-of-hundred-fifty-nine, list-product-multiples-of-hundred-fifty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase316(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-fourth '(" + " ".join(str(i) for i in range(1, 176)) + "))", 174)
        self.check("(list-hundred-seventy-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-first-powers '(1 2 -3))", 1 + 2**161 - 3**161)
        self.check("(list-sum-hundred-sixty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-nine '(159 160 318 477 158))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-nine '(159 160 318 477 158))", 954)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-eight '(158 159 316))", 158 * 316)
        self.check("(list-product-multiples-of-hundred-fifty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
