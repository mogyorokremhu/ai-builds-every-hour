"""Phase 304: list-hundred-sixty-second, list-sum-hundred-forty-ninth-powers, list-count/sum-multiples-of-hundred-forty-seven, list-product-multiples-of-hundred-forty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase304(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-second '(" + " ".join(str(i) for i in range(1, 164)) + "))", 162)
        self.check("(list-hundred-sixty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-ninth-powers '(1 2 -3))", 1 + 2**149 - 3**149)
        self.check("(list-sum-hundred-forty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-seven '(147 148 294 441 146))", 3)
        self.check("(list-count-multiples-of-hundred-forty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-seven '(147 148 294 441 146))", 882)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-six '(146 147 292))", 146 * 292)
        self.check("(list-product-multiples-of-hundred-forty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
