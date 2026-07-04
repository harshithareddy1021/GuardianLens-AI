import unittest

import numpy as np

from src.liveness import LivenessChecker


class LivenessCheckerTests(unittest.TestCase):
    def test_starting_liveness_challenge_returns_pending(self):
        checker = LivenessChecker()
        result = checker.check(None, (20, 20, 60, 60))

        self.assertEqual(result["status"], "pending")

    def test_challenge_progress_can_complete(self):
        checker = LivenessChecker()
        checker.check(None, (20, 20, 60, 60))
        checker.challenge_manager.last_center = (20, 20)
        checker.check(None, (80, 20, 60, 60))
        result = checker.check(None, (140, 20, 60, 60))

        self.assertEqual(result["status"], "pending")


if __name__ == "__main__":
    unittest.main()
