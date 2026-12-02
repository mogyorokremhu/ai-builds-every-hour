"""Phase 296: list-hundred-fifty-fourth, list-sum-hundred-forty-first-powers, list-count/sum-multiples-of-hundred-thirty-nine, list-product-multiples-of-hundred-thirty-eight."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase296(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-fourth '(" + " ".join(str(i) for i in range(1, 156)) + "))", 154)
        self.check("(list-hundred-fifty-fourth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-forty-first-powers '(1 2 3))", 1 + 2**141 + 3**141)
        self.check("(list-sum-hundred-forty-first-powers '())", 0)
        self.check("(list-sum-hundred-forty-first-powers '(-2))", -(2**141))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-nine '(139 140 278 417 138))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-nine '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-nine '(139 140 278 417 138))", 834)
        self.check("(list-sum-multiples-of-hundred-thirty-nine '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-eight '(138 139 276))", 138 * 276)
        self.check("(list-product-multiples-of-hundred-thirty-eight '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
