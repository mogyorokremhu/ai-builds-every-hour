"""Phase 378: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase378(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-sixth '(" + " ".join(str(i) for i in range(1, 237)) + "))", 236)
        self.check("(list-two-hundred-thirty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-third-powers '(1 2 -3))", 1 + 2**223 - 3**223)
        self.check("(list-sum-two-hundred-twenty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-one '(220 221 442 663 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty-one '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-one '(220 221 442 663 211))", 1326)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty '(219 220 440))", 220 * 440)
        self.check("(list-product-multiples-of-two-hundred-twenty '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
