class RiskEngine:

    SEVERITY_POINTS = {
        "low": 10,
        "medium": 20,
        "high": 30,
        "critical": 40
    }

    def calculate(self, alerts):

        score = sum(
            self.SEVERITY_POINTS.get(
                alert.severity, 0
            )
            for alert in alerts
        )

        score = min(score, 100)

        if score >= 80:
            level = "critical"

        elif score >= 60:
            level = "high"

        elif score >= 30:
            level = "medium"

        else:
            level = "low"

        return {
            "score": score,
            "level": level,
            "contributing_alerts": [
                a.alert_id for a in alerts
            ],
            "explanation": (
                f"Risk score {score}/100 based on "
                f"{len(alerts)} detected alerts."
            )
        }
