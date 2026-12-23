import unittest

from advent.actors import Actor, add_actor
from advent.darkness import set_dark
from advent.gifts import flags_set, gifts_held, set_gift, set_show, split_args
from advent.verbs import registry
from tests.test_verbs import make_ctx


class GiftTests(unittest.TestCase):
    def setUp(self):
        import advent.game  # noqa: F401
        self.ctx = make_ctx()
        self.w = self.ctx.world
        add_actor(self.w, Actor("mara", "Mara Vell", "An archivist."), "hall")
        self.ctx.player.pick_up(self.w, "key")
        set_gift(self.w, "mara", "key", '"My old key!"', flag="key_returned")
        set_show(self.w, "mara", "key", '"That looks familiar."', flag="key_seen")

    def run_(self, line):
        return registry.run_line(self.ctx, line)

    def test_split_args(self):
        self.assertEqual(split_args("give the key to mara"), ("key", "mara"))
        self.assertEqual(split_args("give mara the key"), ("mara key", ""))

    def test_give_accepts_and_sets_flag(self):
        out = self.run_("give key to mara")
        self.assertIn("My old key", out)
        self.assertNotIn("key", self.ctx.player.inventory)
        self.assertEqual(gifts_held(self.w, "mara"), ["key"])
        self.assertIn("key_returned", flags_set(self.w))

    def test_give_actor_first_form(self):
        self.assertIn("You give the brass key", self.run_("give mara the key"))

    def test_refusal_keeps_item(self):
        set_gift(self.w, "mara", "key", '"Not that one."', accept=False)
        self.assertIn("won't take", self.run_("give key to mara"))
        self.assertIn("key", self.ctx.player.inventory)

    def test_unruled_gift_declined(self):
        self.assertIn("politely declines", self.run_("give lamp to mara"))
        self.assertIn("lamp", self.ctx.player.inventory)

    def test_show_keeps_item(self):
        out = self.run_("show key to mara")
        self.assertIn("looks familiar", out)
        self.assertIn("key", self.ctx.player.inventory)
        self.assertIn("key_seen", flags_set(self.w))
        self.assertIn("shrugs", self.run_("show lamp to mara"))

    def test_errors(self):
        self.assertIn("what", self.run_("give").lower())
        self.assertIn("don't see anyone", self.run_("give key to bob"))
        self.run_("drop key")
        self.assertIn("aren't carrying", self.run_("give key to mara"))
