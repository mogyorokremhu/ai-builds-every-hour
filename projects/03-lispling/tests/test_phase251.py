"""Phase 251: list-hundred-ninth, list-sum-ninety-sixth-powers, list-count/sum-multiples-of-ninety-four, list-product-multiples-of-ninety-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase251(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninth '(" + " ".join(str(i) for i in range(1, 111)) + "))", 109)
        self.check("(list-hundred-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-sixth-powers '(1 2 3))", 1 + 2**96 + 3**96)
        self.check("(list-sum-ninety-sixth-powers '())", 0)
        self.check("(list-sum-ninety-sixth-powers '(-2))", 2**96)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-four '(94 95 188 282 99))", 3)
        self.check("(list-count-multiples-of-ninety-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-four '(94 95 188 282 99))", 564)
        self.check("(list-sum-multiples-of-ninety-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-three '(93 94 186))", 93 * 186)
        self.check("(list-product-multiples-of-ninety-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
