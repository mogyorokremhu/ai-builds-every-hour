"""Phase 223: list-eighty-first, list-sum-sixty-eighth-powers, list-count/sum-multiples-of-sixty-six, list-product-multiples-of-sixty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase223(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-first '(" + " ".join(str(i) for i in range(1, 83)) + "))", 81)
        self.check("(list-eighty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-eighth-powers '(1 2 3))", 1 + 2**68 + 3**68)
        self.check("(list-sum-sixty-eighth-powers '())", 0)
        self.check("(list-sum-sixty-eighth-powers '(-2))", 2**68)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-six '(66 67 132 198 99))", 3)
        self.check("(list-count-multiples-of-sixty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-six '(66 67 132 198 99))", 396)
        self.check("(list-sum-multiples-of-sixty-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-five '(65 66 130))", 8450)
        self.check("(list-product-multiples-of-sixty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
