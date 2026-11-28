"""Phase 214: list-seventy-second, list-sum-fifty-ninth-powers, list-count/sum-multiples-of-fifty-seven, list-product-multiples-of-fifty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase214(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-second '(" + " ".join(str(i) for i in range(1, 74)) + "))", 72)
        self.check("(list-seventy-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-ninth-powers '(1 2 3))", 1 + 2**59 + 3**59)
        self.check("(list-sum-fifty-ninth-powers '())", 0)
        self.check("(list-sum-fifty-ninth-powers '(-2))", -(2**59))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-seven '(57 58 114 171 99))", 3)
        self.check("(list-count-multiples-of-fifty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-seven '(57 58 114 171 99))", 342)
        self.check("(list-sum-multiples-of-fifty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-six '(56 57 112))", 6272)
        self.check("(list-product-multiples-of-fifty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
