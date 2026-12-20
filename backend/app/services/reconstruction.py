from datetime import datetime

from backend.app.schemas.events import Session


class SessionReconstructor:

    def reconstruct(self, events):

        groups = {}

        for event in events:

            key = (
                event.source_ip,
                event.service,
                event.session_id or "default"
            )

            groups.setdefault(key, []).append(event)

        sessions = []

        for key, items in groups.items():

          items.sort(
                key=lambda x: x.timestamp or ""
            )

            failed = sum(
                e.event_type == "login_failure"
                for e in items
            )

            successful = sum(
                e.event_type == "login_success"
                for e in items
            )

            session_id = (
                key[2]
                if key[2] != "default"
                else f"{key[0]}-{key[1]}"
            )

            sessions.append(
                Session(
                    session_id=session_id,
                    source_ip=key[0],
                    service=key[1],
                    start_time=items[0].timestamp,
                    end_time=items[-1].timestamp,
                    event_ids=[
                        e.event_id for e in items
                    ],
                    event_count=len(items),
                    failed_logins=failed,
                    successful_logins=successful
                )
            )

        return sessions
