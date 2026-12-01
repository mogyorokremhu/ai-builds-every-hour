"""Phase 287: list-hundred-forty-fifth, list-sum-hundred-thirty-second-powers, list-count/sum-multiples-of-hundred-thirty, list-product-multiples-of-hundred-twenty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase287(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-fifth '(" + " ".join(str(i) for i in range(1, 148)) + "))", 145)
        self.check("(list-hundred-forty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-second-powers '(1 2 3))", 1 + 2**132 + 3**132)
        self.check("(list-sum-hundred-thirty-second-powers '())", 0)
        self.check("(list-sum-hundred-thirty-second-powers '(-2))", 2**132)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty '(130 131 260 390 129))", 3)
        self.check("(list-count-multiples-of-hundred-thirty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty '(130 131 260 390 129))", 780)
        self.check("(list-sum-multiples-of-hundred-thirty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-nine '(129 130 258))", 129 * 258)
        self.check("(list-product-multiples-of-hundred-twenty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
