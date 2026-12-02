"""Phase 292: list-hundred-fiftieth, list-sum-hundred-thirty-seventh-powers, list-count/sum-multiples-of-hundred-thirty-five, list-product-multiples-of-hundred-thirty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase292(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fiftieth '(" + " ".join(str(i) for i in range(1, 152)) + "))", 150)
        self.check("(list-hundred-fiftieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-seventh-powers '(1 2 3))", 1 + 2**137 + 3**137)
        self.check("(list-sum-hundred-thirty-seventh-powers '())", 0)
        self.check("(list-sum-hundred-thirty-seventh-powers '(-2))", -(2**137))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-five '(135 136 270 405 134))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-five '(135 136 270 405 134))", 810)
        self.check("(list-sum-multiples-of-hundred-thirty-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-four '(134 135 268))", 134 * 268)
        self.check("(list-product-multiples-of-hundred-thirty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
