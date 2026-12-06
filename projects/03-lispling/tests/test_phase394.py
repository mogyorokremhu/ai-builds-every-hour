"""Phase 394: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase394(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-fifty-second '(" + " ".join(str(i) for i in range(1, 253)) + "))", 252)
        self.check("(list-two-hundred-fifty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-thirty-ninth-powers '(1 -1 2))", 2**239)
        self.check("(list-sum-two-hundred-thirty-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-thirty-seven '(237 474 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-thirty-seven '(237 474 100))", 711)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-thirty-six '(236 472 5))", 236 * 472)
        self.check("(list-product-multiples-of-two-hundred-thirty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
