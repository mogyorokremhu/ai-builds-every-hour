"""Phase 260: list-hundred-eighteenth, list-sum-hundred-fifth-powers, list-count/sum-multiples-of-hundred-three, list-product-multiples-of-hundred-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase260(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighteenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 118)
        self.check("(list-hundred-eighteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifth-powers '(1 2 3))", 1 + 2**105 + 3**105)
        self.check("(list-sum-hundred-fifth-powers '())", 0)
        self.check("(list-sum-hundred-fifth-powers '(-2))", -(2**105))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-three '(103 104 206 309 100))", 3)
        self.check("(list-count-multiples-of-hundred-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-three '(103 104 206 309 100))", 618)
        self.check("(list-sum-multiples-of-hundred-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-two '(102 103 204))", 102 * 204)
        self.check("(list-product-multiples-of-hundred-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
