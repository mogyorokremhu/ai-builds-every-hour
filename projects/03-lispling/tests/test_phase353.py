"""Phase 353: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase353(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eleventh '(" + " ".join(str(i) for i in range(1, 213)) + "))", 211)
        self.check("(list-two-hundred-eleventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-eighth-powers '(1 2 -3))", 1 + 2**198 + 3**198)
        self.check("(list-sum-hundred-ninety-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-six '(196 197 392 588 195))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-six '(196 197 392 588 195))", 1176)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-five '(195 196 390))", 195 * 390)
        self.check("(list-product-multiples-of-hundred-ninety-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
