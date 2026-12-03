"""Phase 314: list-hundred-seventy-second, list-sum-hundred-fifty-ninth-powers, list-count/sum-multiples-of-hundred-fifty-seven, list-product-multiples-of-hundred-fifty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase314(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-second '(" + " ".join(str(i) for i in range(1, 174)) + "))", 172)
        self.check("(list-hundred-seventy-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-ninth-powers '(1 2 -3))", 1 + 2**159 - 3**159)
        self.check("(list-sum-hundred-fifty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-seven '(157 158 314 471 156))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-seven '(157 158 314 471 156))", 942)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-six '(156 157 312))", 156 * 312)
        self.check("(list-product-multiples-of-hundred-fifty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
