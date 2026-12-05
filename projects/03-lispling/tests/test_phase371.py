"""Phase 371: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase371(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-ninth '(" + " ".join(str(i) for i in range(1, 230)) + "))", 229)
        self.check("(list-two-hundred-twenty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixteenth-powers '(1 2 -3))", 1 + 2**216 + 3**216)
        self.check("(list-sum-two-hundred-sixteenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fourteen '(213 214 428 642 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-fourteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fourteen '(213 214 428 642 211))", 1284)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirteen '(212 213 426))", 213 * 426)
        self.check("(list-product-multiples-of-two-hundred-thirteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
