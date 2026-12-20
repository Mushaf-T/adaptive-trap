import importlib
from typing import Any

from backend.app.r2.core.config import settings
from backend.app.r2.integrations.r3_adapter import IntegrationUnavailable


def answer_with_r4(question: str) -> Any:
    """Send a question to the separately owned R4 assistant module."""

    if not settings.r4_module:
        raise IntegrationUnavailable(
            "R4 assistant module is not configured."
        )

    try:
        module = importlib.import_module(settings.r4_module)
    except ImportError as exc:
        raise IntegrationUnavailable(
            "Configured R4 module could not be imported."
        ) from exc

    answerer = getattr(module, "answer_question", None)

    if not callable(answerer):
        raise IntegrationUnavailable(
            "R4 module does not expose answer_question()."
        )

    return answerer(question)

