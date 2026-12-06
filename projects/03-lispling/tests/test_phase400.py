"""Phase 400: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase400(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-eighth '(" + " ".join(str(i) for i in range(1, 259)) + "))", 258)
        self.check("(list-two-hundred-fifty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-forty-fifth-powers '(1 -1 2))", 2**245)
        self.check("(list-sum-two-hundred-forty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-three '(243 486 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-three '(243 486 100))", 729)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-two '(242 484 5))", 242 * 484)
        self.check("(list-product-multiples-of-two-hundred-forty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
