"""Phase 384: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase384(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-forty-second '(" + " ".join(str(i) for i in range(1, 243)) + "))", 242)
        self.check("(list-two-hundred-forty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-twenty-ninth-powers '(1 -1 2))", 2**229)
        self.check("(list-sum-two-hundred-twenty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-twenty-seven '(227 454 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-twenty-seven '(227 454 100))", 681)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-twenty-six '(226 452 5))", 226 * 452)
        self.check("(list-product-multiples-of-two-hundred-twenty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
