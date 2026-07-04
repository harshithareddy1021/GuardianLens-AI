import cv2

from face_detection import FaceDetector
from age_estimation import AgeEstimator
from decision import DecisionEngine
from liveness import LivenessChecker


def start_camera():
    detector = FaceDetector()
    age_estimator = AgeEstimator()
    decision_engine = DecisionEngine()
    liveness_checker = LivenessChecker()
    challenge_started = False

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Unable to access camera.")
        return

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Error: Couldn't read frame.")
            break

        frame = cv2.flip(frame, 1)
        faces = detector.detect(frame)

        cv2.rectangle(frame, (10, 10), (420, 70), (30, 30, 30), -1)
        cv2.putText(
            frame,
            f"People detected: {len(faces)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        if not faces:
            cv2.rectangle(frame, (10, 80), (520, 125), (0, 0, 180), -1)
            cv2.putText(
                frame,
                "No person detected",
                (20, 105),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )
            cv2.putText(
                frame,
                "Please stand in front of the camera.",
                (20, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )
        else:
            for index, (x, y, w, h) in enumerate(faces, start=1):
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                age_result = age_estimator.estimate_age(frame, (x, y, w, h))

                if not challenge_started:
                    liveness_checker.start()
                    challenge_started = True

                liveness_result = liveness_checker.check(frame, (x, y, w, h))
                decision = decision_engine.decide(age_result, liveness_result)

                age_text = f"Person {index}: Age {age_result['age']}"
                age_box_y = max(0, y - 35)
                cv2.rectangle(frame, (x, age_box_y), (x + 220, age_box_y + 28), (30, 30, 30), -1)
                cv2.putText(
                    frame,
                    age_text,
                    (x + 5, age_box_y + 19),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    2
                )

                status_y = y + h + 8
                cv2.rectangle(frame, (x, status_y), (x + 320, status_y + 28), (60, 60, 60), -1)
                cv2.putText(
                    frame,
                    liveness_result["message"],
                    (x + 5, status_y + 19),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (255, 255, 255),
                    2
                )

                decision_y = y + h + 42
                decision_color = (0, 255, 0) if decision["status"] == "allow" else (0, 0, 255) if decision["status"] == "block" else (0, 165, 255)
                cv2.rectangle(frame, (x, decision_y), (x + 320, decision_y + 28), (30, 30, 30), -1)
                cv2.putText(
                    frame,
                    decision["message"],
                    (x + 5, decision_y + 19),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    decision_color,
                    2
                )

        cv2.rectangle(frame, (10, frame.shape[0] - 45), (220, frame.shape[0] - 10), (30, 30, 30), -1)
        cv2.putText(
            frame,
            "Press q to quit",
            (20, frame.shape[0] - 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.imshow("GuardianLens AI - Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()