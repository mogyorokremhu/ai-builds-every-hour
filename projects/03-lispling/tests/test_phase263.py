"""Phase 263: list-hundred-twenty-first, list-sum-hundred-eighth-powers, list-count/sum-multiples-of-hundred-six, list-product-multiples-of-hundred-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase263(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-first '(" + " ".join(str(i) for i in range(1, 123)) + "))", 121)
        self.check("(list-hundred-twenty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighth-powers '(1 2 3))", 1 + 2**108 + 3**108)
        self.check("(list-sum-hundred-eighth-powers '())", 0)
        self.check("(list-sum-hundred-eighth-powers '(-2))", 2**108)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-six '(106 107 212 318 100))", 3)
        self.check("(list-count-multiples-of-hundred-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-six '(106 107 212 318 100))", 636)
        self.check("(list-sum-multiples-of-hundred-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-five '(105 106 210))", 105 * 210)
        self.check("(list-product-multiples-of-hundred-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
