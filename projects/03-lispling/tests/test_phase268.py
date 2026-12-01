"""Phase 268: list-hundred-twenty-sixth, list-sum-hundred-thirteenth-powers, list-count/sum-multiples-of-hundred-eleven, list-product-multiples-of-hundred-ten."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase268(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-sixth '(" + " ".join(str(i) for i in range(1, 128)) + "))", 126)
        self.check("(list-hundred-twenty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirteenth-powers '(1 2 3))", 1 + 2**113 + 3**113)
        self.check("(list-sum-hundred-thirteenth-powers '())", 0)
        self.check("(list-sum-hundred-thirteenth-powers '(-2))", -(2**113))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eleven '(111 112 222 333 110))", 3)
        self.check("(list-count-multiples-of-hundred-eleven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eleven '(111 112 222 333 110))", 666)
        self.check("(list-sum-multiples-of-hundred-eleven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-ten '(110 111 220))", 110 * 220)
        self.check("(list-product-multiples-of-hundred-ten '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
