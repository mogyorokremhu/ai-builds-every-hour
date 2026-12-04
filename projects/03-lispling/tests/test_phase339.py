"""Phase 339: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase339(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-ninety-seventh '(" + " ".join(str(i) for i in range(1, 199)) + "))", 197)
        self.check("(list-hundred-ninety-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-fourth-powers '(1 2 -3))", 1 + 2**184 + 3**184)
        self.check("(list-sum-hundred-eighty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-two '(182 183 364 546 181))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-two '(182 183 364 546 181))", 1092)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-one '(181 182 362))", 181 * 362)
        self.check("(list-product-multiples-of-hundred-eighty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
