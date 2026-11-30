"""Phase 243: list-hundred-first, list-sum-eighty-eighth-powers, list-count/sum-multiples-of-eighty-six, list-product-multiples-of-eighty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase243(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-first '(" + " ".join(str(i) for i in range(1, 103)) + "))", 101)
        self.check("(list-hundred-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-eighth-powers '(1 2 3))", 1 + 2**88 + 3**88)
        self.check("(list-sum-eighty-eighth-powers '())", 0)
        self.check("(list-sum-eighty-eighth-powers '(-2))", 2**88)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-six '(86 87 172 258 99))", 3)
        self.check("(list-count-multiples-of-eighty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-six '(86 87 172 258 99))", 516)
        self.check("(list-sum-multiples-of-eighty-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-five '(85 86 170))", 85 * 170)
        self.check("(list-product-multiples-of-eighty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
