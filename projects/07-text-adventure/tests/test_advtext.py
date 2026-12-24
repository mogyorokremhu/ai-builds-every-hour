import unittest

from advent.advparser import parse_world
from advent.advtext import count_paragraphs, first_sentence, reflow


class ReflowTests(unittest.TestCase):
    def test_wrapped_lines_join(self):
        self.assertEqual(reflow("one two\nthree four"), "one two three four")

    def test_blank_line_makes_paragraph(self):
        self.assertEqual(reflow("a\nb\n\n\nc"), "a b\n\nc")

    def test_hard_break(self):
        self.assertEqual(reflow("line one\\\nline two"), "line one\nline two")

    def test_verbatim_line(self):
        self.assertEqual(reflow("intro\n!  /\\\n!  \\/\noutro"), "intro\n  /\\\n  \\/\noutro")

    def test_trailing_space_and_edges(self):
        self.assertEqual(reflow("\n\nhi   \n\n"), "hi")
        self.assertEqual(reflow(""), "")

    def test_helpers(self):
        self.assertEqual(count_paragraphs("a\n\nb\n\nc"), 3)
        self.assertEqual(first_sentence("Hello there. More text."), "Hello there.")
        self.assertEqual(first_sentence("No stop"), "No stop")

    def test_parser_reflows_description_only(self):
        src = ("@room r\nname: R\ndescription: |\n  wrapped\n  text\n\n  second\n"
               "@item i\nname: n\ndescription: |\n  keep\n  lines\n")
        spec = parse_world(src)
        self.assertEqual(spec.rooms[0].props["description"], "wrapped text\n\nsecond")
        self.assertEqual(spec.items[0].props["description"], "keep lines")


if __name__ == "__main__":
    unittest.main()
