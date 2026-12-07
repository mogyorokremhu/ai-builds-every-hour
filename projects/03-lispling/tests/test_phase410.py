"""Phase 410: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase410(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-eighth '(" + " ".join(str(i) for i in range(1, 269)) + "))", 268)
        self.check("(list-two-hundred-sixty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-fifth-powers '(1 -1 2))", 2**255)
        self.check("(list-sum-two-hundred-fifty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-third '(253 506 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-third '(253 506 100))", 759)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-second '(252 504 5))", 252 * 504)
        self.check("(list-product-multiples-of-two-hundred-fifty-second '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
