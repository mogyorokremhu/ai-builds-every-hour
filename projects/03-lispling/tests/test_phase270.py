"""Phase 270: list-hundred-twenty-eighth, list-sum-hundred-fifteenth-powers, list-count/sum-multiples-of-hundred-thirteen, list-product-multiples-of-hundred-twelve."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase270(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-eighth '(" + " ".join(str(i) for i in range(1, 130)) + "))", 128)
        self.check("(list-hundred-twenty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifteenth-powers '(1 2 3))", 1 + 2**115 + 3**115)
        self.check("(list-sum-hundred-fifteenth-powers '())", 0)
        self.check("(list-sum-hundred-fifteenth-powers '(-2))", -(2**115))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirteen '(113 114 226 339 112))", 3)
        self.check("(list-count-multiples-of-hundred-thirteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirteen '(113 114 226 339 112))", 678)
        self.check("(list-sum-multiples-of-hundred-thirteen '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twelve '(112 113 224))", 112 * 224)
        self.check("(list-product-multiples-of-hundred-twelve '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
