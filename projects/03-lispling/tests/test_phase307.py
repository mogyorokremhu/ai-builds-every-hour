"""Phase 307: list-hundred-sixty-fifth, list-sum-hundred-fifty-second-powers, list-count/sum-multiples-of-hundred-fifty, list-product-multiples-of-hundred-forty-nine."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase307(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-fifth '(" + " ".join(str(i) for i in range(1, 167)) + "))", 165)
        self.check("(list-hundred-sixty-fifth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-second-powers '(1 2 -3))", 1 + 2**152 + 3**152)
        self.check("(list-sum-hundred-fifty-second-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty '(150 151 300 450 149))", 3)
        self.check("(list-count-multiples-of-hundred-fifty '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty '(150 151 300 450 149))", 900)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-forty-nine '(149 150 298))", 149 * 298)
        self.check("(list-product-multiples-of-hundred-forty-nine '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
