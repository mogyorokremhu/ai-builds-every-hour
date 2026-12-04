"""Phase 350: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase350(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighth '(" + " ".join(str(i) for i in range(1, 210)) + "))", 208)
        self.check("(list-two-hundred-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-fifth-powers '(1 2 -3))", 1 + 2**195 - 3**195)
        self.check("(list-sum-hundred-ninety-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-three '(193 194 386 579 192))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-three '(193 194 386 579 192))", 1158)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-two '(192 193 384))", 192 * 384)
        self.check("(list-product-multiples-of-hundred-ninety-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
