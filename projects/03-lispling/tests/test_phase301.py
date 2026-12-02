"""Phase 301: list-hundred-fifty-ninth, list-sum-hundred-forty-sixth-powers, list-count/sum-multiples-of-hundred-forty-four, list-product-multiples-of-hundred-forty-three."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase301(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-ninth '(" + " ".join(str(i) for i in range(1, 161)) + "))", 159)
        self.check("(list-hundred-fifty-ninth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-sixth-powers '(1 2 3))", 1 + 2**146 + 3**146)
        self.check("(list-sum-hundred-forty-sixth-powers '())", 0)
        self.check("(list-sum-hundred-forty-sixth-powers '(-2))", 2**146)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-four '(144 145 288 432 143))", 3)
        self.check("(list-count-multiples-of-hundred-forty-four '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-four '(144 145 288 432 143))", 864)
        self.check("(list-sum-multiples-of-hundred-forty-four '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-three '(143 144 286))", 143 * 286)
        self.check("(list-product-multiples-of-hundred-forty-three '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
