from datetime import datetime, timezone
from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class APIError(BaseModel):
    code: str
    message: str


class APIResponse(BaseModel):
    success: bool
    data: Optional[Dict[str, Any]] = None
    error: Optional[APIError] = None


class NormalizedEvent(BaseModel):
    event_id: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    source: str
    event_type: str
    source_ip: Optional[str] = None
    session_id: Optional[str] = None
    username: Optional[str] = None
    method: Optional[str] = None
    path: Optional[str] = None
    status_code: Optional[int] = None
    raw_reference: Optional[str] = None
    attributes: Dict[str, Any] = Field(default_factory=dict)


class DetectionAlert(BaseModel):
    alert_id: str
    session_id: Optional[str] = None
    category: str
    severity: str
    evidence_event_ids: List[str] = Field(default_factory=list)
    description: str
    candidate_mitre_techniques: List[str] = Field(default_factory=list)


class ModelResult(BaseModel):
    label: str
    class_scores: Dict[str, float] = Field(default_factory=dict)
    model_name: str = "random_forest"
    model_version: str = "v1.0"
    feature_schema_version: str = "v1.0"
    status: Literal["predicted", "unavailable", "fallback"]
    limitations: Optional[str] = None


class RiskAssessment(BaseModel):
    score: int = Field(ge=0, le=100)
    level: str
    contributions: Dict[str, Any] = Field(default_factory=dict)
    evidence: List[str] = Field(default_factory=list)
    scoring_policy_version: str = "v1.0"
    explanation: str


class EscalationDecision(BaseModel):
    eligible: bool
    status: Literal["simulated", "blocked_by_policy", "approved_for_lab", "not_eligible"] = "simulated"
    reason: str
    policy_version: str = "v1.0"
    risk_threshold: int = 70
    evidence_references: List[str] = Field(default_factory=list)


class AnalysisRequest(BaseModel):
    ssh_lines: List[str] = Field(default_factory=list)
    http_lines: List[str] = Field(default_factory=list)
    ftp_lines: List[str] = Field(default_factory=list)
