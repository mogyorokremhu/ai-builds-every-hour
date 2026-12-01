"""Phase 282: list-hundred-fortieth, list-sum-hundred-twenty-seventh-powers, list-count/sum-multiples-of-hundred-twenty-five, list-product-multiples-of-hundred-twenty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase282(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fortieth '(" + " ".join(str(i) for i in range(1, 143)) + "))", 140)
        self.check("(list-hundred-fortieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-seventh-powers '(1 2 3))", 1 + 2**127 + 3**127)
        self.check("(list-sum-hundred-twenty-seventh-powers '())", 0)
        self.check("(list-sum-hundred-twenty-seventh-powers '(-2))", -(2**127))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-five '(125 126 250 375 124))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-five '(125 126 250 375 124))", 750)
        self.check("(list-sum-multiples-of-hundred-twenty-five '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-four '(124 125 248))", 124 * 248)
        self.check("(list-product-multiples-of-hundred-twenty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
