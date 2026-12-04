"""Phase 343: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase343(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-first '(" + " ".join(str(i) for i in range(1, 203)) + "))", 201)
        self.check("(list-two-hundred-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-eighty-eighth-powers '(1 2 -3))", 1 + 2**188 + 3**188)
        self.check("(list-sum-hundred-eighty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-eighty-six '(186 187 372 558 185))", 3)
        self.check("(list-count-multiples-of-hundred-eighty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-eighty-six '(186 187 372 558 185))", 1116)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-eighty-five '(185 186 370))", 185 * 370)
        self.check("(list-product-multiples-of-hundred-eighty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
