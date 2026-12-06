"""Phase 403: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase403(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-first '(" + " ".join(str(i) for i in range(1, 262)) + "))", 261)
        self.check("(list-two-hundred-sixty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-forty-eighth-powers '(1 -1 2))", 1 + 1 + 2**248)
        self.check("(list-sum-two-hundred-forty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-forty-six '(246 492 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-forty-six '(246 492 100))", 738)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-forty-five '(245 490 5))", 245 * 490)
        self.check("(list-product-multiples-of-two-hundred-forty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
