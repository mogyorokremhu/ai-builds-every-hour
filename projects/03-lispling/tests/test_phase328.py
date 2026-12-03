"""Phase 328: list-hundred-eighty-sixth, list-sum-hundred-seventy-third-powers, list-count/sum-multiples-of-hundred-seventy-one, list-product-multiples-of-hundred-seventy."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase328(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-sixth '(" + " ".join(str(i) for i in range(1, 188)) + "))", 186)
        self.check("(list-hundred-eighty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-third-powers '(1 2 -3))", 1 + 2**173 - 3**173)
        self.check("(list-sum-hundred-seventy-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-one '(171 172 342 513 170))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-one '(171 172 342 513 170))", 1026)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy '(170 171 340))", 170 * 340)
        self.check("(list-product-multiples-of-hundred-seventy '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
