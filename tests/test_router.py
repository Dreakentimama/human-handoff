import unittest
from router import queue, route

RULES = [{"pattern": "refund", "reason": "money", "priority": 2}]

class RouterTest(unittest.TestCase):
    def test_routes_and_order(self):
        self.assertEqual(route("Refund please", RULES)["to"], "person")
        self.assertEqual(route("Hello", RULES)["to"], "bot")
        self.assertEqual(queue([{"text": "hi"}, {"text": "refund"}], RULES)[0]["text"], "refund")

    def test_known_weakness_typo(self):
        self.assertEqual(route("I want a refnd", RULES)["to"], "bot")
