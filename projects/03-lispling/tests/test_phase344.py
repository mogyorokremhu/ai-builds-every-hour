"""Phase 344: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase344(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-second '(" + " ".join(str(i) for i in range(1, 204)) + "))", 202)
        self.check("(list-two-hundred-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-ninth-powers '(1 2 -3))", 1 + 2**189 - 3**189)
        self.check("(list-sum-hundred-eighty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-seven '(187 188 374 561 186))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-seven '(187 188 374 561 186))", 1122)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-six '(186 187 372))", 186 * 372)
        self.check("(list-product-multiples-of-hundred-eighty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
