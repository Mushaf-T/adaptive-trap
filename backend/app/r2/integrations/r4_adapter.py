import importlib
from typing import Any

from backend.app.r2.core.config import settings
from backend.app.r2.integrations.r3_adapter import IntegrationUnavailable


_r4_engine = None


def _get_r4_engine():
    """Load and initialize the separately owned R4 RAG engine."""

    global _r4_engine

    if not settings.r4_module:
        raise IntegrationUnavailable(
            "R4 assistant module is not configured."
        )

    if _r4_engine is not None:
        return _r4_engine

    try:
        module = importlib.import_module(settings.r4_module)
    except ImportError as exc:
        raise IntegrationUnavailable(
            "Configured R4 module could not be imported."
        ) from exc

    engine_class = getattr(module, "RAGEngine", None)

    if not callable(engine_class):
        raise IntegrationUnavailable(
            "R4 module does not expose RAGEngine."
        )

    try:
        _r4_engine = engine_class()
    except Exception as exc:
        raise IntegrationUnavailable(
            "R4 assistant could not be initialized."
        ) from exc

    return _r4_engine


def answer_with_r4(question: str) -> Any:
    """Send a question to the R4 RAG assistant."""

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    engine = _get_r4_engine()
    answerer = getattr(engine, "answer_question", None)

    if not callable(answerer):
        raise IntegrationUnavailable(
            "R4 engine does not expose answer_question()."
        )

    return answerer(question)


def generate_report_with_r4(analysis_result: dict) -> Any:
    """Generate an advisory report from actual R3 analysis results."""

    if not isinstance(analysis_result, dict):
        raise ValueError("Analysis result must be a dictionary.")

    engine = _get_r4_engine()
    reporter = getattr(engine, "analyze_detection_results", None)

    if not callable(reporter):
        raise IntegrationUnavailable(
            "R4 engine does not expose analyze_detection_results()."
        )

    return reporter(analysis_result)
