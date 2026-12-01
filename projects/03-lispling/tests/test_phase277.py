"""Phase 277: list-hundred-thirty-fifth, list-sum-hundred-twenty-second-powers, list-count/sum-multiples-of-hundred-twenty, list-product-multiples-of-hundred-nineteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase277(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-fifth '(" + " ".join(str(i) for i in range(1, 140)) + "))", 135)
        self.check("(list-hundred-thirty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-second-powers '(1 2 3))", 1 + 2**122 + 3**122)
        self.check("(list-sum-hundred-twenty-second-powers '())", 0)
        self.check("(list-sum-hundred-twenty-second-powers '(-2))", 2**122)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty '(120 121 240 360 119))", 3)
        self.check("(list-count-multiples-of-hundred-twenty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty '(120 121 240 360 119))", 720)
        self.check("(list-sum-multiples-of-hundred-twenty '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-nineteen '(119 120 238))", 119 * 238)
        self.check("(list-product-multiples-of-hundred-nineteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
