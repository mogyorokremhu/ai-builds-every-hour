"""Phase 319: list-hundred-seventy-seventh, list-sum-hundred-sixty-fourth-powers, list-count/sum-multiples-of-hundred-sixty-two, list-product-multiples-of-hundred-sixty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase319(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-seventh '(" + " ".join(str(i) for i in range(1, 179)) + "))", 177)
        self.check("(list-hundred-seventy-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-fourth-powers '(1 2 -3))", 1 + 2**164 + 3**164)
        self.check("(list-sum-hundred-sixty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-two '(162 163 324 486 161))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-two '(162 163 324 486 161))", 972)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-one '(161 162 322))", 161 * 322)
        self.check("(list-product-multiples-of-hundred-sixty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
