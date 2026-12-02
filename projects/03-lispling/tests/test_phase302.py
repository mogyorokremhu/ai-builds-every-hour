"""Phase 302: list-hundred-sixtieth, list-sum-hundred-forty-seventh-powers, list-count/sum-multiples-of-hundred-forty-five, list-product-multiples-of-hundred-forty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase302(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixtieth '(" + " ".join(str(i) for i in range(1, 162)) + "))", 160)
        self.check("(list-hundred-sixtieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-seventh-powers '(1 2 3))", 1 + 2**147 + 3**147)
        self.check("(list-sum-hundred-forty-seventh-powers '())", 0)
        self.check("(list-sum-hundred-forty-seventh-powers '(-2))", -(2**147))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-five '(145 146 290 435 144))", 3)
        self.check("(list-count-multiples-of-hundred-forty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-five '(145 146 290 435 144))", 870)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-four '(144 145 288))", 144 * 288)
        self.check("(list-product-multiples-of-hundred-forty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
