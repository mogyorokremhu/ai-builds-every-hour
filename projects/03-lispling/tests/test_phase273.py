"""Phase 273: list-hundred-thirty-first, list-sum-hundred-eighteenth-powers, list-count/sum-multiples-of-hundred-sixteen, list-product-multiples-of-hundred-fifteen."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase273(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-first '(" + " ".join(str(i) for i in range(1, 140)) + "))", 131)
        self.check("(list-hundred-thirty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighteenth-powers '(1 2 3))", 1 + 2**118 + 3**118)
        self.check("(list-sum-hundred-eighteenth-powers '())", 0)
        self.check("(list-sum-hundred-eighteenth-powers '(-2))", 2**118)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixteen '(116 117 232 348 115))", 3)
        self.check("(list-count-multiples-of-hundred-sixteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixteen '(116 117 232 348 115))", 696)
        self.check("(list-sum-multiples-of-hundred-sixteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifteen '(115 116 230))", 115 * 230)
        self.check("(list-product-multiples-of-hundred-fifteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
