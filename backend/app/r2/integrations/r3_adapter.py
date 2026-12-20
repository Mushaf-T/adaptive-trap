
import importlib
from typing import Any

from backend.app.r2.core.config import settings


class IntegrationUnavailable(Exception):
    """Raised when a separately owned module has not yet been connected."""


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
    module = _load_r3()

    analyzer = getattr(module, "run_analysis", None)

    if not callable(analyzer):
        raise IntegrationUnavailable(
            "R3 module does not expose run_analysis()."
        )

    return analyzer(events)

