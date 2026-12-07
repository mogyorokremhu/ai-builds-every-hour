"""Phase 423: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase423(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-eighty-first '(" + " ".join(str(i) for i in range(1, 282)) + "))", 281)
        self.check("(list-two-hundred-eighty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-sixty-eighth-powers '(1 -1 2))", 2 + 2**268)
        self.check("(list-sum-two-hundred-sixty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-sixty-sixth '(266 532 100))", 2)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-sixty-sixth '(266 532 100))", 798)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-sixty-fifth '(265 530 5))", 265 * 530)
        self.check("(list-product-multiples-of-two-hundred-sixty-fifth '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
