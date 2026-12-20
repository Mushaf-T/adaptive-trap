class PolicyEngine:

    def generate(self, alerts, risk):

        recommendations = []

        for alert in alerts:

            if alert.rule_id == "DET-001":
                recommendations.append(
                    "Review SSH authentication logs and investigate the source IP."
                )

            elif alert.rule_id == "DET-003":
                recommendations.append(
                    "Inspect the HTTP request and verify file access controls."
                )

            elif alert.rule_id == "DET-006":
                recommendations.append(
                    "Review anonymous FTP access permissions."
                )

            elif alert.rule_id == "DET-007":
                recommendations.append(
                    "Inspect uploaded files in a controlled environment."
                )

       score = (risk or {}).get("score", 0)
        if score >= 80:
            action = "urgent_analyst_review"
            priority = "critical"
        elif score >= 60:
            action = "escalate_for_investigation"
            priority = "high"
        elif score >= 30:
            action = "analyst_investigation"
            priority = "medium"
        else:
            action = "continue_monitoring"
            priority = "low"
        return {
            "recommendations": list(
                dict.fromkeys(recommendations)
            ),
            "escalation": {
                "action": action,
                "priority": priority,
                "reason": "Decision based on the calculated risk score.",
                "simulated": True
            }
        }
