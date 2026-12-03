"""Phase 326: list-hundred-eighty-fourth, list-sum-hundred-seventy-first-powers, list-count/sum-multiples-of-hundred-sixty-nine, list-product-multiples-of-hundred-sixty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase326(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-fourth '(" + " ".join(str(i) for i in range(1, 186)) + "))", 184)
        self.check("(list-hundred-eighty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-first-powers '(1 2 -3))", 1 + 2**171 - 3**171)
        self.check("(list-sum-hundred-seventy-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-nine '(169 170 338 507 168))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-nine '(169 170 338 507 168))", 1014)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-eight '(168 169 336))", 168 * 336)
        self.check("(list-product-multiples-of-hundred-sixty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
