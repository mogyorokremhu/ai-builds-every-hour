"""Phase 293: list-hundred-fifty-first, list-sum-hundred-thirty-eighth-powers, list-count/sum-multiples-of-hundred-thirty-six, list-product-multiples-of-hundred-thirty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase293(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-fifty-first '(" + " ".join(str(i) for i in range(1, 153)) + "))", 151)
        self.check("(list-hundred-fifty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-thirty-eighth-powers '(1 2 3))", 1 + 2**138 + 3**138)
        self.check("(list-sum-hundred-thirty-eighth-powers '())", 0)
        self.check("(list-sum-hundred-thirty-eighth-powers '(-2))", 2**138)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-thirty-six '(136 137 272 408 135))", 3)
        self.check("(list-count-multiples-of-hundred-thirty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-thirty-six '(136 137 272 408 135))", 816)
        self.check("(list-sum-multiples-of-hundred-thirty-six '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-thirty-five '(135 136 270))", 135 * 270)
        self.check("(list-product-multiples-of-hundred-thirty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
