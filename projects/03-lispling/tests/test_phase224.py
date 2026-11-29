"""Phase 224: list-eighty-second, list-sum-sixty-ninth-powers, list-count/sum-multiples-of-sixty-seven, list-product-multiples-of-sixty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase224(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-second '(" + " ".join(str(i) for i in range(1, 84)) + "))", 82)
        self.check("(list-eighty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-ninth-powers '(1 2 3))", 1 + 2**69 + 3**69)
        self.check("(list-sum-sixty-ninth-powers '())", 0)
        self.check("(list-sum-sixty-ninth-powers '(-2))", -(2**69))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-seven '(67 68 134 201 99))", 3)
        self.check("(list-count-multiples-of-sixty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-seven '(67 68 134 201 99))", 402)
        self.check("(list-sum-multiples-of-sixty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-six '(66 67 132))", 8712)
        self.check("(list-product-multiples-of-sixty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
