"""Phase 309: list-hundred-sixty-seventh, list-sum-hundred-fifty-fourth-powers, list-count/sum-multiples-of-hundred-fifty-two, list-product-multiples-of-hundred-fifty-one."""
import unittest

from lispling.evaluator import run
from lispling.vm import run_vm

RUNNERS = (("tree", run), ("vm", run_vm))


class TestPhase309(unittest.TestCase):
    def check(self, expr, expected):
        for rn, r in RUNNERS:
            with self.subTest(runner=rn, expr=expr):
                self.assertEqual(r(expr), expected)

    def test_nth(self):
        self.check("(list-hundred-sixty-seventh '(" + " ".join(str(i) for i in range(1, 169)) + "))", 167)
        self.check("(list-hundred-sixty-seventh '(1 2))", [])

    def test_sum_powers(self):
        self.check("(list-sum-hundred-fifty-fourth-powers '(1 2 -3))", 1 + 2**154 + 3**154)
        self.check("(list-sum-hundred-fifty-fourth-powers '())", 0)

    def test_count_multiples(self):
        self.check("(list-count-multiples-of-hundred-fifty-two '(152 153 304 456 151))", 3)
        self.check("(list-count-multiples-of-hundred-fifty-two '())", 0)

    def test_sum_multiples(self):
        self.check("(list-sum-multiples-of-hundred-fifty-two '(152 153 304 456 151))", 912)

    def test_product_multiples(self):
        self.check("(list-product-multiples-of-hundred-fifty-one '(151 152 302))", 151 * 302)
        self.check("(list-product-multiples-of-hundred-fifty-one '(1 2))", 1)


if __name__ == "__main__":
    unittest.main()
