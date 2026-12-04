"""Phase 338: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase338(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-sixth '(" + " ".join(str(i) for i in range(1, 198)) + "))", 196)
        self.check("(list-hundred-ninety-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-third-powers '(1 2 -3))", 1 + 2**183 - 3**183)
        self.check("(list-sum-hundred-eighty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-one '(181 182 362 543 180))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-one '(181 182 362 543 180))", 1086)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty '(180 181 360))", 180 * 360)
        self.check("(list-product-multiples-of-hundred-eighty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
