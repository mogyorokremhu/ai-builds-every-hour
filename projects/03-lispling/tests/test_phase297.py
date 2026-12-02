"""Phase 297: list-hundred-fifty-fifth, list-sum-hundred-forty-second-powers, list-count/sum-multiples-of-hundred-forty, list-product-multiples-of-hundred-thirty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase297(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-fifth '(" + " ".join(str(i) for i in range(1, 157)) + "))", 155)
        self.check("(list-hundred-fifty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-second-powers '(1 2 3))", 1 + 2**142 + 3**142)
        self.check("(list-sum-hundred-forty-second-powers '())", 0)
        self.check("(list-sum-hundred-forty-second-powers '(-2))", 2**142)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty '(140 141 280 420 139))", 3)
        self.check("(list-count-multiples-of-hundred-forty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty '(140 141 280 420 139))", 840)
        self.check("(list-sum-multiples-of-hundred-forty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-nine '(139 140 278))", 139 * 278)
        self.check("(list-product-multiples-of-hundred-thirty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
