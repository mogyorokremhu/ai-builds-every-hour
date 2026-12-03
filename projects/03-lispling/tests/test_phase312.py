"""Phase 312: list-hundred-seventieth, list-sum-hundred-fifty-seventh-powers, list-count/sum-multiples-of-hundred-fifty-five, list-product-multiples-of-hundred-fifty-four."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase312(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventieth '(" + " ".join(str(i) for i in range(1, 172)) + "))", 170)
        self.check("(list-hundred-seventieth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-seventh-powers '(1 2 -3))", 1 + 2**157 - 3**157)
        self.check("(list-sum-hundred-fifty-seventh-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-five '(155 156 310 465 154))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-five '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-five '(155 156 310 465 154))", 930)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-four '(154 155 308))", 154 * 308)
        self.check("(list-product-multiples-of-hundred-fifty-four '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
