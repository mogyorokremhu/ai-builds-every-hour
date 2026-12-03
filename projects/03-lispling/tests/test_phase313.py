"""Phase 313: list-hundred-seventy-first, list-sum-hundred-fifty-eighth-powers, list-count/sum-multiples-of-hundred-fifty-six, list-product-multiples-of-hundred-fifty-five."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase313(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-first '(" + " ".join(str(i) for i in range(1, 173)) + "))", 171)
        self.check("(list-hundred-seventy-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-eighth-powers '(1 2 -3))", 1 + 2**158 + 3**158)
        self.check("(list-sum-hundred-fifty-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-six '(156 157 312 468 155))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-six '(156 157 312 468 155))", 936)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-five '(155 156 310))", 155 * 310)
        self.check("(list-product-multiples-of-hundred-fifty-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
