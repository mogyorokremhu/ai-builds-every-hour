"""Phase 413: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase413(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-seventy-first '(" + " ".join(str(i) for i in range(1, 272)) + "))", 271)
        self.check("(list-two-hundred-seventy-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-eighth-powers '(1 -1 2))", 2 + 2**258)
        self.check("(list-sum-two-hundred-fifty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-sixth '(256 512 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-sixth '(256 512 100))", 768)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-fifth '(255 510 5))", 255 * 510)
        self.check("(list-product-multiples-of-two-hundred-fifty-fifth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
