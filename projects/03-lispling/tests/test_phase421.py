"""Phase 421: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase421(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-ninth '(" + " ".join(str(i) for i in range(1, 280)) + "))", 279)
        self.check("(list-two-hundred-seventy-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-sixth-powers '(1 -1 2))", 2 + 2**266)
        self.check("(list-sum-two-hundred-sixty-sixth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-fourth '(264 528 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-fourth '(264 528 100))", 792)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-third '(263 526 5))", 263 * 526)
        self.check("(list-product-multiples-of-two-hundred-sixty-third '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
