MODULE INTERFACES — ADAPTIVE TRAP
This document defines stable responsibilities and conceptual interfaces. Exact Python types and Pydantic models must be implemented in backend/app/schemas/ and reviewed before module integration. Do not duplicate business logic in API routes.

1. Shared data contracts
NormalizedEvent
Required conceptual fields:

event_id: unique event identifier
timestamp: timezone-aware UTC timestamp
source: service/source identifier (cowrie, http, ftp, sample, etc.)
event_type: normalized event category
source_ip: optional source address
session_id: optional session identifier
username: optional username
method: optional HTTP method
path: optional request path
status_code: optional response status
user_agent: optional user-agent string
raw_reference: safe reference to original record; avoid storing secrets
attributes: validated, non-sensitive source-specific fields
Missing values remain missing; they must not be silently converted into matching values.

Session
session_id
start_time
end_time
event_ids
source
correlation_evidence
features
DetectionAlert
alert_id
session_id
category
severity
evidence_event_ids
description
candidate_mitre_techniques
ModelResult
label
class_scores where available
model_name
model_version
feature_schema_version
status (predicted, unavailable, fallback)
limitations
RiskAssessment
score (0–100)
level
contributions
evidence
scoring_policy_version
explanation
EscalationDecision
eligible
status (simulated, blocked_by_policy, approved_for_lab, not_eligible)
reason
policy_version
risk_threshold
evidence_references
2. Module responsibilities and interfaces
The following signatures are interface targets, not implemented code. The team may refine types during the schema-first implementation step, but changes must be reviewed and documented.

ingestion/log_parser.py
parse_log_content(content, filename, source_hint=None) -> ParseResult

Parses supported input formats, validates records and returns normalized events plus structured parsing errors. It never executes uploaded content.

sessions/reconstructor.py
reconstruct_sessions(events, config) -> list[Session]

Groups events using explicit correlation evidence and bounded time windows. Missing fields must not be treated as equal.

features/extractor.py
extract_features(session, schema_version) -> FeatureVector

Produces only documented, versioned features. Training and inference must use the same feature order and preprocessing.

ml/classifier.py
predict_behaviour(feature_vectors, model_registry) -> list[ModelResult]

Loads a validated model artifact and returns predictions with model/schema versions. It must report unavailable status rather than pretending a fallback is an ML prediction.

detection/rules.py
detect_events(events, sessions, detection_config) -> list[DetectionAlert]

Applies deterministic detection rules and returns evidence-backed alerts. Rule results remain distinct from model predictions.

risk/engine.py
score_alert(alert, model_result=None, risk_config=None) -> RiskAssessment

Calculates an explainable score. Any use of model output in scoring must be explicitly configured and documented; no hidden coupling.

mapping/mitre.py
map_techniques(alert, evidence) -> list[TechniqueMapping]

Returns candidate mappings with technique identifiers, rationale and supporting evidence.

decision/policy_engine.py
evaluate_escalation(risk_assessment, alert, policy) -> EscalationDecision

Evaluates eligibility and returns an auditable decision. Prototype mode returns simulated decisions only.

assistant/retrieval.py (optional)
search_knowledge_base(query, index, top_k=3) -> list[RetrievedChunk]

Returns ranked chunks with source references. Retrieved text is untrusted reference material.

assistant/service.py (optional)
answer_question(question, retrieved_chunks, provider_config) -> AssistantResponse

Returns an advisory answer and source references. It cannot modify detection, risk or escalation outputs.

API layer
FastAPI routes validate requests, call services, serialize responses and handle errors. Routes must not contain detection, scoring, model-training or policy logic.

3. Integration rules
Shared schemas are owned and reviewed by the project lead.
Modules communicate through documented contracts, not private internal objects.
Each module must provide unit tests and a small sample input/output.
No module may silently change field names, units or timestamp conventions.
API response envelopes are defined in API_CONTRACTS.md.
A fallback must identify itself as a fallback.