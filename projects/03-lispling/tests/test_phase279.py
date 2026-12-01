"""Phase 279: list-hundred-thirty-seventh, list-sum-hundred-twenty-fourth-powers, list-count/sum-multiples-of-hundred-twenty-two, list-product-multiples-of-hundred-twenty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase279(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-thirty-seventh '(" + " ".join(str(i) for i in range(1, 141)) + "))", 137)
        self.check("(list-hundred-thirty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-twenty-fourth-powers '(1 2 3))", 1 + 2**124 + 3**124)
        self.check("(list-sum-hundred-twenty-fourth-powers '())", 0)
        self.check("(list-sum-hundred-twenty-fourth-powers '(-2))", 2**124)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-twenty-two '(122 123 244 366 121))", 3)
        self.check("(list-count-multiples-of-hundred-twenty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-twenty-two '(122 123 244 366 121))", 732)
        self.check("(list-sum-multiples-of-hundred-twenty-two '(1 2))", 0)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-twenty-one '(121 122 242))", 121 * 242)
        self.check("(list-product-multiples-of-hundred-twenty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
