
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


class SessionReconstructionError(ValueError):
    """Raised when events cannot be grouped into sessions."""


def _parse_timestamp(value: Any) -> datetime:
    """Convert an ISO timestamp into a timezone-aware UTC datetime."""
    try:
        if isinstance(value, datetime):
            parsed = value
        else:
            parsed = datetime.fromisoformat(
                str(value).replace("Z", "+00:00")
            )
    except (ValueError, TypeError, AttributeError) as exc:
        raise SessionReconstructionError(
            f"Invalid event timestamp: {value!r}"
        ) from exc

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    return parsed.astimezone(timezone.utc)


def reconstruct_sessions(
    events: list[dict[str, Any]],
    inactivity_threshold_minutes: int = 30,
) -> list[dict[str, Any]]:
    """
    Reconstruct sessions using explicit session IDs where available.

    Otherwise, correlate events using source IP and source type,
    provided the inactivity threshold is not exceeded.

    Events without either identifier are kept separate to avoid
    incorrectly correlating unrelated activity.
    """
    if not events:
        raise SessionReconstructionError(
            "At least one event is required."
        )

    if not 1 <= inactivity_threshold_minutes <= 1440:
        raise SessionReconstructionError(
            "Inactivity threshold must be between 1 and 1440 minutes."
        )

    grouped: dict[tuple[str, str, str], list[tuple[datetime, dict]]] = {}

    for index, event in enumerate(events, start=1):
        if not isinstance(event, dict):
            raise SessionReconstructionError(
                f"Event {index} must be an object."
            )

        event_id = str(event.get("event_id") or "").strip()
        source = str(event.get("source") or "").strip()
        timestamp_value = event.get("timestamp")

        if not event_id or not source or not timestamp_value:
            raise SessionReconstructionError(
                f"Event {index} must contain event_id, source, and timestamp."
            )

        source_ip = str(event.get("source_ip") or "").strip()
        explicit_session_id = str(
            event.get("session_id") or ""
        ).strip()

        timestamp = _parse_timestamp(timestamp_value)

        if explicit_session_id:
            # Explicit session identifiers provide the strongest
            # available correlation evidence.
            key = ("explicit", source, explicit_session_id)

        elif source_ip:
            # Fall back to source IP and source type.
            key = ("source_ip", source, source_ip)

        else:
            # Do not group events when no correlation identifier exists.
            key = ("isolated", source, event_id)

        grouped.setdefault(key, []).append((timestamp, event))

    threshold_seconds = inactivity_threshold_minutes * 60
    sessions: list[dict[str, Any]] = []

    for key, entries in grouped.items():
        entries.sort(key=lambda item: item[0])

        current_events: list[tuple[datetime, dict]] = []
        previous_time: datetime | None = None

        for timestamp, event in entries:
            gap = (
                (timestamp - previous_time).total_seconds()
                if previous_time is not None
                else None
            )

            # Explicit session IDs remain grouped together.
            # IP-based sessions are split after inactivity.
            should_split = (
                key[0] == "source_ip"
                and current_events
                and gap is not None
                and gap > threshold_seconds
            )

            if should_split:
                sessions.append(
                    _build_session(key, current_events)
                )
                current_events = []

            current_events.append((timestamp, event))
            previous_time = timestamp

        if current_events:
            sessions.append(
                _build_session(key, current_events)
            )

    sessions.sort(key=lambda session: session["start_time"])
    return sessions


def _build_session(
    key: tuple[str, str, str],
    entries: list[tuple[datetime, dict]],
) -> dict[str, Any]:
    """Build a session using the agreed shared interface fields."""
    first_time = entries[0][0]
    last_time = entries[-1][0]

    event_ids = [
        event["event_id"]
        for _, event in entries
    ]

    event_types = sorted({
        str(event.get("event_type"))
        for _, event in entries
        if event.get("event_type")
    })

    if key[0] == "explicit":
        correlation_evidence = [
            "explicit_session_id"
        ]
    elif key[0] == "source_ip":
        correlation_evidence = [
            "source_ip",
            "source",
            "inactivity_threshold",
        ]
    else:
        correlation_evidence = [
            "isolated_event_no_correlation_identifier"
        ]

    return {
        "session_id": str(uuid4()),
        "start_time": first_time.isoformat(),
        "end_time": last_time.isoformat(),
        "event_ids": event_ids,
        "source": key[1],
        "correlation_evidence": correlation_evidence,
        "features": {
            "event_count": len(entries),
            "duration_seconds": int(
                (last_time - first_time).total_seconds()
            ),
            "event_types": event_types,
        },
    }

