"""Phase 254: list-hundred-twelfth, list-sum-ninety-ninth-powers, list-count/sum-multiples-of-ninety-seven, list-product-multiples-of-ninety-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase254(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twelfth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 112)
        self.check("(list-hundred-twelfth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-ninth-powers '(1 2 3))", 1 + 2**99 + 3**99)
        self.check("(list-sum-ninety-ninth-powers '())", 0)
        self.check("(list-sum-ninety-ninth-powers '(-2))", -(2**99))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-seven '(97 98 194 291 99))", 3)
        self.check("(list-count-multiples-of-ninety-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-seven '(97 98 194 291 99))", 582)
        self.check("(list-sum-multiples-of-ninety-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-six '(96 97 192))", 96 * 192)
        self.check("(list-product-multiples-of-ninety-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
