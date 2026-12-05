"""Phase 381: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase381(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-ninth '(" + " ".join(str(i) for i in range(1, 240)) + "))", 239)
        self.check("(list-two-hundred-thirty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-sixth-powers '(1 2 -3))", 1 + 2**226 + 3**226)
        self.check("(list-sum-two-hundred-twenty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-four '(223 224 448 672 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-four '(223 224 448 672 211))", 1344)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-three '(222 223 446))", 223 * 446)
        self.check("(list-product-multiples-of-two-hundred-twenty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
