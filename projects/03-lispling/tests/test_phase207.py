"""Phase 207: list-sixty-fifth, list-sum-fifty-second-powers, list-count/sum-multiples-of-fifty, list-product-multiples-of-forty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase207(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-fifth '(" + " ".join(str(i) for i in range(1, 70)) + "))", 65)
        self.check("(list-sixty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-second-powers '(1 2 3))", 1 + 2**52 + 3**52)
        self.check("(list-sum-fifty-second-powers '())", 0)
        self.check("(list-sum-fifty-second-powers '(-2))", 2**52)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty '(50 51 100 150 99))", 3)
        self.check("(list-count-multiples-of-fifty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty '(50 51 100 150 99))", 300)
        self.check("(list-sum-multiples-of-fifty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-forty-nine '(49 50 98))", 4802)
        self.check("(list-product-multiples-of-forty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
