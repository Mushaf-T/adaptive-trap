class MitreMapper:

    TECHNIQUES = {
        "DET-001": {
            "id": "T1110",
            "name": "Brute Force"
        },

        "DET-002": {
            "id": "T1078",
            "name": "Valid Accounts"
        },

        "DET-003": {
            "id": "T1190",
            "name": "Exploit Public-Facing Application"
        },
       "DET-004": {
            "id": "T1595",
            "name": "Active Scanning",
        },
        "DET-005": {
            "id": "T1190",
            "name": "Exploit Public-Facing Application",
        },
        "DET-006": {
            "id": "T1078",
            "name": "Valid Accounts",
        },
        "DET-007": {
            "id": "T1105",
            "name": "Ingress Tool Transfer",
        },
        
    }

    def map_alerts(self, alerts):

        results = []

        for alert in alerts:

            technique = self.TECHNIQUES.get(
                alert.rule_id
            )

            if not technique:
                continue

            results.append({
                "technique_id": technique["id"],
                "technique_name": technique["name"],
                "rationale": alert.description,
                "supporting_alert_ids": [
                    alert.alert_id
                ],
                "confidence": "low"
            })

        return results
