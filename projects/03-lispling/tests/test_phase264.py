"""Phase 264: list-hundred-twenty-second, list-sum-hundred-ninth-powers, list-count/sum-multiples-of-hundred-seven, list-product-multiples-of-hundred-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase264(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-twenty-second '(" + " ".join(str(i) for i in range(1, 124)) + "))", 122)
        self.check("(list-hundred-twenty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-ninth-powers '(1 2 3))", 1 + 2**109 + 3**109)
        self.check("(list-sum-hundred-ninth-powers '())", 0)
        self.check("(list-sum-hundred-ninth-powers '(-2))", -(2**109))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seven '(107 108 214 321 100))", 3)
        self.check("(list-count-multiples-of-hundred-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seven '(107 108 214 321 100))", 642)
        self.check("(list-sum-multiples-of-hundred-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-six '(106 107 212))", 106 * 212)
        self.check("(list-product-multiples-of-hundred-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
