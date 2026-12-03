"""Phase 333: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase333(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-first '(" + " ".join(str(i) for i in range(1, 193)) + "))", 191)
        self.check("(list-hundred-ninety-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-eighth-powers '(1 2 -3))", 1 + 2**178 + 3**178)
        self.check("(list-sum-hundred-seventy-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-six '(176 177 352 528 175))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-six '(176 177 352 528 175))", 1056)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-five '(175 176 350))", 175 * 350)
        self.check("(list-product-multiples-of-hundred-seventy-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
