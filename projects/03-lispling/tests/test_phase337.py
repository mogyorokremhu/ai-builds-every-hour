"""Phase 337: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase337(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-fifth '(" + " ".join(str(i) for i in range(1, 197)) + "))", 195)
        self.check("(list-hundred-ninety-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-second-powers '(1 2 -3))", 1 + 2**182 + 3**182)
        self.check("(list-sum-hundred-eighty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty '(180 181 360 540 179))", 3)
        self.check("(list-count-multiples-of-hundred-eighty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty '(180 181 360 540 179))", 1080)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-nine '(179 180 358))", 179 * 358)
        self.check("(list-product-multiples-of-hundred-seventy-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
