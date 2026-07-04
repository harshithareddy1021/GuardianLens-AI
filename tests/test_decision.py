import unittest

from src.decision import DecisionEngine


class DecisionEngineTests(unittest.TestCase):
    def test_allows_high_confidence_adult(self):
        engine = DecisionEngine()
        decision = engine.decide({"age": 28, "confidence": 0.8}, {"status": "pass"})
        self.assertEqual(decision["status"], "allow")

    def test_blocks_high_confidence_child(self):
        engine = DecisionEngine()
        decision = engine.decide({"age": 10, "confidence": 0.8}, {"status": "pass"})
        self.assertEqual(decision["status"], "block")

    def test_requests_review_for_borderline_age(self):
        engine = DecisionEngine()
        decision = engine.decide({"age": 16, "confidence": 0.6}, {"status": "pass"})
        self.assertEqual(decision["status"], "review")


if __name__ == "__main__":
    unittest.main()
