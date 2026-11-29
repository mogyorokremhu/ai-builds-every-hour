"""Phase 222: list-eightieth, list-sum-sixty-seventh-powers, list-count/sum-multiples-of-sixty-five, list-product-multiples-of-sixty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase222(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eightieth '(" + " ".join(str(i) for i in range(1, 82)) + "))", 80)
        self.check("(list-eightieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-seventh-powers '(1 2 3))", 1 + 2**67 + 3**67)
        self.check("(list-sum-sixty-seventh-powers '())", 0)
        self.check("(list-sum-sixty-seventh-powers '(-2))", -(2**67))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-five '(65 66 130 195 99))", 3)
        self.check("(list-count-multiples-of-sixty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-five '(65 66 130 195 99))", 390)
        self.check("(list-sum-multiples-of-sixty-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-four '(64 65 128))", 8192)
        self.check("(list-product-multiples-of-sixty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
