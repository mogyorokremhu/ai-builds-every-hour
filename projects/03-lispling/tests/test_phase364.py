"""Phase 364: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase364(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-second '(" + " ".join(str(i) for i in range(1, 224)) + "))", 222)
        self.check("(list-two-hundred-twenty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-ninth-powers '(1 2 -3))", 1 + 2**209 - 3**209)
        self.check("(list-sum-two-hundred-ninth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-seven '(207 208 414 621 206))", 3)
        self.check("(list-count-multiples-of-two-hundred-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-seven '(207 208 414 621 206))", 1242)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-six '(206 207 412))", 206 * 412)
        self.check("(list-product-multiples-of-two-hundred-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
