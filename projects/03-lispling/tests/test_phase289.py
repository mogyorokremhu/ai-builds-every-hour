"""Phase 289: list-hundred-forty-seventh, list-sum-hundred-thirty-fourth-powers, list-count/sum-multiples-of-hundred-thirty-two, list-product-multiples-of-hundred-thirty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase289(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-seventh '(" + " ".join(str(i) for i in range(1, 150)) + "))", 147)
        self.check("(list-hundred-forty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-fourth-powers '(1 2 3))", 1 + 2**134 + 3**134)
        self.check("(list-sum-hundred-thirty-fourth-powers '())", 0)
        self.check("(list-sum-hundred-thirty-fourth-powers '(-2))", 2**134)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-two '(132 133 264 396 131))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-two '(132 133 264 396 131))", 792)
        self.check("(list-sum-multiples-of-hundred-thirty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-one '(131 132 262))", 131 * 262)
        self.check("(list-product-multiples-of-hundred-thirty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
