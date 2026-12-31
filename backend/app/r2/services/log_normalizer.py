
import csv
import io
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4


class NormalizationError(ValueError):
    """Raised when CSV rows cannot be converted into standard events."""


def _normalize_timestamp(value: str, row_number: int) -> str:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError) as exc:
        raise NormalizationError(
            f"Row {row_number} contains an invalid timestamp."
        ) from exc

    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)

    return parsed.astimezone(timezone.utc).isoformat()


def normalize_csv_content(
    content: bytes,
    source_hint: str | None = None,
) -> list[dict[str, Any]]:
    """Normalize CSV rows while preserving raw logs for R3 analysis."""

    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise NormalizationError(
            "CSV must use UTF-8 text encoding."
        ) from exc

    reader = csv.DictReader(io.StringIO(decoded))

    if not reader.fieldnames:
        raise NormalizationError("CSV header row is missing.")

    headers = {
        header.strip().lower()
        for header in reader.fieldnames
        if header
    }

    events = []

    for row_number, row in enumerate(reader, start=2):
        if not row or all(
            value is None or not str(value).strip()
            for value in row.values()
        ):
            continue

        clean_row = {
            key.strip().lower(): (value or "").strip()
            for key, value in row.items()
            if key
        }

        timestamp_value = clean_row.get("timestamp", "")
        event_type = (
            clean_row.get("event_type")
            or clean_row.get("event")
            or ""
        )

        if not timestamp_value or not event_type:
            raise NormalizationError(
                f"Row {row_number} is missing timestamp or event_type."
            )

        timestamp = _normalize_timestamp(timestamp_value, row_number)

        source = (
            clean_row.get("service")
            or clean_row.get("source")
            or source_hint
            or "sample"
        ).strip().lower()

        raw_log = clean_row.get("raw_log", "")

        if not raw_log:
            raise NormalizationError(
                f"Row {row_number} is missing raw_log. "
                "R3 analysis requires the original log message."
            )

        source_ip = clean_row.get("source_ip") or None
        session_id = clean_row.get("session_id") or None
        username = clean_row.get("username") or None
        method = clean_row.get("method") or None
        path = clean_row.get("path") or None
        user_agent = clean_row.get("user_agent") or None

        status_code = None
        status_value = clean_row.get("status_code", "")

        if status_value:
            try:
                status_code = int(status_value)
            except ValueError as exc:
                raise NormalizationError(
                    f"Row {row_number} has an invalid status_code."
                ) from exc

        events.append({
            "event_id": str(uuid4()),
            "timestamp": timestamp,
            "source": source,
            "service": source,
            "event_type": event_type.lower(),
            "source_ip": source_ip,
            "session_id": session_id,
            "username": username,
            "method": method,
            "path": path,
            "status_code": status_code,
            "user_agent": user_agent,
            "raw_log": raw_log,
            "raw_reference": f"csv-row:{row_number}",
            "attributes": {},
        })

    if not events:
        raise NormalizationError(
            "CSV contains no usable event rows."
        )

    return events
