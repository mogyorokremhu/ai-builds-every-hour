"""Phase 409: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase409(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-sixty-seventh '(" + " ".join(str(i) for i in range(1, 268)) + "))", 267)
        self.check("(list-two-hundred-sixty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-fifty-fourth-powers '(1 -1 2))", 2**254 + 2)
        self.check("(list-sum-two-hundred-fifty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-fifty-second '(252 504 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-fifty-second '(252 504 100))", 756)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-fifty-first '(251 502 5))", 251 * 502)
        self.check("(list-product-multiples-of-two-hundred-fifty-first '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
