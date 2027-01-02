import unittest

from minidb.printer import to_sql
from minidb.stream import ParseError
from minidb.update_delete_parser import parse_delete, parse_update


class UpdateTests(unittest.TestCase):
    def test_single_assignment(self):
        s = parse_update("UPDATE t SET a = 1")
        self.assertEqual(s.table, "t")
        self.assertEqual(s.assignments[0].column, "a")
        self.assertIsNone(s.where)

    def test_multiple_assignments_and_where(self):
        s = parse_update("UPDATE t SET a = a + 1, b = 'x' WHERE id = 3;")
        self.assertEqual([a.column for a in s.assignments], ["a", "b"])
        self.assertIsNotNone(s.where)

    def test_roundtrip(self):
        src = "UPDATE t SET a = 1, b = 2 WHERE c > 3;"
        self.assertEqual(to_sql(parse_update(src)), src)

    def test_duplicate_column(self):
        with self.assertRaises(ParseError):
            parse_update("UPDATE t SET a = 1, A = 2")

    def test_missing_set(self):
        with self.assertRaises(ParseError):
            parse_update("UPDATE t a = 1")

    def test_missing_equals(self):
        with self.assertRaises(ParseError):
            parse_update("UPDATE t SET a 1")

    def test_trailing_garbage(self):
        with self.assertRaises(ParseError):
            parse_update("UPDATE t SET a = 1 extra")


class DeleteTests(unittest.TestCase):
    def test_no_where(self):
        s = parse_delete("DELETE FROM t")
        self.assertEqual(s.table, "t")
        self.assertIsNone(s.where)

    def test_where(self):
        s = parse_delete("DELETE FROM t WHERE a = 1 AND b IS NULL;")
        self.assertEqual(s.where.op, "AND")

    def test_roundtrip(self):
        src = "DELETE FROM t WHERE a IN (1, 2);"
        self.assertEqual(to_sql(parse_delete(src)), src)

    def test_missing_from(self):
        with self.assertRaises(ParseError):
            parse_delete("DELETE t")

    def test_trailing_garbage(self):
        with self.assertRaises(ParseError):
            parse_delete("DELETE FROM t WHERE a = 1 junk")


if __name__ == "__main__":
    unittest.main()
