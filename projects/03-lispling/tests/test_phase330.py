"""Phase 330: list-hundred-eighty-eighth, list-sum-hundred-seventy-fifth-powers, list-count/sum-multiples-of-hundred-seventy-three, list-product-multiples-of-hundred-seventy-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase330(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-eighty-eighth '(" + " ".join(str(i) for i in range(1, 190)) + "))", 188)
        self.check("(list-hundred-eighty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-seventy-fifth-powers '(1 2 -3))", 1 + 2**175 - 3**175)
        self.check("(list-sum-hundred-seventy-fifth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-seventy-three '(173 174 346 519 172))", 3)
        self.check("(list-count-multiples-of-hundred-seventy-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-seventy-three '(173 174 346 519 172))", 1038)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-seventy-two '(172 173 344))", 172 * 344)
        self.check("(list-product-multiples-of-hundred-seventy-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
