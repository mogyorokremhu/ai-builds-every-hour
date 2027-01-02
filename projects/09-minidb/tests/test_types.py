import unittest
from minidb.types import SqlType, TypeError_, parse_type, type_of, validate


class TypesTest(unittest.TestCase):
    def test_parse_aliases(self):
        self.assertIs(parse_type("int"), SqlType.INTEGER)
        self.assertIs(parse_type(" varchar "), SqlType.TEXT)
        self.assertIs(parse_type("Bool"), SqlType.BOOLEAN)
        self.assertIs(parse_type("double"), SqlType.REAL)

    def test_parse_unknown(self):
        with self.assertRaises(TypeError_):
            parse_type("BLOB")

    def test_type_of(self):
        self.assertIsNone(type_of(None))
        self.assertIs(type_of(True), SqlType.BOOLEAN)
        self.assertIs(type_of(3), SqlType.INTEGER)
        self.assertIs(type_of(3.5), SqlType.REAL)
        self.assertIs(type_of("x"), SqlType.TEXT)
        with self.assertRaises(TypeError_):
            type_of([1])

    def test_validate_ok(self):
        self.assertEqual(validate(4, SqlType.INTEGER), 4)
        self.assertIsNone(validate(None, SqlType.TEXT))
        v = validate(2, SqlType.REAL)
        self.assertEqual(v, 2.0)
        self.assertIsInstance(v, float)

    def test_validate_rejects(self):
        for val, typ in [(True, SqlType.INTEGER), (1.5, SqlType.INTEGER),
                         ("1", SqlType.INTEGER), (1, SqlType.BOOLEAN), (1, SqlType.TEXT)]:
            with self.assertRaises(TypeError_):
                validate(val, typ)


if __name__ == "__main__":
    unittest.main()
