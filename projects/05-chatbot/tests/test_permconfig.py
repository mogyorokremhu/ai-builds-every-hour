import json
import tempfile
import unittest
from pathlib import Path

from chatbot.permconfig import dump_dict, load_dict, load_file, save_file
from chatbot.permissions import Permission as P, PermissionError_

CFG = {"guilds": {"5": {
    "roles": {"mod": {"permissions": ["KICK_MEMBERS", "MANAGE_MESSAGES"], "position": 2},
              "@everyone": {"permissions": ["SEND_MESSAGES"]}},
    "members": {"1": ["mod"]},
    "channels": {"10": {"role:@everyone": {"deny": ["SEND_MESSAGES"]},
                        "user:2": {"allow": ["SEND_MESSAGES"]}}}}}}


class PermConfigTests(unittest.TestCase):
    def test_load_resolves(self):
        pm = load_dict(CFG)
        self.assertTrue(pm.can(5, 1, P.KICK_MEMBERS))
        self.assertFalse(pm.can(5, 3, P.SEND_MESSAGES, channel_id=10))
        self.assertTrue(pm.can(5, 2, P.SEND_MESSAGES, channel_id=10))

    def test_roundtrip(self):
        pm = load_dict(CFG)
        again = load_dict(json.loads(json.dumps(dump_dict(pm))))
        self.assertEqual(dump_dict(pm), dump_dict(again))

    def test_file_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "perms.json"
            save_file(load_dict(CFG), path)
            self.assertTrue(load_file(path).can(5, 1, P.MANAGE_MESSAGES))

    def test_errors(self):
        bad = {"guilds": {"1": {"roles": {"x": {"permissions": ["FLY"]}}}}}
        with self.assertRaises(PermissionError_):
            load_dict(bad)
        with self.assertRaises(PermissionError_):
            load_dict({"guilds": {"1": {"channels": {"2": {"team:3": {}}}}}})
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            p.write_text("{nope")
            with self.assertRaises(PermissionError_):
                load_file(p)


if __name__ == "__main__":
    unittest.main()
