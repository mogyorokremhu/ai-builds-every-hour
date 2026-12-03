"""Phase 331: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase331(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-ninth '(" + " ".join(str(i) for i in range(1, 191)) + "))", 189)
        self.check("(list-hundred-eighty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-sixth-powers '(1 2 -3))", 1 + 2**176 + 3**176)
        self.check("(list-sum-hundred-seventy-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-four '(174 175 348 522 173))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-four '(174 175 348 522 173))", 1044)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-three '(173 174 346))", 173 * 346)
        self.check("(list-product-multiples-of-hundred-seventy-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
