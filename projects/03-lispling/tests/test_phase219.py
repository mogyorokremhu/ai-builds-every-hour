"""Phase 219: list-seventy-seventh, list-sum-sixty-fourth-powers, list-count/sum-multiples-of-sixty-two, list-product-multiples-of-sixty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase219(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-seventy-seventh '(" + " ".join(str(i) for i in range(1, 79)) + "))", 77)
        self.check("(list-seventy-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-sixty-fourth-powers '(1 2 3))", 1 + 2**64 + 3**64)
        self.check("(list-sum-sixty-fourth-powers '())", 0)
        self.check("(list-sum-sixty-fourth-powers '(-2))", 2**64)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-sixty-two '(62 63 124 186 99))", 3)
        self.check("(list-count-multiples-of-sixty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-sixty-two '(62 63 124 186 99))", 372)
        self.check("(list-sum-multiples-of-sixty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-sixty-one '(61 62 122))", 7442)
        self.check("(list-product-multiples-of-sixty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
