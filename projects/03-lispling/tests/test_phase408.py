"""Phase 408: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase408(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-sixth '(" + " ".join(str(i) for i in range(1, 267)) + "))", 266)
        self.check("(list-two-hundred-sixty-sixth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-third-powers '(1 -1 2))", 2**253)
        self.check("(list-sum-two-hundred-fifty-third-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-first '(251 502 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-first '(251 502 100))", 753)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fiftieth '(250 500 5))", 250 * 500)
        self.check("(list-product-multiples-of-two-hundred-fiftieth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
