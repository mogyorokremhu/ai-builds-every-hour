"""Phase 267: list-hundred-twenty-fifth, list-sum-hundred-twelfth-powers, list-count/sum-multiples-of-hundred-ten, list-product-multiples-of-hundred-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase267(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-fifth '(" + " ".join(str(i) for i in range(1, 127)) + "))", 125)
        self.check("(list-hundred-twenty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twelfth-powers '(1 2 3))", 1 + 2**112 + 3**112)
        self.check("(list-sum-hundred-twelfth-powers '())", 0)
        self.check("(list-sum-hundred-twelfth-powers '(-2))", 2**112)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-ten '(110 111 220 330 100))", 3)
        self.check("(list-count-multiples-of-hundred-ten '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-ten '(110 111 220 330 100))", 660)
        self.check("(list-sum-multiples-of-hundred-ten '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-nine '(109 110 218))", 109 * 218)
        self.check("(list-product-multiples-of-hundred-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
