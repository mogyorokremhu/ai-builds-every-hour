"""Phase 354: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase354(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twelfth '(" + " ".join(str(i) for i in range(1, 214)) + "))", 212)
        self.check("(list-two-hundred-twelfth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninety-ninth-powers '(1 2 -3))", 1 + 2**199 - 3**199)
        self.check("(list-sum-hundred-ninety-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ninety-seven '(197 198 394 591 196))", 3)
        self.check("(list-count-multiples-of-hundred-ninety-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ninety-seven '(197 198 394 591 196))", 1182)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ninety-six '(196 197 392))", 196 * 392)
        self.check("(list-product-multiples-of-hundred-ninety-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
