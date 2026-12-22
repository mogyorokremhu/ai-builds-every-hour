import unittest

from advent import Item
from advent.containers import Container


class ContainerTests(unittest.TestCase):
    def make(self, **kw):
        return Container("box", "wooden box", "A plain box.", capacity=2, **kw)

    def test_open_close(self):
        c = self.make()
        self.assertFalse(c.is_open)
        self.assertIn("open the", c.open())
        self.assertIn("already open", c.open())
        self.assertIn("close the", c.close())
        self.assertIn("already closed", c.close())

    def test_unopenable_is_always_open(self):
        c = self.make(openable=False)
        self.assertTrue(c.is_open)
        self.assertIn("no lid", c.open())
        self.assertIn("cannot be closed", c.close())

    def test_closed_rejects_items(self):
        c = self.make()
        ok, why = c.can_accept("key")
        self.assertFalse(ok)
        self.assertIn("closed", why)
        with self.assertRaises(ValueError):
            c.add("key")

    def test_capacity(self):
        c = self.make()
        c.open()
        c.add("a")
        c.add("b")
        self.assertEqual(c.free_slots, 0)
        self.assertIn("full", c.can_accept("c")[1])
        self.assertIn("already", c.can_accept("a")[1])
        self.assertIn("itself", c.can_accept("box")[1])

    def test_remove(self):
        c = self.make()
        c.open()
        c.add("a")
        c.remove("a")
        self.assertEqual(c.contents, [])
        with self.assertRaises(KeyError):
            c.remove("a")
        c.add("a")
        c.close()
        with self.assertRaises(ValueError):
            c.remove("a")

    def test_examine(self):
        c = self.make()
        c.open()
        self.assertIn("empty", c.examine())
        c.add("key")
        items = {"key": Item("key", "brass key", "k")}
        self.assertIn("a brass key", c.examine(items.get))
        c.close()
        self.assertNotIn("brass", c.examine(items.get))
        c.transparent = True
        self.assertIn("brass key", c.examine(items.get))

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            Container("x", "x", "x", capacity=-1)


if __name__ == "__main__":
    unittest.main()
