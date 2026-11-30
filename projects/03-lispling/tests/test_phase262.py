"""Phase 262: list-hundred-twentieth, list-sum-hundred-seventh-powers, list-count/sum-multiples-of-hundred-five, list-product-multiples-of-hundred-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase262(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twentieth '(" + " ".join(str(i) for i in range(1, 122)) + "))", 120)
        self.check("(list-hundred-twentieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventh-powers '(1 2 3))", 1 + 2**107 + 3**107)
        self.check("(list-sum-hundred-seventh-powers '())", 0)
        self.check("(list-sum-hundred-seventh-powers '(-2))", -(2**107))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-five '(105 106 210 315 100))", 3)
        self.check("(list-count-multiples-of-hundred-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-five '(105 106 210 315 100))", 630)
        self.check("(list-sum-multiples-of-hundred-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-four '(104 105 208))", 104 * 208)
        self.check("(list-product-multiples-of-hundred-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
