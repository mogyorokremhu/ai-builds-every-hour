"""Phase 230: list-eighty-eighth, list-sum-seventy-fifth-powers, list-count/sum-multiples-of-seventy-three, list-product-multiples-of-seventy-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase230(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-eighth '(" + " ".join(str(i) for i in range(1, 90)) + "))", 88)
        self.check("(list-eighty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-fifth-powers '(1 2 3))", 1 + 2**75 + 3**75)
        self.check("(list-sum-seventy-fifth-powers '())", 0)
        self.check("(list-sum-seventy-fifth-powers '(-2))", -(2**75))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-three '(73 74 146 219 99))", 3)
        self.check("(list-count-multiples-of-seventy-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-three '(73 74 146 219 99))", 438)
        self.check("(list-sum-multiples-of-seventy-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-two '(72 73 144))", 10368)
        self.check("(list-product-multiples-of-seventy-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
