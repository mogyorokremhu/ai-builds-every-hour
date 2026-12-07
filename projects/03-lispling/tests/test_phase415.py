"""Phase 415: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase415(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-third '(" + " ".join(str(i) for i in range(1, 274)) + "))", 273)
        self.check("(list-two-hundred-seventy-third '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixtieth-powers '(1 -1 2))", 1 + 1 + 2**260)
        self.check("(list-sum-two-hundred-sixtieth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-eighth '(258 516 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-eighth '(258 516 100))", 774)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-seventh '(257 514 5))", 257 * 514)
        self.check("(list-product-multiples-of-two-hundred-fifty-seventh '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
