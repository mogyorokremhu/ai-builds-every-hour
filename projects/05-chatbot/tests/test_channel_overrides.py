import unittest

from chatbot.permissions import Permission as P, PermissionError_, PermissionManager

G, C1, C2, OWNER, ALICE, BOB = 1, 10, 20, 100, 1, 2


class ChannelOverrideTests(unittest.TestCase):
    def setUp(self):
        self.pm = PermissionManager()
        self.pm.create_role(G, "mod", P.KICK_MEMBERS | P.MANAGE_MESSAGES)
        self.pm.create_role(G, "muted")
        self.pm.create_role(G, "admin", P.ADMINISTRATOR)
        self.pm.assign(G, ALICE, "mod")

    def test_no_override_is_base(self):
        self.assertEqual(self.pm.permissions_for(G, ALICE, channel_id=C1), self.pm.permissions_for(G, ALICE))

    def test_everyone_deny_send(self):
        self.pm.set_overwrite(G, C1, "@everyone", deny=P.SEND_MESSAGES)
        self.assertFalse(self.pm.can(G, BOB, P.SEND_MESSAGES, channel_id=C1))
        self.assertTrue(self.pm.can(G, BOB, P.SEND_MESSAGES, channel_id=C2))
        self.assertTrue(self.pm.can(G, BOB, P.SEND_MESSAGES))  # no channel -> base

    def test_role_allow_beats_everyone_deny(self):
        self.pm.set_overwrite(G, C1, "@everyone", deny=P.SEND_MESSAGES)
        self.pm.set_overwrite(G, C1, "mod", allow=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(G, ALICE, P.SEND_MESSAGES, channel_id=C1))
        self.assertFalse(self.pm.can(G, BOB, P.SEND_MESSAGES, channel_id=C1))

    def test_user_overwrite_is_last_word(self):
        self.pm.set_overwrite(G, C1, "mod", deny=P.KICK_MEMBERS)
        self.assertFalse(self.pm.can(G, ALICE, P.KICK_MEMBERS, channel_id=C1))
        self.pm.set_overwrite(G, C1, ALICE, allow=P.KICK_MEMBERS)
        self.assertTrue(self.pm.can(G, ALICE, P.KICK_MEMBERS, channel_id=C1))

    def test_role_allow_wins_over_other_role_deny(self):
        self.pm.assign(G, ALICE, "muted")
        self.pm.set_overwrite(G, C1, "muted", deny=P.SEND_MESSAGES)
        self.pm.set_overwrite(G, C1, "mod", allow=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(G, ALICE, P.SEND_MESSAGES, channel_id=C1))

    def test_admin_and_owner_ignore_overrides(self):
        self.pm.assign(G, BOB, "admin")
        self.pm.set_overwrite(G, C1, BOB, deny=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(G, BOB, P.SEND_MESSAGES, channel_id=C1))
        self.pm.set_overwrite(G, C1, OWNER, deny=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(G, OWNER, P.SEND_MESSAGES, owner_id=OWNER, channel_id=C1))

    def test_clear_and_empty(self):
        self.pm.set_overwrite(G, C1, BOB, deny=P.SEND_MESSAGES)
        self.assertTrue(self.pm.clear_overwrite(G, C1, BOB))
        self.assertFalse(self.pm.clear_overwrite(G, C1, BOB))
        self.pm.set_overwrite(G, C1, BOB, deny=P.SEND_MESSAGES)
        self.pm.set_overwrite(G, C1, BOB)  # empty -> removes
        self.assertEqual(self.pm.overwrites_in(G, C1), {})

    def test_errors(self):
        with self.assertRaises(PermissionError_):
            self.pm.set_overwrite(G, C1, "ghost", deny=P.SEND_MESSAGES)
        with self.assertRaises(PermissionError_):
            self.pm.set_overwrite(G, C1, BOB, allow=P.SEND_MESSAGES, deny=P.SEND_MESSAGES)


if __name__ == "__main__":
    unittest.main()
