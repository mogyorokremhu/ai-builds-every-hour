import unittest

from advent.stopwords import strip_stopwords
from advent.tokenizer import Token, tokenize, words


class TokenizerTests(unittest.TestCase):
    def test_lowercase_and_punctuation(self):
        self.assertEqual(words("  Take the LAMP!  "), ["take", "the", "lamp"])

    def test_quoted_string_is_one_token(self):
        toks = tokenize('say "Hello There" to troll')
        self.assertEqual([t.text for t in toks], ["say", "Hello There", "to", "troll"])
        self.assertTrue(toks[1].quoted)

    def test_single_quotes_and_apostrophe(self):
        self.assertEqual(words("write 'Hi You' on wall"), ["write", "Hi You", "on", "wall"])
        self.assertEqual(words("take lamp's oil"), ["take", "lamp's", "oil"])

    def test_unterminated_quote(self):
        self.assertEqual(words('say "never ends'), ["say", "never ends"])

    def test_empty(self):
        self.assertEqual(tokenize("   ...  "), [])


class StopwordTests(unittest.TestCase):
    def test_articles_dropped(self):
        self.assertEqual(words_of("take the brass lamp"), ["take", "brass", "lamp"])

    def test_look_at(self):
        self.assertEqual(words_of("please look at the door"), ["look", "door"])

    def test_with_kept(self):
        self.assertEqual(words_of("unlock door with the key"), ["unlock", "door", "with", "key"])
        self.assertEqual(
            [t.text for t in strip_stopwords(tokenize("hit troll with sword"), False)],
            ["hit", "troll", "sword"],
        )

    def test_quoted_untouched(self):
        out = strip_stopwords(tokenize('say "the end"'))
        self.assertEqual(out[-1], Token("the end", True))


def words_of(line):
    return [t.text for t in strip_stopwords(tokenize(line))]


if __name__ == "__main__":
    unittest.main()
