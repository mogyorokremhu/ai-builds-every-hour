"""Phase 213: list-seventy-first, list-sum-fifty-eighth-powers, list-count/sum-multiples-of-fifty-six, list-product-multiples-of-fifty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase213(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-first '(" + " ".join(str(i) for i in range(1, 73)) + "))", 71)
        self.check("(list-seventy-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-eighth-powers '(1 2 3))", 1 + 2**58 + 3**58)
        self.check("(list-sum-fifty-eighth-powers '())", 0)
        self.check("(list-sum-fifty-eighth-powers '(-2))", 2**58)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-six '(56 57 112 168 99))", 3)
        self.check("(list-count-multiples-of-fifty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-six '(56 57 112 168 99))", 336)
        self.check("(list-sum-multiples-of-fifty-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-five '(55 56 110))", 6050)
        self.check("(list-product-multiples-of-fifty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
