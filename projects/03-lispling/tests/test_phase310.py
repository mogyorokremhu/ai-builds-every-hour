"""Phase 310: list-hundred-sixty-eighth, list-sum-hundred-fifty-fifth-powers, list-count/sum-multiples-of-hundred-fifty-three, list-product-multiples-of-hundred-fifty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase310(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-eighth '(" + " ".join(str(i) for i in range(1, 170)) + "))", 168)
        self.check("(list-hundred-sixty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-fifth-powers '(1 2 -3))", 1 + 2**155 - 3**155)
        self.check("(list-sum-hundred-fifty-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-three '(153 154 306 459 152))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-three '(153 154 306 459 152))", 918)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-two '(152 153 304))", 152 * 304)
        self.check("(list-product-multiples-of-hundred-fifty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
