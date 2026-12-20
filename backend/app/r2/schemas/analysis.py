from typing import Any
from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):
    """Events already normalized by the R3 ingestion/parser module."""

    events: list[dict[str, Any]] = Field(default_factory=list)


class AssistantQuery(BaseModel):
    question: str = Field(min_length=3, max_length=2000)

