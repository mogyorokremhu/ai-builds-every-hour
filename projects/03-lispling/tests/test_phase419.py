"""Phase 419: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase419(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-seventh '(" + " ".join(str(i) for i in range(1, 278)) + "))", 277)
        self.check("(list-two-hundred-seventy-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-fourth-powers '(1 -1 2))", 2 + 2**264)
        self.check("(list-sum-two-hundred-sixty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-second '(262 524 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-second '(262 524 100))", 786)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-first '(261 522 5))", 261 * 522)
        self.check("(list-product-multiples-of-two-hundred-sixty-first '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
