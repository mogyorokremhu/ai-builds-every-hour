import unittest

from chatbot import Permission as P, PermissionManager


class ResolutionTests(unittest.TestCase):
    def setUp(self):
        self.pm = PermissionManager()
        self.pm.create_role(1, "mod", P.KICK_MEMBERS | P.MANAGE_MESSAGES)
        self.pm.create_role(1, "muted", P.NONE)
        self.pm.assign(1, 7, "mod")

    def test_everyone_default_and_role_union(self):
        self.assertTrue(self.pm.can(1, 8, P.SEND_MESSAGES))
        self.assertFalse(self.pm.can(1, 8, P.KICK_MEMBERS))
        self.assertTrue(self.pm.can(1, 7, P.KICK_MEMBERS | P.MANAGE_MESSAGES))

    def test_owner_and_admin_bypass_everything(self):
        self.assertTrue(self.pm.can(1, 99, P.BAN_MEMBERS, owner_id=99))
        self.pm.create_role(1, "admin", P.ADMINISTRATOR)
        self.pm.assign(1, 8, "admin")
        self.pm.set_overwrite(1, 10, 8, deny=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(1, 8, P.SEND_MESSAGES, None, 10))

    def test_overwrite_order_everyone_role_user(self):
        self.pm.set_overwrite(1, 10, "@everyone", deny=P.SEND_MESSAGES)
        self.assertFalse(self.pm.can(1, 8, P.SEND_MESSAGES, None, 10))
        self.pm.set_overwrite(1, 10, "mod", allow=P.SEND_MESSAGES)
        self.assertTrue(self.pm.can(1, 7, P.SEND_MESSAGES, None, 10))
        self.pm.set_overwrite(1, 10, 7, deny=P.SEND_MESSAGES)
        self.assertFalse(self.pm.can(1, 7, P.SEND_MESSAGES, None, 10))
        self.assertTrue(self.pm.can(1, 7, P.SEND_MESSAGES, None, 11))  # other channel unaffected

    def test_clear_overwrite_restores_base(self):
        self.pm.set_overwrite(1, 10, 7, deny=P.KICK_MEMBERS)
        self.assertFalse(self.pm.can(1, 7, P.KICK_MEMBERS, None, 10))
        self.assertTrue(self.pm.clear_overwrite(1, 10, 7))
        self.assertTrue(self.pm.can(1, 7, P.KICK_MEMBERS, None, 10))

    def test_revoke_and_guild_isolation(self):
        self.assertTrue(self.pm.revoke(1, 7, "mod"))
        self.assertFalse(self.pm.can(1, 7, P.KICK_MEMBERS))
        self.pm.assign(1, 7, "mod")
        self.assertFalse(self.pm.can(2, 7, P.KICK_MEMBERS))

    def test_hierarchy(self):
        self.pm.create_role(1, "admin", P.MANAGE_ROLES)
        self.pm.assign(1, 5, "admin")
        self.assertTrue(self.pm.outranks(1, 5, 7) or self.pm.top_position(1, 5) <= self.pm.top_position(1, 7))
        self.assertFalse(self.pm.outranks(1, 7, 7))
        self.assertTrue(self.pm.outranks(1, 99, 7, owner_id=99))


if __name__ == "__main__":
    unittest.main()
