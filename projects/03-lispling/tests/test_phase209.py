"""Phase 209: list-sixty-seventh, list-sum-fifty-fourth-powers, list-count/sum-multiples-of-fifty-two, list-product-multiples-of-fifty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase209(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-seventh '(" + " ".join(str(i) for i in range(1, 70)) + "))", 67)
        self.check("(list-sixty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-fourth-powers '(1 2 3))", 1 + 2**54 + 3**54)
        self.check("(list-sum-fifty-fourth-powers '())", 0)
        self.check("(list-sum-fifty-fourth-powers '(-2))", 2**54)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-two '(52 53 104 156 99))", 3)
        self.check("(list-count-multiples-of-fifty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-two '(52 53 104 156 99))", 312)
        self.check("(list-sum-multiples-of-fifty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-one '(51 52 102))", 5202)
        self.check("(list-product-multiples-of-fifty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
