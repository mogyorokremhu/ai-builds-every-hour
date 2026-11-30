"""Phase 259: list-hundred-seventeenth, list-sum-hundred-fourth-powers, list-count/sum-multiples-of-hundred-two, list-product-multiples-of-hundred-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase259(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventeenth '(" + " ".join(str(i) for i in range(1, 121)) + "))", 117)
        self.check("(list-hundred-seventeenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fourth-powers '(1 2 3))", 1 + 2**104 + 3**104)
        self.check("(list-sum-hundred-fourth-powers '())", 0)
        self.check("(list-sum-hundred-fourth-powers '(-2))", 2**104)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-two '(102 103 204 306 100))", 3)
        self.check("(list-count-multiples-of-hundred-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-two '(102 103 204 306 100))", 612)
        self.check("(list-sum-multiples-of-hundred-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-one '(101 102 202))", 101 * 202)
        self.check("(list-product-multiples-of-hundred-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
