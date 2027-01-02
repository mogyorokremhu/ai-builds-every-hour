import unittest
from minidb.coercion import cast, coerce_pair, common_type, compare_values, sort_key
from minidb.types import SqlType, TypeError_

I, R, T, B = SqlType.INTEGER, SqlType.REAL, SqlType.TEXT, SqlType.BOOLEAN


class CoercionTest(unittest.TestCase):
    def test_common_type(self):
        self.assertIs(common_type(I, R), R)
        self.assertIs(common_type(None, T), T)
        self.assertIs(common_type(B, B), B)
        self.assertIsNone(common_type(None, None))
        with self.assertRaises(TypeError_):
            common_type(T, I)

    def test_cast_numeric(self):
        self.assertEqual(cast("  42 ", I), 42)
        self.assertEqual(cast(-3.9, I), -3)
        self.assertEqual(cast(True, I), 1)
        self.assertEqual(cast("2.5", R), 2.5)
        self.assertIsNone(cast(None, I))

    def test_cast_text_bool(self):
        self.assertEqual(cast(True, T), "true")
        self.assertEqual(cast(12, T), "12")
        self.assertIs(cast("Yes", B), True)
        self.assertIs(cast("0", B), False)
        self.assertIs(cast(0, B), False)
        self.assertIs(cast(2.5, B), True)

    def test_cast_errors(self):
        for v, t in (("abc", I), ("1.5", I), ("maybe", B), ("x", R)):
            with self.assertRaises(TypeError_):
                cast(v, t)

    def test_coerce_pair(self):
        self.assertEqual(coerce_pair(1, 2.5), (1.0, 2.5))
        self.assertIsInstance(coerce_pair(1, 2.5)[0], float)
        self.assertEqual(coerce_pair(None, "a"), (None, "a"))

    def test_compare_values(self):
        self.assertEqual(compare_values(1, 1.0), 0)
        self.assertEqual(compare_values(2, 1.5), 1)
        self.assertEqual(compare_values("a", "b"), -1)
        self.assertEqual(compare_values(False, True), -1)
        self.assertIsNone(compare_values(None, 1))
        with self.assertRaises(TypeError_):
            compare_values("1", 1)

    def test_sort_key(self):
        vals = ["b", 2, None, 1.5, "a", 1]
        self.assertEqual(sorted(vals, key=sort_key), [None, 1, 1.5, 2, "a", "b"])


if __name__ == "__main__":
    unittest.main()
