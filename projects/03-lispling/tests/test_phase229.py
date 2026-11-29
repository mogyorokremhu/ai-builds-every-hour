"""Phase 229: list-eighty-seventh, list-sum-seventy-fourth-powers, list-count/sum-multiples-of-seventy-two, list-product-multiples-of-seventy-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase229(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-eighty-seventh '(" + " ".join(str(i) for i in range(1, 89)) + "))", 87)
        self.check("(list-eighty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-seventy-fourth-powers '(1 2 3))", 1 + 2**74 + 3**74)
        self.check("(list-sum-seventy-fourth-powers '())", 0)
        self.check("(list-sum-seventy-fourth-powers '(-2))", 2**74)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-seventy-two '(72 73 144 216 99))", 3)
        self.check("(list-count-multiples-of-seventy-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-seventy-two '(72 73 144 216 99))", 432)
        self.check("(list-sum-multiples-of-seventy-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-seventy-one '(71 72 142))", 10082)
        self.check("(list-product-multiples-of-seventy-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
