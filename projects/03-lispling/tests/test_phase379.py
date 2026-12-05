"""Phase 379: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase379(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-seventh '(" + " ".join(str(i) for i in range(1, 238)) + "))", 237)
        self.check("(list-two-hundred-thirty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-fourth-powers '(1 2 -3))", 1 + 2**224 + 3**224)
        self.check("(list-sum-two-hundred-twenty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-two '(221 222 444 666 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-two '(221 222 444 666 211))", 1332)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-one '(220 221 442))", 221 * 442)
        self.check("(list-product-multiples-of-two-hundred-twenty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
