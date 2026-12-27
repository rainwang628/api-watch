import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import core
import probes


class ApiWatchSmokeTest(unittest.TestCase):
    def test_example_config_loads(self):
        cfg = core.load_config(str(ROOT / "config.example.json"))
        self.assertEqual(cfg["panel"]["port"], 8787)
        self.assertGreater(len(cfg["channels"]), 0)

    def test_openai_body_and_reply_parsing(self):
        ch = {"api": "openai"}
        messages = [{"role": "user", "content": "ping"}]
        body = core.build_body(ch, "test-model", messages, max_tokens=8)
        self.assertEqual(body["model"], "test-model")
        self.assertEqual(body["messages"], messages)
        self.assertFalse(body["stream"])
        payload = {"choices": [{"message": {"content": "pong"}}]}
        self.assertEqual(core.parse_reply(ch, payload), "pong")

    def test_probe_answers_are_deterministic(self):
        self.assertEqual(probes.PROBES[0]["expected"], 15)
        self.assertEqual(probes.PROBES[1]["expected"], 271)
        self.assertEqual(probes.PROBES[2]["expected"], 1368)
        self.assertEqual(probes.extract_int("答案：3,970"), 3970)


if __name__ == "__main__":
    unittest.main()
