"""Phase 372: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase372(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-thirtieth '(" + " ".join(str(i) for i in range(1, 231)) + "))", 230)
        self.check("(list-two-hundred-thirtieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-seventeenth-powers '(1 2 -3))", 1 + 2**217 - 3**217)
        self.check("(list-sum-two-hundred-seventeenth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifteen '(214 215 430 645 211))", 3)
        self.check("(list-count-multiples-of-two-hundred-fifteen '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifteen '(214 215 430 645 211))", 1290)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fourteen '(213 214 428))", 214 * 428)
        self.check("(list-product-multiples-of-two-hundred-fourteen '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
