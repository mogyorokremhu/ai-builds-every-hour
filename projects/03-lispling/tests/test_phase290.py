"""Phase 290: list-hundred-forty-eighth, list-sum-hundred-thirty-fifth-powers, list-count/sum-multiples-of-hundred-thirty-three, list-product-multiples-of-hundred-thirty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase290(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-eighth '(" + " ".join(str(i) for i in range(1, 151)) + "))", 148)
        self.check("(list-hundred-forty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-fifth-powers '(1 2 3))", 1 + 2**135 + 3**135)
        self.check("(list-sum-hundred-thirty-fifth-powers '())", 0)
        self.check("(list-sum-hundred-thirty-fifth-powers '(-2))", -(2**135))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-three '(133 134 266 399 132))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-three '(133 134 266 399 132))", 798)
        self.check("(list-sum-multiples-of-hundred-thirty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-two '(132 133 264))", 132 * 264)
        self.check("(list-product-multiples-of-hundred-thirty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
