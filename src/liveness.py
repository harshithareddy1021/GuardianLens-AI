from src.challenge import ChallengeManager


class LivenessChecker:
    """A challenge-based liveness check for the first prototype."""

    def __init__(self):
        self.challenge_manager = ChallengeManager()
        self.last_status = "pending"

    def start(self):
        challenges = self.challenge_manager.start()
        self.last_status = "pending"
        return challenges

    def check(self, frame, face_bbox=None):
        if not self.challenge_manager.active:
            self.start()

        result = self.challenge_manager.evaluate(face_bbox)
        self.last_status = result["status"]
        return result
