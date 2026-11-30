"""Phase 253: list-hundred-eleventh, list-sum-ninety-eighth-powers, list-count/sum-multiples-of-ninety-six, list-product-multiples-of-ninety-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase253(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eleventh '(" + " ".join(str(i) for i in range(1, 121)) + "))", 111)
        self.check("(list-hundred-eleventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-eighth-powers '(1 2 3))", 1 + 2**98 + 3**98)
        self.check("(list-sum-ninety-eighth-powers '())", 0)
        self.check("(list-sum-ninety-eighth-powers '(-2))", 2**98)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety-six '(96 97 192 288 99))", 3)
        self.check("(list-count-multiples-of-ninety-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety-six '(96 97 192 288 99))", 576)
        self.check("(list-sum-multiples-of-ninety-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-ninety-five '(95 96 190))", 95 * 190)
        self.check("(list-product-multiples-of-ninety-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
