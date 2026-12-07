"""Phase 416: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase416(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-fourth '(" + " ".join(str(i) for i in range(1, 275)) + "))", 274)
        self.check("(list-two-hundred-seventy-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-first-powers '(1 -1 2))", 1 - 1 + 2**261)
        self.check("(list-sum-two-hundred-sixty-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-ninth '(259 518 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-ninth '(259 518 100))", 777)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-eighth '(258 516 5))", 258 * 516)
        self.check("(list-product-multiples-of-two-hundred-fifty-eighth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
