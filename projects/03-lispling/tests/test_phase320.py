"""Phase 320: list-hundred-seventy-eighth, list-sum-hundred-sixty-fifth-powers, list-count/sum-multiples-of-hundred-sixty-three, list-product-multiples-of-hundred-sixty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase320(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-seventy-eighth '(" + " ".join(str(i) for i in range(1, 180)) + "))", 178)
        self.check("(list-hundred-seventy-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-sixty-fifth-powers '(1 2 -3))", 1 + 2**165 - 3**165)
        self.check("(list-sum-hundred-sixty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-sixty-three '(163 164 326 489 162))", 3)
        self.check("(list-count-multiples-of-hundred-sixty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-sixty-three '(163 164 326 489 162))", 978)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-sixty-two '(162 163 324))", 162 * 324)
        self.check("(list-product-multiples-of-hundred-sixty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
