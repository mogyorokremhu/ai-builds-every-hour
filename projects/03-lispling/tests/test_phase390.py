"""Phase 390: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase390(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-eighth '(" + " ".join(str(i) for i in range(1, 249)) + "))", 248)
        self.check("(list-two-hundred-forty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-fifth-powers '(1 -1 2))", 2**235)
        self.check("(list-sum-two-hundred-thirty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-three '(233 466 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-three '(233 466 100))", 699)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-two '(232 464 5))", 232 * 464)
        self.check("(list-product-multiples-of-two-hundred-thirty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
