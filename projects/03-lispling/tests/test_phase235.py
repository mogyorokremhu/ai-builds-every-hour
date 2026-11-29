"""Phase 235: list-ninety-third, list-sum-eightieth-powers, list-count/sum-multiples-of-seventy-eight, list-product-multiples-of-seventy-seven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase235(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-third '(" + " ".join(str(i) for i in range(1, 95)) + "))", 93)
        self.check("(list-ninety-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eightieth-powers '(1 2 3))", 1 + 2**80 + 3**80)
        self.check("(list-sum-eightieth-powers '())", 0)
        self.check("(list-sum-eightieth-powers '(-2))", 2**80)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-eight '(78 79 156 234 99))", 3)
        self.check("(list-count-multiples-of-seventy-eight '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-eight '(78 79 156 234 99))", 468)
        self.check("(list-sum-multiples-of-seventy-eight '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-seven '(77 78 154))", 11858)
        self.check("(list-product-multiples-of-seventy-seven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
