"""Phase 240: list-ninety-eighth, list-sum-eighty-fifth-powers, list-count/sum-multiples-of-eighty-three, list-product-multiples-of-eighty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase240(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-eighth '(" + " ".join(str(i) for i in range(1, 100)) + "))", 98)
        self.check("(list-ninety-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-fifth-powers '(1 2 3))", 1 + 2**85 + 3**85)
        self.check("(list-sum-eighty-fifth-powers '())", 0)
        self.check("(list-sum-eighty-fifth-powers '(-2))", -(2**85))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-three '(83 84 166 249 99))", 3)
        self.check("(list-count-multiples-of-eighty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-three '(83 84 166 249 99))", 498)
        self.check("(list-sum-multiples-of-eighty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-two '(82 83 164))", 82 * 164)
        self.check("(list-product-multiples-of-eighty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
