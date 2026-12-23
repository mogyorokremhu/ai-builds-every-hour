"""Task 7.7: end-to-end NPC scenarios combining dialogue, trees, gifts, routes and reactions."""
import unittest

from advent import Item
from advent.actors import Actor, add_actor
from advent.dialogue import set_topic
from advent.dialogue_trees import add_tree, flag_set, in_conversation
from advent.game import Game
from advent.gifts import flags_set, gifts_held, set_gift, set_show
from advent.react import set_reaction
from tests.test_verbs import make_ctx

TREE = {
    "start": {"text": 'Mara: "Looking for the vault?"',
              "choices": [("Yes.", "vault"), ("No.", None)]},
    "vault": {"text": 'Mara: "Bring me the brass key."', "sets": ["quest_open"], "choices": []},
}


class NpcScenarioTests(unittest.TestCase):
    def setUp(self):
        self.ctx = make_ctx()
        self.w = self.ctx.world
        add_actor(self.w, Actor("mara", "Mara Vell", "An archivist."), self.ctx.player.location)
        self.game = Game(self.w, self.ctx.player)

    def test_quest_flow_talk_give_flag(self):
        add_tree(self.w, "mara", TREE)
        set_gift(self.w, "mara", "key", '"At last!"', flag="quest_done")
        self.game.submit("talk to mara")
        self.assertTrue(in_conversation(self.w))
        self.game.submit("choose 1")
        self.assertTrue(flag_set(self.w, "quest_open"))
        self.ctx.player.pick_up(self.w, "key")
        out = self.game.submit("give key to mara")
        self.assertIn("At last!", out)
        self.assertIn("quest_done", flags_set(self.w))
        self.assertEqual(gifts_held(self.w, "mara"), ["key"])

    def test_leaving_room_ends_conversation(self):
        add_tree(self.w, "mara", TREE)
        self.game.submit("talk to mara")
        self.assertTrue(in_conversation(self.w))
        self.game.submit("leave talk")
        self.assertFalse(in_conversation(self.w))

    def test_ask_topic_and_show_in_one_session(self):
        set_topic(self.w, "mara", "vault", '"Locked tight."')
        set_show(self.w, "mara", "key", '"I know that key."', flag="key_seen")
        self.ctx.player.pick_up(self.w, "key")
        self.assertIn("Locked tight", self.game.submit("ask mara about vault"))
        self.assertIn("I know that key", self.game.submit("show key to mara"))
        self.assertIn("key", self.ctx.player.inventory)

    def test_reaction_fires_alongside_verb_output(self):
        set_reaction(self.w, "mara", "look", "Mara watches you.")
        out = self.game.submit("look")
        self.assertIn("Mara Vell: Mara watches you.", out)

    def test_unknown_actor_and_topic_do_not_crash(self):
        self.assertTrue(self.game.submit("talk to nobody"))
        self.assertTrue(self.game.submit("ask mara about zzz"))
        self.assertTrue(self.game.submit("give lamp to nobody"))


if __name__ == "__main__":
    unittest.main()
