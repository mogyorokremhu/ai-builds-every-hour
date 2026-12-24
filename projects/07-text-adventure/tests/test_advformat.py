import unittest
from pathlib import Path

from advent.advformat import (LineKind, classify_line, key_allowed, parse_bool,
                              parse_list)

SAMPLE = Path(__file__).resolve().parent.parent / "worlds" / "cellar.adv"


class ClassifyTests(unittest.TestCase):
    def test_blank_and_comment(self):
        self.assertEqual(classify_line("   ").kind, LineKind.BLANK)
        c = classify_line("# hello")
        self.assertEqual((c.kind, c.value), (LineKind.COMMENT, "hello"))

    def test_headers(self):
        h = classify_line("@room cellar")
        self.assertEqual((h.kind, h.key, h.value), (LineKind.HEADER, "room", "cellar"))
        self.assertEqual(classify_line("@world").kind, LineKind.HEADER)
        self.assertEqual(classify_line("@room").kind, LineKind.INVALID)
        self.assertEqual(classify_line("@world x").kind, LineKind.INVALID)
        self.assertIn("unknown", classify_line("@spell x").message)

    def test_property(self):
        p = classify_line("exit.north: hall | door=d")
        self.assertEqual((p.key, p.value), ("exit.north", "hall | door=d"))
        self.assertEqual(classify_line("description: |").value, "|")

    def test_block_lines(self):
        self.assertEqual(classify_line("  text", in_block=True).value, "text")
        self.assertEqual(classify_line("", in_block=True).kind, LineKind.CONTINUATION)
        self.assertEqual(classify_line("name: x", in_block=True).kind, LineKind.PROPERTY)

    def test_invalid(self):
        self.assertEqual(classify_line("  stray").kind, LineKind.INVALID)
        self.assertEqual(classify_line("what is this").kind, LineKind.INVALID)

    def test_include(self):
        i = classify_line("@include rooms/a.adv")
        self.assertEqual((i.kind, i.key), (LineKind.INCLUDE, "rooms/a.adv"))


class HelperTests(unittest.TestCase):
    def test_key_allowed(self):
        self.assertTrue(key_allowed("room", "exit.up"))
        self.assertFalse(key_allowed("item", "exit.up"))
        self.assertTrue(key_allowed("item", "weight"))
        self.assertFalse(key_allowed("actor", "weight"))

    def test_values(self):
        self.assertTrue(parse_bool("Yes"))
        self.assertFalse(parse_bool("off"))
        with self.assertRaises(ValueError):
            parse_bool("maybe")
        self.assertEqual(parse_list("a, b ,,c"), ("a", "b", "c"))


class SampleFileTests(unittest.TestCase):
    def test_sample_classifies_cleanly(self):
        block = False
        section = ""
        headers = 0
        for line in SAMPLE.read_text(encoding="utf-8").splitlines():
            c = classify_line(line, block)
            self.assertNotEqual(c.kind, LineKind.INVALID, line)
            if c.kind == LineKind.HEADER:
                section, block = c.key, False
                headers += 1
            elif c.kind == LineKind.PROPERTY:
                self.assertTrue(key_allowed(section, c.key), line)
                block = c.value == "|"
        self.assertEqual(headers, 9)


if __name__ == "__main__":
    unittest.main()
