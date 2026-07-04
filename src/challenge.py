import random


class ChallengeManager:
    """Simple challenge flow for liveness confirmation."""

    ACTIONS = ["look_left", "look_right", "move_up", "move_down"]

    def __init__(self):
        self.current_challenges = []
        self.completed_challenges = []
        self.current_index = 0
        self.active = False
        self.last_center = None

    def start(self):
        self.current_challenges = random.sample(self.ACTIONS, k=2)
        self.completed_challenges = []
        self.current_index = 0
        self.active = True
        self.last_center = None
        return self.current_challenges.copy()

    def reset(self):
        self.current_challenges = []
        self.completed_challenges = []
        self.current_index = 0
        self.active = False
        self.last_center = None

    def get_current_instruction(self):
        if not self.active:
            return "Please face the camera"
        if self.current_index >= len(self.current_challenges):
            return "Liveness challenge completed"
        action = self.current_challenges[self.current_index]
        action_text = {
            "look_left": "Look slightly left",
            "look_right": "Look slightly right",
            "move_up": "Move your head slightly up",
            "move_down": "Move your head slightly down",
        }[action]
        return f"Challenge {self.current_index + 1}/2: {action_text}"

    def evaluate(self, face_bbox):
        if not self.active:
            return {"status": "pending", "message": self.get_current_instruction()}

        if self.current_index >= len(self.current_challenges):
            self.active = False
            return {"status": "pass", "message": "Liveness confirmed"}

        if face_bbox is None:
            return {"status": "pending", "message": "Please face the camera"}

        x, y, w, h = face_bbox
        center = (x + (w / 2), y + (h / 2))

        if self.last_center is None:
            self.last_center = center
            return {"status": "pending", "message": self.get_current_instruction()}

        dx = center[0] - self.last_center[0]
        dy = center[1] - self.last_center[1]
        self.last_center = center

        action = self.current_challenges[self.current_index]
        completed = False

        if action == "look_left" and dx < -20:
            completed = True
        elif action == "look_right" and dx > 20:
            completed = True
        elif action == "move_up" and dy < -20:
            completed = True
        elif action == "move_down" and dy > 20:
            completed = True

        if completed:
            self.completed_challenges.append(action)
            self.current_index += 1
            if self.current_index >= len(self.current_challenges):
                self.active = False
                return {"status": "pass", "message": "Liveness confirmed"}
            return {"status": "pending", "message": self.get_current_instruction()}

        return {"status": "pending", "message": self.get_current_instruction()}
