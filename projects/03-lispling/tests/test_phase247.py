"""Phase 247: list-hundred-fifth, list-sum-ninety-second-powers, list-count/sum-multiples-of-ninety, list-product-multiples-of-eighty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase247(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifth '(" + " ".join(str(i) for i in range(1, 107)) + "))", 105)
        self.check("(list-hundred-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-ninety-second-powers '(1 2 3))", 1 + 2**92 + 3**92)
        self.check("(list-sum-ninety-second-powers '())", 0)
        self.check("(list-sum-ninety-second-powers '(-2))", 2**92)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-ninety '(90 91 180 270 99))", 3)
        self.check("(list-count-multiples-of-ninety '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-ninety '(90 91 180 270 99))", 540)
        self.check("(list-sum-multiples-of-ninety '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-nine '(89 90 178))", 89 * 178)
        self.check("(list-product-multiples-of-eighty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
