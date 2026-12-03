"""Phase 317: list-hundred-seventy-fifth, list-sum-hundred-sixty-second-powers, list-count/sum-multiples-of-hundred-sixty, list-product-multiples-of-hundred-fifty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase317(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-fifth '(" + " ".join(str(i) for i in range(1, 177)) + "))", 175)
        self.check("(list-hundred-seventy-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-second-powers '(1 2 -3))", 1 + 2**162 + 3**162)
        self.check("(list-sum-hundred-sixty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty '(160 161 320 480 159))", 3)
        self.check("(list-count-multiples-of-hundred-sixty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty '(160 161 320 480 159))", 960)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-nine '(159 160 318))", 159 * 318)
        self.check("(list-product-multiples-of-hundred-fifty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
