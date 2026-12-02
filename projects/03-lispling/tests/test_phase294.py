"""Phase 294: list-hundred-fifty-second, list-sum-hundred-thirty-ninth-powers, list-count/sum-multiples-of-hundred-thirty-seven, list-product-multiples-of-hundred-thirty-six."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase294(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-second '(" + " ".join(str(i) for i in range(1, 154)) + "))", 152)
        self.check("(list-hundred-fifty-second '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-ninth-powers '(1 2 3))", 1 + 2**139 + 3**139)
        self.check("(list-sum-hundred-thirty-ninth-powers '())", 0)
        self.check("(list-sum-hundred-thirty-ninth-powers '(-2))", -(2**139))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-seven '(137 138 274 411 136))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-seven '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-seven '(137 138 274 411 136))", 822)
        self.check("(list-sum-multiples-of-hundred-thirty-seven '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-six '(136 137 272))", 136 * 272)
        self.check("(list-product-multiples-of-hundred-thirty-six '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
