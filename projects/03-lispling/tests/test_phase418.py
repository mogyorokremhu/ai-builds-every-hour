"""Phase 418: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase418(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-sixth '(" + " ".join(str(i) for i in range(1, 277)) + "))", 276)
        self.check("(list-two-hundred-seventy-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-third-powers '(1 -1 2))", 2**263)
        self.check("(list-sum-two-hundred-sixty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-first '(261 522 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-first '(261 522 100))", 783)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixtieth '(260 520 5))", 260 * 520)
        self.check("(list-product-multiples-of-two-hundred-sixtieth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
