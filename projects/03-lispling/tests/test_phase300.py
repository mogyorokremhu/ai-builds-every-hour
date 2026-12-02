"""Phase 300: list-hundred-fifty-eighth, list-sum-hundred-forty-fifth-powers, list-count/sum-multiples-of-hundred-forty-three, list-product-multiples-of-hundred-forty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase300(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-eighth '(" + " ".join(str(i) for i in range(1, 160)) + "))", 158)
        self.check("(list-hundred-fifty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-fifth-powers '(1 2 3))", 1 + 2**145 + 3**145)
        self.check("(list-sum-hundred-forty-fifth-powers '())", 0)
        self.check("(list-sum-hundred-forty-fifth-powers '(-2))", -(2**145))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-forty-three '(143 144 286 429 142))", 3)
        self.check("(list-count-multiples-of-hundred-forty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-forty-three '(143 144 286 429 142))", 858)
        self.check("(list-sum-multiples-of-hundred-forty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-two '(142 143 284))", 142 * 284)
        self.check("(list-product-multiples-of-hundred-forty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
