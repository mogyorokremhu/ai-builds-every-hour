"""Phase 393: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase393(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-first '(" + " ".join(str(i) for i in range(1, 252)) + "))", 251)
        self.check("(list-two-hundred-fifty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-eighth-powers '(1 -1 2))", 2 + 2**238)
        self.check("(list-sum-two-hundred-thirty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-six '(236 472 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-six '(236 472 100))", 708)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-five '(235 470 5))", 235 * 470)
        self.check("(list-product-multiples-of-two-hundred-thirty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
