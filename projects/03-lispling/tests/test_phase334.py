"""Phase 334: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase334(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-second '(" + " ".join(str(i) for i in range(1, 194)) + "))", 192)
        self.check("(list-hundred-ninety-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-ninth-powers '(1 2 -3))", 1 + 2**179 - 3**179)
        self.check("(list-sum-hundred-seventy-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-seven '(177 178 354 531 176))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-seven '(177 178 354 531 176))", 1062)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-six '(176 177 352))", 176 * 352)
        self.check("(list-product-multiples-of-hundred-seventy-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
