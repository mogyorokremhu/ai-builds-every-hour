"""Phase 280: list-hundred-thirty-eighth, list-sum-hundred-twenty-fifth-powers, list-count/sum-multiples-of-hundred-twenty-three, list-product-multiples-of-hundred-twenty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase280(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-eighth '(" + " ".join(str(i) for i in range(1, 141)) + "))", 138)
        self.check("(list-hundred-thirty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-fifth-powers '(1 2 3))", 1 + 2**125 + 3**125)
        self.check("(list-sum-hundred-twenty-fifth-powers '())", 0)
        self.check("(list-sum-hundred-twenty-fifth-powers '(-2))", -(2**125))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-three '(123 124 246 369 122))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-three '(123 124 246 369 122))", 738)
        self.check("(list-sum-multiples-of-hundred-twenty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-two '(122 123 244))", 122 * 244)
        self.check("(list-product-multiples-of-hundred-twenty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
