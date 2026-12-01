"""Phase 271: list-hundred-twenty-ninth, list-sum-hundred-sixteenth-powers, list-count/sum-multiples-of-hundred-fourteen, list-product-multiples-of-hundred-thirteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase271(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-ninth '(" + " ".join(str(i) for i in range(1, 131)) + "))", 129)
        self.check("(list-hundred-twenty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixteenth-powers '(1 2 3))", 1 + 2**116 + 3**116)
        self.check("(list-sum-hundred-sixteenth-powers '())", 0)
        self.check("(list-sum-hundred-sixteenth-powers '(-2))", 2**116)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fourteen '(114 115 228 342 113))", 3)
        self.check("(list-count-multiples-of-hundred-fourteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fourteen '(114 115 228 342 113))", 684)
        self.check("(list-sum-multiples-of-hundred-fourteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirteen '(113 114 226))", 113 * 226)
        self.check("(list-product-multiples-of-hundred-thirteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
