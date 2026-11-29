"""Phase 233: list-ninety-first, list-sum-seventy-eighth-powers, list-count/sum-multiples-of-seventy-six, list-product-multiples-of-seventy-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase233(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-first '(" + " ".join(str(i) for i in range(1, 93)) + "))", 91)
        self.check("(list-ninety-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-eighth-powers '(1 2 3))", 1 + 2**78 + 3**78)
        self.check("(list-sum-seventy-eighth-powers '())", 0)
        self.check("(list-sum-seventy-eighth-powers '(-2))", 2**78)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-six '(76 77 152 228 99))", 3)
        self.check("(list-count-multiples-of-seventy-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-six '(76 77 152 228 99))", 456)
        self.check("(list-sum-multiples-of-seventy-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-five '(75 76 150))", 11250)
        self.check("(list-product-multiples-of-seventy-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
