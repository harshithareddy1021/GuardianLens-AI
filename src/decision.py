class DecisionEngine:
    """Decision logic for the first prototype milestone."""

    def decide(self, age_result, liveness_result=None):
        if not age_result or age_result.get("age") is None:
            return {
                "status": "block",
                "message": "No reliable age estimate available"
            }

        age = age_result["age"]
        confidence = age_result.get("confidence", 0.0)
        liveness_ok = True

        if liveness_result is not None:
            liveness_ok = liveness_result.get("status") == "pass"

        if not liveness_ok:
            return {
                "status": "block",
                "message": "Liveness check failed"
            }

        if age >= 18 and confidence >= 0.7:
            return {
                "status": "allow",
                "message": "Adult detected. Access allowed."
            }

        if age < 13 and confidence >= 0.7:
            return {
                "status": "block",
                "message": "Child detected. Access blocked."
            }

        if 13 <= age < 18 and confidence >= 0.7:
            return {
                "status": "review",
                "message": "Teen detected. Additional verification required."
            }

        return {
            "status": "review",
            "message": "Low confidence or borderline age. Additional verification required."
        }
