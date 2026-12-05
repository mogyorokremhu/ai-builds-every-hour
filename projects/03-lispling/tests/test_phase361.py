"""Phase 361: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase361(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-nineteenth '(" + " ".join(str(i) for i in range(1, 221)) + "))", 219)
        self.check("(list-two-hundred-nineteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixth-powers '(1 2 -3))", 1 + 2**206 + 3**206)
        self.check("(list-sum-two-hundred-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-four '(204 205 408 612 203))", 3)
        self.check("(list-count-multiples-of-two-hundred-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-four '(204 205 408 612 203))", 1224)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-three '(203 204 406))", 203 * 406)
        self.check("(list-product-multiples-of-two-hundred-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
