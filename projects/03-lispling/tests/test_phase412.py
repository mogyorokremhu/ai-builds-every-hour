"""Phase 412: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase412(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventieth '(" + " ".join(str(i) for i in range(1, 271)) + "))", 270)
        self.check("(list-two-hundred-seventieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-seventh-powers '(1 -1 2))", 2**257)
        self.check("(list-sum-two-hundred-fifty-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-fifth '(255 510 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-fifth '(255 510 100))", 765)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-fourth '(254 508 5))", 254 * 508)
        self.check("(list-product-multiples-of-two-hundred-fifty-fourth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
