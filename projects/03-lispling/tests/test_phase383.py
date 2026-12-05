"""Phase 383: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase383(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-first '(" + " ".join(str(i) for i in range(1, 242)) + "))", 241)
        self.check("(list-two-hundred-forty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-eighth-powers '(1 2 -3))", 1 + 2**228 + 3**228)
        self.check("(list-sum-two-hundred-twenty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-six '(225 226 452 678 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-six '(225 226 452 678 211))", 1356)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-five '(224 225 450))", 225 * 450)
        self.check("(list-product-multiples-of-two-hundred-twenty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
