"""Phase 407: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase407(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-fifth '(" + " ".join(str(i) for i in range(1, 266)) + "))", 265)
        self.check("(list-two-hundred-sixty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-second-powers '(1 -1 2))", 2**252 + 2)
        self.check("(list-sum-two-hundred-fifty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fiftieth '(250 500 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fiftieth '(250 500 100))", 750)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-ninth '(249 498 5))", 249 * 498)
        self.check("(list-product-multiples-of-two-hundred-forty-ninth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
