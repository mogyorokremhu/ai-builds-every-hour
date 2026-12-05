"""Phase 363: nth, power sums, multiples helpers."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase363(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-two-hundred-twenty-first '(" + " ".join(str(i) for i in range(1, 223)) + "))", 221)
        self.check("(list-two-hundred-twenty-first '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-two-hundred-eighth-powers '(1 2 -3))", 1 + 2**208 + 3**208)
        self.check("(list-sum-two-hundred-eighth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-two-hundred-six '(206 207 412 618 205))", 3)
        self.check("(list-count-multiples-of-two-hundred-six '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-two-hundred-six '(206 207 412 618 205))", 1236)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-two-hundred-five '(205 206 410))", 205 * 410)
        self.check("(list-product-multiples-of-two-hundred-five '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
