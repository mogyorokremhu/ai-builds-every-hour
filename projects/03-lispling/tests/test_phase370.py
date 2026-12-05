"""Phase 370: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase370(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-eighth '(" + " ".join(str(i) for i in range(1, 229)) + "))", 228)
        self.check("(list-two-hundred-twenty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifteenth-powers '(1 2 -3))", 1 + 2**215 - 3**215)
        self.check("(list-sum-two-hundred-fifteenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirteen '(212 213 426 639 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-thirteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirteen '(212 213 426 639 211))", 1278)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twelve '(211 212 424))", 212 * 424)
        self.check("(list-product-multiples-of-two-hundred-twelve '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
