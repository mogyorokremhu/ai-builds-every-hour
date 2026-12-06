"""Phase 398: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase398(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-sixth '(" + " ".join(str(i) for i in range(1, 257)) + "))", 256)
        self.check("(list-two-hundred-fifty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-forty-third-powers '(1 -1 2))", 2**243)
        self.check("(list-sum-two-hundred-forty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-one '(241 482 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-one '(241 482 100))", 723)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty '(240 480 5))", 240 * 480)
        self.check("(list-product-multiples-of-two-hundred-forty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
