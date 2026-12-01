"""Phase 283: list-hundred-forty-first, list-sum-hundred-twenty-eighth-powers, list-count/sum-multiples-of-hundred-twenty-six, list-product-multiples-of-hundred-twenty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase283(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-forty-first '(" + " ".join(str(i) for i in range(1, 144)) + "))", 141)
        self.check("(list-hundred-forty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-eighth-powers '(1 2 3))", 1 + 2**128 + 3**128)
        self.check("(list-sum-hundred-twenty-eighth-powers '())", 0)
        self.check("(list-sum-hundred-twenty-eighth-powers '(-2))", 2**128)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-six '(126 127 252 378 125))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-six '(126 127 252 378 125))", 756)
        self.check("(list-sum-multiples-of-hundred-twenty-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-five '(125 126 250))", 125 * 250)
        self.check("(list-product-multiples-of-hundred-twenty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
