"""Phase 356: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase356(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fourteenth '(" + " ".join(str(i) for i in range(1, 216)) + "))", 214)
        self.check("(list-two-hundred-fourteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-first-powers '(1 2 -3))", 1 + 2**201 - 3**201)
        self.check("(list-sum-two-hundred-first-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-nine '(199 200 398 597 198))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-nine '(199 200 398 597 198))", 1194)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-eight '(198 199 396))", 198 * 396)
        self.check("(list-product-multiples-of-hundred-ninety-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
