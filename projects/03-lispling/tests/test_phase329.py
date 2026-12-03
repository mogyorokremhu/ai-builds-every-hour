"""Phase 329: list-hundred-eighty-seventh, list-sum-hundred-seventy-fourth-powers, list-count/sum-multiples-of-hundred-seventy-two, list-product-multiples-of-hundred-seventy-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase329(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-seventh '(" + " ".join(str(i) for i in range(1, 189)) + "))", 187)
        self.check("(list-hundred-eighty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-fourth-powers '(1 2 -3))", 1 + 2**174 + 3**174)
        self.check("(list-sum-hundred-seventy-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-two '(172 173 344 516 171))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-two '(172 173 344 516 171))", 1032)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-one '(171 172 342))", 171 * 342)
        self.check("(list-product-multiples-of-hundred-seventy-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
