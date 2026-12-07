"""Phase 414: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase414(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-second '(" + " ".join(str(i) for i in range(1, 273)) + "))", 272)
        self.check("(list-two-hundred-seventy-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-ninth-powers '(1 -1 2))", 1 - 1 + 2**259)
        self.check("(list-sum-two-hundred-fifty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-seventh '(257 514 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-seventh '(257 514 100))", 771)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-sixth '(256 512 5))", 256 * 512)
        self.check("(list-product-multiples-of-two-hundred-fifty-sixth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
