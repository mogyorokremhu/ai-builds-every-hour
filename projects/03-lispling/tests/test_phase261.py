"""Phase 261: list-hundred-nineteenth, list-sum-hundred-sixth-powers, list-count/sum-multiples-of-hundred-four, list-product-multiples-of-hundred-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase261(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-nineteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 119)
        self.check("(list-hundred-nineteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixth-powers '(1 2 3))", 1 + 2**106 + 3**106)
        self.check("(list-sum-hundred-sixth-powers '())", 0)
        self.check("(list-sum-hundred-sixth-powers '(-2))", 2**106)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-four '(104 105 208 312 100))", 3)
        self.check("(list-count-multiples-of-hundred-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-four '(104 105 208 312 100))", 624)
        self.check("(list-sum-multiples-of-hundred-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-three '(103 104 206))", 103 * 206)
        self.check("(list-product-multiples-of-hundred-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
