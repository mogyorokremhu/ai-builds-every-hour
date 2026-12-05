"""Phase 362: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase362(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twentieth '(" + " ".join(str(i) for i in range(1, 222)) + "))", 220)
        self.check("(list-two-hundred-twentieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventh-powers '(1 2 -3))", 1 + 2**207 - 3**207)
        self.check("(list-sum-two-hundred-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-five '(205 206 410 615 204))", 3)
        self.check("(list-count-multiples-of-two-hundred-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-five '(205 206 410 615 204))", 1230)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-four '(204 205 408))", 204 * 408)
        self.check("(list-product-multiples-of-two-hundred-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
