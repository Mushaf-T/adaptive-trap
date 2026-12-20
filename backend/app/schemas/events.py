
from dataclasses import dataclass, field


# Stores one normalized security event
@dataclass
class NormalizedEvent:
    event_id: str
    timestamp: str
    source_ip: str
    service: str
    event_type: str

    username: str = None
    session_id: str = None
    destination: str = None
    method: str = None
    path: str = None
    status_code: int = None
    success: bool = None
    command: str = None
    raw_log: str = ""
    metadata: dict = field(default_factory=dict)


# Stores a group of related events
@dataclass
class Session:
    session_id: str
    source_ip: str
    service: str
    start_time: str
    end_time: str
    event_ids: list = field(default_factory=list)
    event_count: int = 0
    failed_logins: int = 0
    successful_logins: int = 0


# Stores extracted features from a session
@dataclass
class FeatureSet:
    session_id: str
    source_ip: str
    service: str
    event_count: int
    failed_logins: int
    successful_logins: int
    unique_users: int
    unique_paths: int
    unique_status_codes: int
    suspicious_commands: int
    session_duration_seconds: float
    requests_per_minute: float


# Stores a security detection alert
@dataclass
class DetectionAlert:
    alert_id: str
    rule_id: str
    rule_name: str
    description: str
    severity: str
    session_id: str
    source_ip: str
    evidence_event_ids: list = field(default_factory=list)
    evidence: list = field(default_factory=list)
    mitre_candidate_ids: list = field(default_factory=list)
