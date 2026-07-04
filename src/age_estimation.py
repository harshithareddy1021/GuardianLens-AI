import cv2
import numpy as np


class AgeEstimator:
    """Simple placeholder age estimator for the first milestone.

    This uses face size relative to the frame to provide a rough estimate
    so the pipeline can run end-to-end before a real trained model is added.
    """

    def __init__(self):
        self.last_age = None

    def estimate_age(self, frame, face_bbox):
        x, y, w, h = face_bbox

        if w <= 0 or h <= 0:
            return {"age": None, "confidence": 0.0, "label": "Unknown"}

        frame_h, frame_w = frame.shape[:2]
        face_area = w * h
        frame_area = frame_w * frame_h
        ratio = face_area / frame_area

        if ratio > 0.16:
            age = 23
            confidence = 0.78
        elif ratio > 0.09:
            age = 16
            confidence = 0.68
        else:
            age = 12
            confidence = 0.6

        self.last_age = age

        return {
            "age": age,
            "confidence": confidence,
            "label": "Adult" if age >= 18 else "Child"
        }
