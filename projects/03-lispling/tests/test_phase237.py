"""Phase 237: list-ninety-fifth, list-sum-eighty-second-powers, list-count/sum-multiples-of-eighty, list-product-multiples-of-seventy-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase237(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-fifth '(" + " ".join(str(i) for i in range(1, 97)) + "))", 95)
        self.check("(list-ninety-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-second-powers '(1 2 3))", 1 + 2**82 + 3**82)
        self.check("(list-sum-eighty-second-powers '())", 0)
        self.check("(list-sum-eighty-second-powers '(-2))", 2**82)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty '(80 81 160 240 99))", 3)
        self.check("(list-count-multiples-of-eighty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty '(80 81 160 240 99))", 480)
        self.check("(list-sum-multiples-of-eighty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-nine '(79 80 158))", 79 * 158)
        self.check("(list-product-multiples-of-seventy-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
