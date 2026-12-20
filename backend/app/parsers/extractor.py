from datetime import datetime

from backend.app.schemas.events import FeatureSet


class FeatureExtractor:

    SUSPICIOUS_COMMANDS = {
        "whoami",
        "passwd",
        "sudo",
        "wget",
        "curl",
        "chmod",
        "nc",
        "netcat"
    }

    def extract(self, sessions, events):

        event_map = {
            e.event_id: e for e in events
        }

        results = []

        for session in sessions:
            items = [
                event_map[event_id]
                for event_id in session.event_ids
                if event_id in event_map
            ]

            users = {
                e.username for e in items
                if e.username
            }

            paths = {
                e.path for e in items
                if e.path
            }

            statuses = {
                e.status_code for e in items
                if e.status_code is not None
            }

            suspicious = sum(
                any(
                    word in (e.command or "").lower()
                    for word in self.SUSPICIOUS_COMMANDS
                )
                for e in items
            )
            def _parse_dt(value):
                dt = datetime.fromisoformat(value)
                if dt.tzinfo is None:
                    return dt
                return dt.astimezone().replace(tzinfo=None)

            start = _parse_dt(session.start_time)
            end = _parse_dt(session.end_time)

            duration = max(
                (end - start).total_seconds(),
                0
            )

            rpm = (
                len(items) * 60 / duration
                if duration > 0
                else float(len(items))
            )

            results.append(
                FeatureSet(
                    session_id=session.session_id,
                    source_ip=session.source_ip,
                    service=session.service,
                    event_count=len(items),
                    failed_logins=session.failed_logins,
                    successful_logins=session.successful_logins,
                    unique_users=len(users),
                    unique_paths=len(paths),
                    unique_status_codes=len(statuses),
                    suspicious_commands=suspicious,
                    session_duration_seconds=duration,
                    requests_per_minute=rpm
                )
            )
        return results
