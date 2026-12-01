"""Phase 269: list-hundred-twenty-seventh, list-sum-hundred-fourteenth-powers, list-count/sum-multiples-of-hundred-twelve, list-product-multiples-of-hundred-eleven."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase269(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-seventh '(" + " ".join(str(i) for i in range(1, 129)) + "))", 127)
        self.check("(list-hundred-twenty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fourteenth-powers '(1 2 3))", 1 + 2**114 + 3**114)
        self.check("(list-sum-hundred-fourteenth-powers '())", 0)
        self.check("(list-sum-hundred-fourteenth-powers '(-2))", 2**114)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twelve '(112 113 224 336 111))", 3)
        self.check("(list-count-multiples-of-hundred-twelve '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twelve '(112 113 224 336 111))", 672)
        self.check("(list-sum-multiples-of-hundred-twelve '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eleven '(111 112 222))", 111 * 222)
        self.check("(list-product-multiples-of-hundred-eleven '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
