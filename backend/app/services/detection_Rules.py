from backend.app.schemas.events import DetectionAlert


class DetectionEngine:

    RULES = {
        "DET-001": "SSH Brute Force",
        "DET-002": "SSH Login After Failures",
        "DET-003": "HTTP Path Traversal",
        "DET-004": "HTTP Reconnaissance",
        "DET-005": "HTTP Excessive Errors",
        "DET-006": "Anonymous FTP Login",
        "DET-007": "FTP File Upload"
    }

    def make_alert(
        self,
        rule_id,
        session,
        events,
        severity,
        description
    ):

        return DetectionAlert(
            alert_id=f"{rule_id}-{session.session_id}",
            rule_id=rule_id,
            rule_name=self.RULES[rule_id],
            description=description,
            severity=severity,
            session_id=session.session_id,
            source_ip=session.source_ip,
            evidence_event_ids=[
                e.event_id for e in events
            ],
            evidence=[
                e.raw_log for e in events
            ],
            mitre_candidate_ids=[]
        )

    def detect(self, sessions, events):

        alerts = []

        event_map = {
            e.event_id: e for e in events
        }

        for session in sessions:

            items = [
                event_map[event_id]
                for event_id in session.event_ids
                if event_id in event_map
            ]

            failures = [
                e for e in items
                if e.event_type == "login_failure"
            ]

            successes = [
                e for e in items
                if e.event_type == "login_success"
            ]

            # Rule 1: SSH brute force
            if (
                session.service == "ssh"
                and len(failures) >= 5
            ):
                alerts.append(
                    self.make_alert(
                        "DET-001",
                        session,
                        failures,
                        "high",
                        "Five or more failed SSH logins detected."
                    )
                )

            # Rule 2: Successful SSH login after failures
            if session.service == "ssh" and failures and successes:

                last_failure = max(
                    e.timestamp for e in failures
                )

                first_success = min(
                    e.timestamp for e in successes
                )

                if first_success > last_failure:
                    alerts.append(
                        self.make_alert(
                            "DET-002",
                            session,
                            failures + successes,
                            "critical",
                            "Successful SSH login occurred after failed attempts."
                        )
                    )

            # Rule 3: HTTP path traversal
            traversal_patterns = [
                "../",
                "..%2f",
                "%2e%2e",
                "%252e%252e"
            ]

            if session.service == "http":

                suspicious = [
                    e for e in items
                    if e.path and any(
                        pattern in e.path.lower()
                        for pattern in traversal_patterns
                    )
                ]

                if suspicious:
                    alerts.append(
                        self.make_alert(
                            "DET-003",
                            session,
                            suspicious,
                            "high",
                            "Possible path traversal request detected."
                        )
                    )

            # Rule 4: HTTP reconnaissance
            if session.service == "http":

                paths = {
                    e.path for e in items
                    if e.path
                }

                if len(paths) >= 10:
                    alerts.append(
                        self.make_alert(
                            "DET-004",
                            session,
                            items,
                            "medium",
                            "High number of unique HTTP paths detected."
                        )
                    )

            # Rule 5: HTTP excessive errors
            if session.service == "http":

                errors = [
                    e for e in items
                    if e.status_code is not None
                    and 400 <= e.status_code <= 499
                ]

                if len(errors) >= 10:
                    alerts.append(
                        self.make_alert(
                            "DET-005",
                            session,
                            errors,
                            "medium",
                            "Excessive HTTP 4xx responses detected."
                        )
                    )
# Rule 6: Anonymous FTP login
            if session.service == "ftp":
                anonymous = [
                    e for e in successes
                    if (e.username or "").lower() == "anonymous"
                ]
                if anonymous:
                    alerts.append(
                        self.make_alert(
                            "DET-006",
                            session,
                            anonymous,
                            "medium",
                            "Anonymous FTP login detected.",
                        )
                    )
            # Rule 7: FTP file upload
            uploads = [
                e for e in items
                if e.event_type == "file_upload"
            ]

            if session.service == "ftp" and uploads:
                alerts.append(
                    self.make_alert(
                        "DET-007",
                        session,
                        uploads,
                        "medium",
                        "FTP file upload activity detected."
                    )
                )

        return alerts
