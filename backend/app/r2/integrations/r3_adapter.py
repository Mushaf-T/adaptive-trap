
import importlib
from typing import Any

from backend.app.r2.core.config import settings


class IntegrationUnavailable(Exception):
    """Raised when a separately owned module is unavailable."""


def _load_r3():
    if not settings.r3_module:
        raise IntegrationUnavailable(
            "R3 detection module is not configured."
        )

    try:
        return importlib.import_module(settings.r3_module)
    except ImportError as exc:
        raise IntegrationUnavailable(
            "Configured R3 module could not be imported."
        ) from exc


def parse_with_r3(
    content: bytes,
    filename: str,
    source_hint: str | None = None,
) -> Any:
    module = _load_r3()
    parser = getattr(module, "parse_log_content", None)

    if not callable(parser):
        raise IntegrationUnavailable(
            "R3 module does not expose parse_log_content()."
        )

    return parser(content, filename, source_hint)


def analyze_with_r3(events: list[dict]) -> Any:
    if not events:
        raise ValueError("At least one event is required.")

    module = _load_r3()

    analyzer = getattr(module, "analyze_logs", None)

    if not callable(analyzer):
        analyzer = getattr(module, "run_analysis", None)

    if not callable(analyzer):
        raise IntegrationUnavailable(
            "R3 module does not expose analyze_logs()."
        )

    records = []

    for index, event in enumerate(events):
        raw_log = event.get("raw_log")
        service = event.get("service") or event.get("source")
        timestamp = event.get("timestamp")

        if not isinstance(raw_log, str) or not raw_log.strip():
            raise ValueError(
                f"Event {index} is missing its original raw_log."
            )

        if not isinstance(service, str) or service.lower() not in {
            "ssh", "http", "ftp"
        }:
            raise ValueError(
                f"Event {index} has an unsupported service."
            )

        records.append({
            "raw_log": raw_log,
            "service": service.lower(),
            "timestamp": timestamp,
        })

    return analyzer(records)
