"""Phase 249: list-hundred-seventh, list-sum-ninety-fourth-powers, list-count/sum-multiples-of-ninety-two, list-product-multiples-of-ninety-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase249(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventh '(" + " ".join(str(i) for i in range(1, 109)) + "))", 107)
        self.check("(list-hundred-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-fourth-powers '(1 2 3))", 1 + 2**94 + 3**94)
        self.check("(list-sum-ninety-fourth-powers '())", 0)
        self.check("(list-sum-ninety-fourth-powers '(-2))", 2**94)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-two '(92 93 184 276 99))", 3)
        self.check("(list-count-multiples-of-ninety-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-two '(92 93 184 276 99))", 552)
        self.check("(list-sum-multiples-of-ninety-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-one '(91 92 182))", 91 * 182)
        self.check("(list-product-multiples-of-ninety-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
