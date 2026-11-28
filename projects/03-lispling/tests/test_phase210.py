"""Phase 210: list-sixty-eighth, list-sum-fifty-fifth-powers, list-count/sum-multiples-of-fifty-three, list-product-multiples-of-fifty-two."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase210(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-sixty-eighth '(" + " ".join(str(i) for i in range(1, 71)) + "))", 68)
        self.check("(list-sixty-eighth '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-fifty-fifth-powers '(1 2 3))", 1 + 2**55 + 3**55)
        self.check("(list-sum-fifty-fifth-powers '())", 0)
        self.check("(list-sum-fifty-fifth-powers '(-2))", -(2**55))

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-fifty-three '(53 54 106 159 99))", 3)
        self.check("(list-count-multiples-of-fifty-three '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-fifty-three '(53 54 106 159 99))", 318)
        self.check("(list-sum-multiples-of-fifty-three '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-fifty-two '(52 53 104))", 5408)
        self.check("(list-product-multiples-of-fifty-two '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
