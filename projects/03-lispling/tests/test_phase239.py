"""Phase 239: list-ninety-seventh, list-sum-eighty-fourth-powers, list-count/sum-multiples-of-eighty-two, list-product-multiples-of-eighty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase239(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-ninety-seventh '(" + " ".join(str(i) for i in range(1, 99)) + "))", 97)
        self.check("(list-ninety-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-eighty-fourth-powers '(1 2 3))", 1 + 2**84 + 3**84)
        self.check("(list-sum-eighty-fourth-powers '())", 0)
        self.check("(list-sum-eighty-fourth-powers '(-2))", 2**84)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-eighty-two '(82 83 164 246 99))", 3)
        self.check("(list-count-multiples-of-eighty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-eighty-two '(82 83 164 246 99))", 492)
        self.check("(list-sum-multiples-of-eighty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-eighty-one '(81 82 162))", 81 * 162)
        self.check("(list-product-multiples-of-eighty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
