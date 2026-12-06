"""Phase 406: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase406(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-fourth '(" + " ".join(str(i) for i in range(1, 265)) + "))", 264)
        self.check("(list-two-hundred-sixty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-first-powers '(1 -1 2))", 2**251)
        self.check("(list-sum-two-hundred-fifty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-ninth '(249 498 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-ninth '(249 498 100))", 747)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-eighth '(248 496 5))", 248 * 496)
        self.check("(list-product-multiples-of-two-hundred-forty-eighth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
