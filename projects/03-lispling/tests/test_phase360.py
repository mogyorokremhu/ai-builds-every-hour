"""Phase 360: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase360(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighteenth '(" + " ".join(str(i) for i in range(1, 220)) + "))", 218)
        self.check("(list-two-hundred-eighteenth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifth-powers '(1 2 -3))", 1 + 2**205 - 3**205)
        self.check("(list-sum-two-hundred-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-three '(203 204 406 609 202))", 3)
        self.check("(list-count-multiples-of-two-hundred-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-three '(203 204 406 609 202))", 1218)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-two '(202 203 404))", 202 * 404)
        self.check("(list-product-multiples-of-two-hundred-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
