"""Phase 220: list-seventy-eighth, list-sum-sixty-fifth-powers, list-count/sum-multiples-of-sixty-three, list-product-multiples-of-sixty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase220(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-eighth '(" + " ".join(str(i) for i in range(1, 80)) + "))", 78)
        self.check("(list-seventy-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-fifth-powers '(1 2 3))", 1 + 2**65 + 3**65)
        self.check("(list-sum-sixty-fifth-powers '())", 0)
        self.check("(list-sum-sixty-fifth-powers '(-2))", -(2**65))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-three '(63 64 126 189 99))", 3)
        self.check("(list-count-multiples-of-sixty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-three '(63 64 126 189 99))", 378)
        self.check("(list-sum-multiples-of-sixty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-two '(62 63 124))", 7688)
        self.check("(list-product-multiples-of-sixty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
