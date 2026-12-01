"""Phase 272: list-hundred-thirtieth, list-sum-hundred-seventeenth-powers, list-count/sum-multiples-of-hundred-fifteen, list-product-multiples-of-hundred-fourteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase272(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirtieth '(" + " ".join(str(i) for i in range(1, 132)) + "))", 130)
        self.check("(list-hundred-thirtieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventeenth-powers '(1 2 3))", 1 + 2**117 + 3**117)
        self.check("(list-sum-hundred-seventeenth-powers '())", 0)
        self.check("(list-sum-hundred-seventeenth-powers '(-2))", -(2**117))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifteen '(115 116 230 345 114))", 3)
        self.check("(list-count-multiples-of-hundred-fifteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifteen '(115 116 230 345 114))", 690)
        self.check("(list-sum-multiples-of-hundred-fifteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fourteen '(114 115 228))", 114 * 228)
        self.check("(list-product-multiples-of-hundred-fourteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
