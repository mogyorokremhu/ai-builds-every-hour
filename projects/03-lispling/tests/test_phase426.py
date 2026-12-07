"""Phase 426: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase426(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-fourth '(" + " ".join(str(i) for i in range(1, 285)) + "))", 284)
        self.check("(list-two-hundred-eighty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-first-powers '(1 -1 2))", -1 + 1 + 2**271)
        self.check("(list-sum-two-hundred-seventy-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-ninth '(269 538 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-ninth '(269 538 100))", 807)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-eighth '(268 536 5))", 268 * 536)
        self.check("(list-product-multiples-of-two-hundred-sixty-eighth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
