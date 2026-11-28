"""Phase 212: list-seventieth, list-sum-fifty-seventh-powers, list-count/sum-multiples-of-fifty-five, list-product-multiples-of-fifty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase212(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventieth '(" + " ".join(str(i) for i in range(1, 72)) + "))", 70)
        self.check("(list-seventieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-seventh-powers '(1 2 3))", 1 + 2**57 + 3**57)
        self.check("(list-sum-fifty-seventh-powers '())", 0)
        self.check("(list-sum-fifty-seventh-powers '(-2))", -(2**57))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-five '(55 56 110 165 99))", 3)
        self.check("(list-count-multiples-of-fifty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-five '(55 56 110 165 99))", 330)
        self.check("(list-sum-multiples-of-fifty-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-four '(54 55 108))", 5832)
        self.check("(list-product-multiples-of-fifty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
