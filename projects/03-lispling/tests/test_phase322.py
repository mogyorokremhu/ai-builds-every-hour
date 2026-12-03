"""Phase 322: list-hundred-eightieth, list-sum-hundred-sixty-seventh-powers, list-count/sum-multiples-of-hundred-sixty-five, list-product-multiples-of-hundred-sixty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase322(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eightieth '(" + " ".join(str(i) for i in range(1, 182)) + "))", 180)
        self.check("(list-hundred-eightieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-seventh-powers '(1 2 -3))", 1 + 2**167 - 3**167)
        self.check("(list-sum-hundred-sixty-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-five '(165 166 330 495 164))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-five '(165 166 330 495 164))", 990)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-four '(164 165 328))", 164 * 328)
        self.check("(list-product-multiples-of-hundred-sixty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
