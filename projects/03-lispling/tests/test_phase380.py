"""Phase 380: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase380(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirty-eighth '(" + " ".join(str(i) for i in range(1, 239)) + "))", 238)
        self.check("(list-two-hundred-thirty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-fifth-powers '(1 2 -3))", 1 + 2**225 - 3**225)
        self.check("(list-sum-two-hundred-twenty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-three '(222 223 446 669 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-twenty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-three '(222 223 446 669 211))", 1338)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-two '(221 222 444))", 222 * 444)
        self.check("(list-product-multiples-of-two-hundred-twenty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
