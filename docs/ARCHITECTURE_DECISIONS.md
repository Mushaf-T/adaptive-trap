ARCHITECTURE DECISIONS --- ADAPTIVE TRAP
This document records accepted decisions that affect the shared architecture of Adaptive Trap.
These decisions apply to the hackathon prototype and the full FYP unless an ADR explicitly defines a stage-specific limitation. Any change to an accepted decision must be reviewed by the project lead, documented, and communicated to the team.
ADR-001 --- FastAPI as the Backend
Status: Accepted
Decision: Use Python FastAPI as the backend for both the hackathon prototype and the full FYP.
Reason: FastAPI aligns with the confirmed FYP backend and avoids a planned Flask-to-FastAPI rewrite.
Impact: - FastAPI is the only planned backend framework. - Backend services and API contracts must follow the shared documentation. - Versioned application endpoints use /api/v1; the health endpoint uses /health. - The uploaded hackathon brief originally listed Flask. This accepted project decision intentionally supersedes that stack choice. - Frontend integration must follow the approved API contracts.
ADR-002 --- One Project, Two Implementation Stages
Status: Accepted
Decision: The hackathon prototype is the first implementation stage of the Adaptive Trap FYP, not a separate product.
Reason: Preserve reusable schemas, module interfaces and architecture while limiting the hackathon delivery to a feasible, demonstrable subset.
Impact: - PROJECT_BRIEF.md is the master project specification. - PROTOTYPE_SCOPE.md defines the first-stage implementation priorities and limitations. - Shared module interfaces and data contracts should be reused wherever practical. - Prototype limitations must be documented rather than presented as completed full-FYP functionality. - The prototype should be designed so it can be extended for the full FYP without unnecessary architectural rewrites.
ADR-003 --- React and TypeScript from the Start
Status: Accepted
Decision: Use React and TypeScript for the prototype dashboard and retain the same frontend direction for the full FYP.
Reason: Align the first implementation with the intended full-FYP frontend and avoid rebuilding the user interface later.
Impact: - The frontend will consume the documented FastAPI endpoints. - Frontend and backend must agree on request and response schemas before integration. - The prototype dashboard should remain small and functional; unnecessary UI complexity is out of scope. - TypeScript types should remain consistent with the agreed API contracts.
ADR-004 --- Random Forest Is a Required Prototype Component
Status: Accepted
Decision: The prototype must include an actual Random Forest inference path using a validated model trained with an authentic labelled dataset.
Reason: Random Forest is part of the confirmed Adaptive Trap architecture and must be represented by working ML functionality in the prototype, not only by a placeholder or a future-scope statement.
Impact: - Dataset selection and validation are required before claiming working ML results. - Dataset labels, feature columns, licensing, provenance and compatibility with the project's feature-extraction design must be checked and documented. - Training and inference must use the same documented feature order and preprocessing. - Model artifacts, model versions and feature-schema versions must be tracked. - Evaluation metrics must be calculated from actual evaluation results; accuracy or other metrics must never be fabricated. - If a validated dataset or model is not yet available, the system must report the ML component as unavailable or not yet validated. It must not present a placeholder, fallback or rule-based result as a Random Forest prediction. - Rule-based detection and Random Forest predictions must remain separate outputs.
ADR-005 --- Escalation Is Simulated in the Prototype
Status: Accepted
Decision: The hackathon prototype evaluates and displays an escalation policy decision but does not execute attacker-supplied commands or expose a high-interaction environment.
Reason: Keep the public demonstration controlled and safe while preserving the escalation-policy interface for the isolated full-FYP lab implementation.
Impact: - Prototype escalation decisions are simulated only. - API responses, dashboard elements and reports must clearly label these decisions as SIMULATED. - The prototype must not execute attacker-supplied commands or scripts. - The prototype must not expose a public high-interaction honeypot environment. - Full-FYP lab escalation requires separately reviewed isolation, access-control and network-egress safeguards. - Risk scores do not automatically authorize escalation; the documented policy engine evaluates eligibility and records its reason.
ADR-006 --- Core Functionality Must Not Depend on Paid APIs
Status: Accepted
Decision: Core Adaptive Trap functionality must be implementable and demonstrable without a paid external API or paid API key.
Reason: The project must remain feasible within the team's available resources and must not depend on a paid service for essential operation.
Impact: - FastAPI, Python, scikit-learn, pandas, PostgreSQL, React and TypeScript are the planned core technology choices. - Optional external services may be evaluated, but they must not be mandatory for core detection, ML inference, risk scoring, MITRE mapping or escalation-policy evaluation. - Any optional external provider must have its availability, free-tier limits, privacy implications and fallback behaviour checked before adoption. - Local or offline alternatives should be preferred where practical. - No feature may be described as fully functional if it silently depends on an unavailable paid service.
ADR-007 --- Controlled Containerization and Lab Isolation
Status: Accepted
Decision: Use Docker as part of the prototype's controlled deployment foundation. Any full-FYP high-interaction escalation must run only in a separately reviewed, isolated lab environment.
Reason: The project handles untrusted honeypot inputs and must keep the public demonstration separate from any environment that could execute attacker-controlled activity.
Impact: - Prototype containers must use controlled configuration and should not expose unnecessary services or privileges. - The prototype does not perform real high-interaction escalation. - Full-FYP lab deployment requires an explicit isolation design, restricted network access and egress filtering. - Docker use alone must not be treated as proof that the environment is secure. - Isolation controls must be tested and reviewed before any real lab escalation is enabled.
Decision Governance
These ADRs record accepted architectural decisions, not implementation completion.
The project lead reviews proposed changes that affect shared architecture, schemas, module interfaces or API contracts.
Approved changes must be documented and communicated before dependent modules are integrated.
Implementation must follow PROJECT_BRIEF.md, PROTOTYPE_SCOPE.md, MODULE_INTERFACES.md and API_CONTRACTS.md.
If an implementation limitation prevents an accepted decision from being met, the limitation must be reported honestly; the decision must not be silently weakened.
Document status: Accepted architecture baseline
Project: Adaptive Trap
Related documents: PROJECT_BRIEF.md, PROTOTYPE_SCOPE.md, MODULE_INTERFACES.md, API_CONTRACTS.md