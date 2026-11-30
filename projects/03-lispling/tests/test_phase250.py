"""Phase 250: list-hundred-eighth, list-sum-ninety-fifth-powers, list-count/sum-multiples-of-ninety-three, list-product-multiples-of-ninety-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase250(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighth '(" + " ".join(str(i) for i in range(1, 110)) + "))", 108)
        self.check("(list-hundred-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-fifth-powers '(1 2 3))", 1 + 2**95 + 3**95)
        self.check("(list-sum-ninety-fifth-powers '())", 0)
        self.check("(list-sum-ninety-fifth-powers '(-2))", -(2**95))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-three '(93 94 186 279 99))", 3)
        self.check("(list-count-multiples-of-ninety-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-three '(93 94 186 279 99))", 558)
        self.check("(list-sum-multiples-of-ninety-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-two '(92 93 184))", 92 * 184)
        self.check("(list-product-multiples-of-ninety-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
