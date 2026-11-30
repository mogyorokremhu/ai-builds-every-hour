"""Phase 244: list-hundred-second, list-sum-eighty-ninth-powers, list-count/sum-multiples-of-eighty-seven, list-product-multiples-of-eighty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase244(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-second '(" + " ".join(str(i) for i in range(1, 104)) + "))", 102)
        self.check("(list-hundred-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-ninth-powers '(1 2 3))", 1 + 2**89 + 3**89)
        self.check("(list-sum-eighty-ninth-powers '())", 0)
        self.check("(list-sum-eighty-ninth-powers '(-2))", -(2**89))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-seven '(87 88 174 261 99))", 3)
        self.check("(list-count-multiples-of-eighty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-seven '(87 88 174 261 99))", 522)
        self.check("(list-sum-multiples-of-eighty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-six '(86 87 172))", 86 * 172)
        self.check("(list-product-multiples-of-eighty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
