import unittest
from minidb.nulls import (Tri, all_, and_, any_, arith, between, coalesce, compare,
                          from_py, in_list, is_null, is_true, not_, nullif, or_, to_py)

T, F, U = Tri.TRUE, Tri.FALSE, Tri.UNKNOWN


class NullsTest(unittest.TestCase):
    def test_truth_tables(self):
        self.assertEqual([and_(a, b) for a in (T, F, U) for b in (T, F, U)],
                         [T, F, U, F, F, F, U, F, U])
        self.assertEqual([or_(a, b) for a in (T, F, U) for b in (T, F, U)],
                         [T, T, T, T, F, U, T, U, U])
        self.assertEqual([not_(a) for a in (T, F, U)], [F, T, U])

    def test_no_truthiness(self):
        with self.assertRaises(TypeError):
            bool(U)

    def test_conversions(self):
        self.assertIs(from_py(None), U)
        self.assertIsNone(to_py(U))
        self.assertTrue(is_true(T))
        self.assertFalse(is_true(U))

    def test_compare_null(self):
        self.assertIs(compare("=", None, None), U)
        self.assertIs(compare("<", 1, None), U)
        self.assertIs(compare("<=", 2, 2), T)
        self.assertIs(compare("<>", 2, 2), F)
        with self.assertRaises(ValueError):
            compare("~", 1, 2)

    def test_arith(self):
        self.assertIsNone(arith("+", None, 3))
        self.assertEqual(arith("/", 7, 2), 3)
        self.assertEqual(arith("/", 7.0, 2), 3.5)
        with self.assertRaises(ZeroDivisionError):
            arith("/", 1, 0)

    def test_is_null_and_coalesce(self):
        self.assertIs(is_null(None), T)
        self.assertIs(is_null(0), F)
        self.assertEqual(coalesce(None, None, 4, 5), 4)
        self.assertIsNone(coalesce(None))
        self.assertIsNone(nullif(3, 3))
        self.assertEqual(nullif(3, 4), 3)

    def test_in_and_between(self):
        self.assertIs(in_list(1, [1, None]), T)
        self.assertIs(in_list(2, [1, None]), U)
        self.assertIs(in_list(2, [1, 3]), F)
        self.assertIs(in_list(None, []), F)
        self.assertIs(between(5, 1, 10), T)
        self.assertIs(between(5, None, 10), U)
        self.assertIs(between(50, None, 10), F)

    def test_aggregates(self):
        self.assertIs(all_([T, U, T]), U)
        self.assertIs(all_([T, F, U]), F)
        self.assertIs(any_([F, U]), U)
        self.assertIs(any_([]), F)


if __name__ == "__main__":
    unittest.main()
