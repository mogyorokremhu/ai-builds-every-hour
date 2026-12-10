import unittest

from chatbot.permissions import ALL, EVERYONE, Permission as P, PermissionError_, PermissionManager

G, OWNER, ALICE, BOB = 1, 100, 1, 2


class PermissionTests(unittest.TestCase):
    def setUp(self):
        self.pm = PermissionManager()
        self.pm.create_role(G, "mod", P.KICK_MEMBERS | P.MANAGE_MESSAGES)
        self.pm.create_role(G, "admin", P.ADMINISTRATOR)

    def test_everyone_can_send_only(self):
        self.assertEqual(self.pm.permissions_for(G, BOB), P.SEND_MESSAGES)
        self.assertEqual([r.name for r in self.pm.roles_of(G, BOB)], [EVERYONE])

    def test_union_of_roles(self):
        self.pm.assign(G, ALICE, "mod")
        self.assertTrue(self.pm.can(G, ALICE, P.KICK_MEMBERS | P.SEND_MESSAGES))
        self.assertFalse(self.pm.can(G, ALICE, P.BAN_MEMBERS))

    def test_admin_and_owner_get_everything(self):
        self.pm.assign(G, ALICE, "admin")
        self.assertEqual(self.pm.permissions_for(G, ALICE), ALL)
        self.assertEqual(self.pm.permissions_for(G, OWNER, owner_id=OWNER), ALL)

    def test_revoke_and_delete_role(self):
        self.pm.assign(G, ALICE, "mod")
        self.assertTrue(self.pm.revoke(G, ALICE, "mod"))
        self.assertFalse(self.pm.revoke(G, ALICE, "mod"))
        self.pm.assign(G, BOB, "mod")
        self.pm.delete_role(G, "mod")
        self.assertFalse(self.pm.has_role(G, BOB, "mod"))

    def test_errors(self):
        with self.assertRaises(PermissionError_):
            self.pm.create_role(G, "mod")
        with self.assertRaises(PermissionError_):
            self.pm.assign(G, ALICE, "ghost")
        with self.assertRaises(PermissionError_):
            self.pm.delete_role(G, EVERYONE)

    def test_hierarchy(self):
        self.pm.assign(G, ALICE, "admin")
        self.pm.assign(G, BOB, "mod")
        self.assertTrue(self.pm.outranks(G, ALICE, BOB, OWNER))
        self.assertFalse(self.pm.outranks(G, BOB, ALICE, OWNER))
        self.assertFalse(self.pm.outranks(G, ALICE, OWNER, OWNER))
        self.assertTrue(self.pm.outranks(G, OWNER, ALICE, OWNER))

    def test_guilds_are_isolated(self):
        self.pm.assign(G, ALICE, "mod")
        self.assertEqual(self.pm.permissions_for(2, ALICE), P.SEND_MESSAGES)


if __name__ == "__main__":
    unittest.main()
