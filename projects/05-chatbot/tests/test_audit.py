import unittest

from chatbot import (AuditLog, Bot, Channel, FakeGateway, Guild, Message, Permission as P, User,
                     guild_only, has_permission, has_role, is_owner)

OWNER, ALICE, BOB = User(100, "owner"), User(1, "alice"), User(2, "bob")
CH = Channel(10, "general", guild_id=5)
DM = Channel(11, "dm")


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.bot = Bot(FakeGateway())
        self.bot.gateway.connect()
        g = Guild(5, "g", OWNER.id)
        for u in (OWNER, ALICE, BOB):
            g.add_member(u)
        self.bot.add_guild(g)
        self.t = 1000.0
        self.bot.audit = AuditLog(capacity=3, clock=lambda: self.t)
        reg = self.bot.registry

        @reg.command("ban")
        @has_permission(P.BAN_MEMBERS)
        def ban(ctx): return "banned"

        @reg.command("secret")
        @is_owner()
        def secret(ctx): return "42"

        @reg.command("here")
        @guild_only()
        def here(ctx): return "ok"

        @reg.command("modonly")
        @has_role("mod")
        def modonly(ctx): return "ok"

    def run_cmd(self, user, text, ch=CH):
        self.bot.handle_message(Message(len(self.bot.gateway.sent) + 1, user, ch, text))

    def test_denials_recorded_successes_not(self):
        self.run_cmd(OWNER, "!secret")
        self.assertEqual(len(self.bot.audit), 0)
        self.run_cmd(BOB, "!ban")
        e = self.bot.audit.query()[0]
        self.assertEqual((e.command, e.user_id, e.check, e.guild_id, e.channel_id),
                         ("ban", 2, "has_permission", 5, 10))
        self.assertIn("BAN_MEMBERS", e.reason)

    def test_query_filters_and_order(self):
        self.run_cmd(BOB, "!ban")
        self.t += 10
        self.run_cmd(ALICE, "!secret")
        self.t += 10
        self.run_cmd(BOB, "!modonly")
        q = self.bot.audit.query(user_id=2)
        self.assertEqual([e.command for e in q], ["modonly", "ban"])
        self.assertEqual(len(self.bot.audit.query(check="is_owner")), 1)
        self.assertEqual(len(self.bot.audit.query(since=1015)), 1)
        self.assertEqual(len(self.bot.audit.query(limit=2)), 2)

    def test_capacity_and_dm_entries(self):
        for _ in range(4):
            self.run_cmd(BOB, "!ban")
        self.assertEqual(len(self.bot.audit), 3)
        self.assertEqual(self.bot.audit.query()[-1].seq, 2)
        self.run_cmd(BOB, "!here", DM)
        last = self.bot.audit.query()[0]
        self.assertIsNone(last.guild_id)
        self.assertIn("DM", last.render())

    def test_event_summary_json_roundtrip(self):
        seen = []
        self.bot.events.on("command_denied", lambda ctx, entry: seen.append(entry.command))
        self.run_cmd(BOB, "!ban")
        self.run_cmd(BOB, "!secret")
        self.assertEqual(seen, ["ban", "secret"])
        s = self.bot.audit.summary()
        self.assertEqual(s["users"], [("bob", 2)])
        clone = AuditLog.from_json(self.bot.audit.to_json())
        self.assertEqual([e.seq for e in clone], [1, 2])
        self.run_cmd(BOB, "!ban")
        self.assertEqual(self.bot.audit.clear(), 3)

    def test_bad_capacity(self):
        with self.assertRaises(ValueError):
            AuditLog(0)


if __name__ == "__main__":
    unittest.main()
