"""Phase 324: list-hundred-eighty-second, list-sum-hundred-sixty-ninth-powers, list-count/sum-multiples-of-hundred-sixty-seven, list-product-multiples-of-hundred-sixty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase324(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-second '(" + " ".join(str(i) for i in range(1, 184)) + "))", 182)
        self.check("(list-hundred-eighty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-ninth-powers '(1 2 -3))", 1 + 2**169 - 3**169)
        self.check("(list-sum-hundred-sixty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-seven '(167 168 334 501 166))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-seven '(167 168 334 501 166))", 1002)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-six '(166 167 332))", 166 * 332)
        self.check("(list-product-multiples-of-hundred-sixty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
