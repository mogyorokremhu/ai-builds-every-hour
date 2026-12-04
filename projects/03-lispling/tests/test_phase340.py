"""Phase 340: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase340(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-eighth '(" + " ".join(str(i) for i in range(1, 200)) + "))", 198)
        self.check("(list-hundred-ninety-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-fifth-powers '(1 2 -3))", 1 + 2**185 - 3**185)
        self.check("(list-sum-hundred-eighty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-three '(183 184 366 549 182))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-three '(183 184 366 549 182))", 1098)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-two '(182 183 364))", 182 * 364)
        self.check("(list-product-multiples-of-hundred-eighty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
