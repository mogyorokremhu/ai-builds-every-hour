"""Tests for the vocabulary report (task 18.5)."""
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from advent.advinclude import load_file
from advent.vocab import analyse, format_report, main

WORLD = """@world
title: Vocab
start: a
@room a
name: Alpha
description: A dusty hall with a dusty floor.
@item red_key
name: red key
description: A small key.
aliases: ruby
location: a
@item blue_key
name: blue key
description: Another key.
aliases: sapphire
location: a
@item lamp
name: brass lamp
description: Shiny.
aliases: lantern
location: a
@item rock
name: rock
description: Grey.
location: a
"""


class VocabTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = Path(self.dir.name) / "w.adv"
        self.path.write_text(WORLD, encoding="utf-8")
        self.rep = analyse(load_file(self.path))

    def tearDown(self):
        self.dir.cleanup()

    def test_noun_table(self):
        self.assertEqual(self.rep.nouns["lantern"], ["lamp"])
        self.assertEqual(self.rep.nouns["lamp"], ["lamp"])

    def test_shared_head_is_ambiguous(self):
        self.assertEqual(self.rep.ambiguous["key"], ["blue_key", "red_key"])
        self.assertNotIn("lamp", self.rep.ambiguous)

    def test_no_alias(self):
        self.assertEqual(self.rep.no_alias, ["rock"])

    def test_generic_head(self):
        self.assertEqual(self.rep.missing_head, [("blue_key", "key"), ("red_key", "key")])

    def test_top_words_skip_stopwords(self):
        words = dict(self.rep.top_words)
        self.assertEqual(words["dusty"], 2)
        self.assertNotIn("with", words)

    def test_verb_counts(self):
        self.assertGreater(self.rep.verb_count, 10)
        self.assertGreater(self.rep.synonym_count, self.rep.verb_count)

    def test_format_quiet_hides_table(self):
        text = format_report(self.rep, quiet=True)
        self.assertNotIn("Noun words", text)
        self.assertIn("ambiguous: 'key'", text)
        self.assertTrue(text.endswith("note(s)"))

    def test_main_exit_codes(self):
        with redirect_stdout(io.StringIO()) as buf:
            self.assertEqual(main([str(self.path), "--top", "3"]), 1)
        self.assertIn("Noun words", buf.getvalue())
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([]), 2)
            self.assertEqual(main([str(self.path), "--top", "x"]), 2)

    def test_main_bad_file(self):
        bad = Path(self.dir.name) / "bad.adv"
        bad.write_text("@room\n", encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(bad)]), 2)

    def test_shipped_worlds_load(self):
        root = Path(__file__).resolve().parent.parent / "worlds" / "cellar.adv"
        with redirect_stdout(io.StringIO()):
            self.assertIn(main([str(root), "--quiet"]), (0, 1))


if __name__ == "__main__":
    unittest.main()
