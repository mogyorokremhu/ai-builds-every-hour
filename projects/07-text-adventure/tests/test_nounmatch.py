import unittest

from advent.items import Item
from advent.nounmatch import best_matches, match_score, mismatched_adjective, rank_matches


def it(i, name, aliases=()):
    return Item(i, name, "d", aliases=tuple(aliases))


class NounMatchTests(unittest.TestCase):
    def setUp(self):
        self.brass = it("k1", "old brass key", ["rusty thing"])
        self.iron = it("k2", "iron key")
        self.lamp = it("l", "oil lamp", ["lantern"])

    def test_exact_and_alias(self):
        self.assertEqual(match_score(self.brass, "old brass key"), 4)
        self.assertEqual(match_score(self.lamp, "lantern"), 4)

    def test_trailing_part(self):
        self.assertEqual(match_score(self.brass, "brass key"), 3)

    def test_any_order(self):
        self.assertEqual(match_score(self.brass, "brass old"), 2)
        self.assertEqual(match_score(self.brass, "rusty"), 2)

    def test_head_noun_only(self):
        self.assertEqual(match_score(self.brass, "key"), 3)  # trailing single word
        self.assertEqual(match_score(self.lamp, "lamp"), 3)

    def test_no_match(self):
        self.assertEqual(match_score(self.brass, "red key"), 0)
        self.assertEqual(match_score(self.brass, ""), 0)

    def test_rank_prefers_better(self):
        got = rank_matches([self.iron, self.brass], "brass key")
        self.assertEqual(got, [self.brass])
        got = rank_matches([self.iron, self.brass], "key")
        self.assertEqual(got, [self.iron, self.brass])

    def test_best_matches_ties(self):
        self.assertEqual(best_matches([self.iron, self.brass, self.lamp], "key"), [self.iron, self.brass])
        self.assertEqual(best_matches([self.iron], "sword"), [])

    def test_mismatched_adjective(self):
        self.assertEqual(mismatched_adjective([self.brass], "red key"), "red")
        self.assertEqual(mismatched_adjective([self.brass], "brass key"), "")
        self.assertEqual(mismatched_adjective([self.brass], "key"), "")


class LookupIntegration(unittest.TestCase):
    def test_find_visible_adjective_order(self):
        from types import SimpleNamespace
        from advent import item_lookup

        brass = it("k1", "old brass key")
        orig = item_lookup.visible_items
        item_lookup.visible_items = lambda ctx: [brass]
        try:
            self.assertIs(item_lookup.find_visible(None, "brass old key"), brass)
            self.assertIsNone(item_lookup.find_visible(None, "red key"))
        finally:
            item_lookup.visible_items = orig


if __name__ == "__main__":
    unittest.main()
