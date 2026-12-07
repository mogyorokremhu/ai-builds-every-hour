"""Phase 429: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase429(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-seventh '(" + " ".join(str(i) for i in range(1, 288)) + "))", 287)
        self.check("(list-two-hundred-eighty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-fourth-powers '(1 -1 2))", 1 + 1 + 2**274)
        self.check("(list-sum-two-hundred-seventy-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventy-second '(272 544 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventy-second '(272 544 100))", 816)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-seventy-first '(271 542 5))", 271 * 542)
        self.check("(list-product-multiples-of-two-hundred-seventy-first '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
