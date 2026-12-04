"""Phase 341: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase341(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-ninth '(" + " ".join(str(i) for i in range(1, 201)) + "))", 199)
        self.check("(list-hundred-ninety-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-sixth-powers '(1 2 -3))", 1 + 2**186 + 3**186)
        self.check("(list-sum-hundred-eighty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-four '(184 185 368 552 183))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-four '(184 185 368 552 183))", 1104)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-three '(183 184 366))", 183 * 366)
        self.check("(list-product-multiples-of-hundred-eighty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
