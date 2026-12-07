"""Phase 427: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase427(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-fifth '(" + " ".join(str(i) for i in range(1, 286)) + "))", 285)
        self.check("(list-two-hundred-eighty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventy-second-powers '(1 -1 2))", 1 + 1 + 2**272)
        self.check("(list-sum-two-hundred-seventy-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seventieth '(270 540 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seventieth '(270 540 100))", 810)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-ninth '(269 538 5))", 269 * 538)
        self.check("(list-product-multiples-of-two-hundred-sixty-ninth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
